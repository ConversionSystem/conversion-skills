#!/usr/bin/env python3
"""Tests for the shared ledger engine, skills/_lib/ledger.py.

The engine used to answer three different questions with one word. It reported
`on-track` from a hardcoded 50% gap threshold with no date logic at all, so a
metric halfway to target on day 3 of a five-month window scored the same as one
halfway there on the final day. These tests pin the three questions apart:
position (vs_target), pace (vs_pace), and freshness (stale).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skills", "_lib"))
import ledger  # noqa: E402

WINDOW = {"start": "2026-01-01", "end": "2026-12-31"}  # 364 days
FAILED = []


def row(date, metric, baseline, current, target, source="src", conf="confirmed", note=""):
    return dict(zip(ledger.COLS, [date, metric, baseline, current, target, source, conf, note]))


def check(label, got, want):
    if got != want:
        FAILED.append(f"  {label}: got {got!r}, want {want!r}")


def card(rows, **kw):
    return {c["metric"]: c for c in ledger.scorecard(rows, **kw)}


# 1. Position and pace are independent: behind target while ahead of pace.
c = card([row("2026-01-01", "mrr", "0", "0", "100"),
          row("2026-04-01", "mrr", "0", "50", "100")], window=WINDOW)["mrr"]
check("behind-target/ahead-pace vs_target", c["vs_target"], "behind")
check("behind-target/ahead-pace vs_pace", c["vs_pace"], "ahead")   # 50% closed, 25% elapsed
check("behind-target/ahead-pace gap", c["gap_closed"], 0.5)

# 2. Same gap, later in the window, is behind pace. The old engine called both on-track.
c = card([row("2026-01-01", "mrr", "0", "0", "100"),
          row("2026-11-01", "mrr", "0", "50", "100")], window=WINDOW)["mrr"]
check("late-same-gap vs_pace", c["vs_pace"], "behind")             # 50% closed, 83% elapsed

# 3. Lower-is-better metrics score the same way. Churn 5 -> 2 is a 3-point gap.
c = card([row("2026-01-01", "churn-rate", "5", "5", "2"),
          row("2026-04-01", "churn-rate", "5", "3.5", "2")], window=WINDOW)["churn-rate"]
check("lower-is-better gap", c["gap_closed"], 0.5)
check("lower-is-better movement", c["movement"], "down")
check("lower-is-better regressed", c["regressed"], False)

# 4. Moving away from target is a regression, in either polarity.
c = card([row("2026-01-01", "churn-rate", "5", "5", "2"),
          row("2026-04-01", "churn-rate", "5", "6", "2")], window=WINDOW)["churn-rate"]
check("regressed flag", c["regressed"], True)
check("regressed gap sign", c["gap_closed"] < 0, True)
check("regressed vs_pace", c["vs_pace"], "behind")

# 5. Reaching target reads hit, not behind.
c = card([row("2026-01-01", "mrr", "0", "0", "100"),
          row("2026-02-01", "mrr", "0", "100", "100")], window=WINDOW)["mrr"]
check("hit vs_target", c["vs_target"], "hit")
check("hit vs_pace", c["vs_pace"], "ahead")

# 6. No window means no pace claim. Pace without a deadline is a guess.
c = card([row("2026-01-01", "mrr", "0", "0", "100"),
          row("2026-04-01", "mrr", "0", "50", "100")])["mrr"]
check("no-window vs_pace", c["vs_pace"], None)
check("no-window vs_target still works", c["vs_target"], "behind")

# 7. Staleness is measured to as_of and is separate from pace.
rows = [row("2026-01-01", "fresh", "0", "0", "100"),
        row("2026-06-01", "fresh", "0", "50", "100"),
        row("2026-01-01", "old", "0", "40", "100")]
c = card(rows, window=WINDOW, as_of="2026-06-01")
check("stale flag on old metric", c["old"]["stale"], True)
check("stale days_since", c["old"]["days_since"], 151)
check("fresh metric not stale", c["fresh"]["stale"], False)

# 8. A stale metric is not punished on pace for days it was never measured over.
#    Its gap is compared to time elapsed at its OWN row, not at as_of.
check("stale metric pace uses own row", c["old"]["vs_pace"], "ahead")  # 40% closed, 0% elapsed
check("stale metric elapsed is its own", c["old"]["elapsed"], 0.0)

# 9. as_of defaults to the latest ledger date, so the same ledger is deterministic.
a = card(rows, window=WINDOW)
b = card(rows, window=WINDOW, as_of="2026-06-01")
check("as_of defaults to latest row", a["old"]["days_since"], b["old"]["days_since"])

# 10. Degenerate and unparseable inputs do not crash or invent a verdict.
c = card([row("2026-01-01", "flat-target", "50", "50", "50")], window=WINDOW)["flat-target"]
check("target==baseline gap", c["gap_closed"], None)
check("target==baseline vs_target", c["vs_target"], "hit")
c = card([row("2026-01-01", "wordy", "n/a", "n/a", "n/a")], window=WINDOW)["wordy"]
check("non-numeric gap", c["gap_closed"], None)
check("non-numeric vs_pace", c["vs_pace"], None)
check("non-numeric regressed", c["regressed"], False)
c = card([row("not-a-date", "baddate", "0", "50", "100")], window=WINDOW)["baddate"]
check("bad date days_since", c["days_since"], None)
check("bad date vs_pace", c["vs_pace"], None)

# 11. The retired vocabulary is gone from the engine surface.
c = card([row("2026-01-01", "m", "0", "60", "100")], window=WINDOW)["m"]
check("no on-track verdict leaks", "on-track" in str(c.values()), False)
check("movement is its own field", c["movement"], "up")

if FAILED:
    print("test-ledger: FAIL")
    for f in FAILED:
        print(f)
    sys.exit(1)
print("test-ledger: OK (11 groups, position/pace/freshness pinned apart)")
