"""Shared ledger parsing for Conversion Skills bundled engines. Standard library only."""
import re
from datetime import date

COLS = ["date", "metric", "baseline", "current", "target", "source", "confidence", "note"]

# A metric is on-pace when the share of the baseline-to-target gap it has closed is
# within this band of the share of the window that has elapsed. Outside the band it
# is ahead or behind. Stated here because a threshold nobody can find is a threshold
# nobody can argue with.
PACE_BAND = 0.05

# Days since a metric's latest row, measured against the ledger's own as-of date,
# after which it is reported stale rather than current.
STALE_DAYS = 30


def parse_ledger(path):
    """Parse an append-only kpi-ledger.md markdown table into a list of row dicts."""
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 8:
                continue
            if cells[0].lower() == "date" or set(cells[0]) <= set("-: "):
                continue  # header or separator row
            rows.append(dict(zip(COLS, cells[:8])))
    return rows


def _num(v):
    try:
        return float(re.sub(r"[^0-9.\-]", "", v))
    except (ValueError, TypeError):
        return None


def _date(v):
    try:
        return date.fromisoformat(str(v).strip())
    except (ValueError, TypeError):
        return None


def latest_per_metric(rows):
    """The most recent row per metric. The ledger is chronological append-only, so later wins."""
    out = {}
    for r in rows:
        out[r["metric"]] = r
    return out


def first_per_metric(rows):
    """The first row per metric, used as the baseline when no snapshot is supplied."""
    out = {}
    for r in rows:
        out.setdefault(r["metric"], r)
    return out


def scorecard(rows, baseline=None, window=None, as_of=None, stale_days=STALE_DAYS):
    """Build a scorecard, one card per metric.

    Position, pace, and freshness are three different questions and get three
    different fields. Collapsing them into one "direction" column is what made
    an earlier version report three metrics as identically `behind` when one was
    ahead of pace, one on pace, and one behind it.

      movement    up | down | flat        did the number move, and which way
      gap_closed  float or None           share of the baseline-to-target gap covered.
                                          Direction-agnostic: a churn metric whose
                                          target is below its baseline scores the same
                                          way as a revenue metric climbing toward one.
      vs_target   hit | behind | None     has it arrived yet. Position only, no time.
      regressed   bool                    it moved away from target, gap_closed < 0
      vs_pace     ahead | on-pace |       gap_closed against the share of the window
                  behind | None           elapsed AT THAT METRIC'S OWN LATEST ROW, not
                                          at as_of. None when the caller supplies no
                                          window, because pace without a deadline is
                                          not a fact, it is a guess.
      elapsed     float or None           share of the window gone by at that row
      stale       bool                    no fresh row within stale_days of as_of
      days_since  int or None             age of the latest row at as_of

    `window` is {"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}, normally the dated goal
    from Company/strategy.md. `as_of` defaults to the latest date in the ledger, not
    today, so the same ledger always produces the same scorecard.
    """
    latest = latest_per_metric(rows)
    first = first_per_metric(rows)

    if as_of is None:
        seen = [d for d in (_date(r["date"]) for r in rows) if d]
        as_of = max(seen) if seen else None
    else:
        as_of = _date(as_of) or None

    win_start, win_end = None, None
    if window:
        win_start, win_end = _date(window.get("start")), _date(window.get("end"))
        if not (win_start and win_end and win_end > win_start):
            win_start, win_end = None, None

    cards = []
    for metric, r in latest.items():
        base = (baseline or {}).get(metric)
        if base is None:
            base = first[metric]["baseline"] or first[metric]["current"]
        cur, tgt = r["current"], r["target"]
        bn, cn, tn = _num(base), _num(cur), _num(tgt)

        delta = None if (bn is None or cn is None) else round(cn - bn, 4)
        movement = "flat"
        if delta is not None:
            movement = "up" if delta > 0 else ("down" if delta < 0 else "flat")

        gap_closed = None
        if None not in (bn, cn, tn) and tn != bn:
            gap_closed = round((cn - bn) / (tn - bn), 4)

        vs_target = None
        if None not in (cn, tn):
            if tn == bn:
                vs_target = "hit" if cn == tn else "behind"
            else:
                vs_target = "hit" if (gap_closed is not None and gap_closed >= 1.0) else "behind"

        regressed = bool(gap_closed is not None and gap_closed < 0)

        row_date, days_since, stale = _date(r["date"]), None, False
        if row_date and as_of:
            days_since = (as_of - row_date).days
            stale = days_since > stale_days

        # Elapsed time is measured to the metric's OWN latest row, not to as_of.
        # gap_closed describes the world on the day that row was written, so
        # charging it for days it was never measured over would make every stale
        # metric drift toward "behind pace" purely from not being looked at.
        # Staleness is a separate field and answers that separately.
        elapsed = None
        if win_start and win_end and row_date:
            elapsed = max(0.0, min(1.0, (row_date - win_start).days / (win_end - win_start).days))

        vs_pace = None
        if gap_closed is not None and elapsed is not None:
            if gap_closed > elapsed + PACE_BAND:
                vs_pace = "ahead"
            elif gap_closed < elapsed - PACE_BAND:
                vs_pace = "behind"
            else:
                vs_pace = "on-pace"

        cards.append({
            "metric": metric, "baseline": base, "current": cur, "target": tgt,
            "delta": delta, "movement": movement, "gap_closed": gap_closed,
            "vs_target": vs_target, "regressed": regressed, "vs_pace": vs_pace,
            "stale": stale, "days_since": days_since, "elapsed": None if elapsed is None else round(elapsed, 4),
            "source": r["source"], "confidence": r["confidence"], "date": r["date"],
        })
    return cards
