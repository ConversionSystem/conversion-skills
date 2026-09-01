"""Read an iCalendar (.ics) feed into meetings the operator can use. Standard library only.

The first real connector in this product. It was chosen because it needs no API key, no
OAuth, no vendor SDK and no account: a published .ics URL or a local export file is enough,
which keeps the zero-infra promise intact. Every calendar worth reading (Google, Apple,
Outlook, Fastmail, CalDAV) can publish one.

Read-only by construction. There is no write path here and there must never be one: the
operator drafts, a human sends.

Usage:
    python3 ics_calendar.py <url-or-path> [--from YYYY-MM-DD] [--days N]
"""
import json
import re
import sys
import urllib.request
from datetime import date, datetime, timedelta

MAX_BYTES = 5_000_000          # a calendar feed larger than this is not a calendar feed
TIMEOUT = 20


def fetch(src):
    """Return the raw text of an .ics feed from a URL or a local path."""
    if re.match(r"^https?://", src):
        req = urllib.request.Request(src, headers={"User-Agent": "conversion-skills/ics"})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.read(MAX_BYTES).decode("utf-8", "replace")
    with open(src, encoding="utf-8", errors="replace") as fh:
        return fh.read(MAX_BYTES)


def unfold(text):
    """RFC 5545 line folding: a line beginning with space or tab continues the previous one."""
    out = []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if line[:1] in (" ", "\t") and out:
            out[-1] += line[1:]
        else:
            out.append(line)
    return out


def unescape(v):
    """RFC 5545 TEXT escaping."""
    return (v.replace("\\n", "\n").replace("\\N", "\n")
             .replace("\\,", ",").replace("\;", ";").replace("\\\\", "\\"))


def parse_dt(value, params):
    """Return (date_or_datetime, is_all_day). Naive on purpose: a vault records local wall time."""
    v = value.strip()
    if params.get("VALUE") == "DATE" or re.fullmatch(r"\d{8}", v):
        return datetime.strptime(v[:8], "%Y%m%d").date(), True
    m = re.fullmatch(r"(\d{8})T(\d{6})(Z?)", v)
    if m:
        return datetime.strptime(m.group(1) + m.group(2), "%Y%m%d%H%M%S"), False
    return None, False


def parse(text):
    """Parse VEVENT blocks into dicts. Unknown properties are ignored, not guessed at."""
    events, cur = [], None
    for line in unfold(text):
        s = line.strip()
        if s == "BEGIN:VEVENT":
            cur = {"attendees": []}
            continue
        if s == "END:VEVENT":
            if cur is not None:
                events.append(cur)
            cur = None
            continue
        if cur is None or ":" not in s:
            continue
        head, _, value = s.partition(":")
        parts = head.split(";")
        name = parts[0].upper()
        params = {}
        for p in parts[1:]:
            k, _, pv = p.partition("=")
            params[k.upper()] = pv.strip('"')
        if name == "SUMMARY":
            cur["summary"] = unescape(value)
        elif name == "LOCATION":
            cur["location"] = unescape(value)
        elif name == "DESCRIPTION":
            cur["description"] = unescape(value)[:500]
        elif name == "UID":
            cur["uid"] = value
        elif name == "STATUS":
            cur["status"] = value.upper()
        elif name in ("DTSTART", "DTEND"):
            dt, allday = parse_dt(value, params)
            if dt is not None:
                cur[name.lower()] = dt
                if name == "DTSTART":
                    cur["all_day"] = allday
                    if "TZID" in params:
                        cur["tzid"] = params["TZID"]
        elif name == "ATTENDEE":
            cn = params.get("CN")
            addr = re.sub(r"^mailto:", "", value, flags=re.I)
            cur["attendees"].append(cn or addr)
        elif name == "ORGANIZER":
            cur["organizer"] = params.get("CN") or re.sub(r"^mailto:", "", value, flags=re.I)
        elif name == "RRULE":
            cur["recurring"] = True          # flagged, never expanded: see meetings()
    return events


def _as_date(x):
    return x if isinstance(x, date) and not isinstance(x, datetime) else x.date()


def meetings(text, start=None, days=1):
    """Events whose start falls in [start, start+days). Sorted, all-day events first.

    Recurring events are reported with `recurring: true` on their original occurrence only.
    RRULE is deliberately not expanded: a half-correct expansion of EXDATE, COUNT, UNTIL and
    BYDAY would put wrong meetings in a business's calendar, and a wrong meeting is worse
    than a missing one. The count of skipped recurring events is returned so the caller can
    say so out loud rather than silently under-reporting.
    """
    start = start or date.today()
    end = start + timedelta(days=days)
    out, skipped = [], 0
    for e in parse(text):
        if "dtstart" not in e:
            continue
        d = _as_date(e["dtstart"])
        if start <= d < end:
            if e.get("status") == "CANCELLED":
                continue
            out.append({
                "summary": e.get("summary", "(no title)"),
                "date": d.isoformat(),
                "start": None if e.get("all_day") else e["dtstart"].strftime("%H:%M"),
                "end": None if e.get("all_day") or "dtend" not in e or isinstance(e["dtend"], date) and not isinstance(e["dtend"], datetime) else e["dtend"].strftime("%H:%M"),
                "all_day": bool(e.get("all_day")),
                "location": e.get("location"),
                "organizer": e.get("organizer"),
                "attendees": e["attendees"][:20],
                "recurring": bool(e.get("recurring")),
                "uid": e.get("uid"),
            })
        elif e.get("recurring") and d < start:
            skipped += 1
    out.sort(key=lambda m: (not m["all_day"], m["start"] or "", m["summary"]))
    return {"window_start": start.isoformat(), "window_days": days,
            "meetings": out, "count": len(out),
            "recurring_series_not_expanded": skipped}


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    src, start, days = args[0], None, 1
    i = 1
    while i < len(args):
        if args[i] == "--from" and i + 1 < len(args):
            start = datetime.strptime(args[i + 1], "%Y-%m-%d").date(); i += 2
        elif args[i] == "--days" and i + 1 < len(args):
            days = int(args[i + 1]); i += 2
        else:
            print(json.dumps({"error": "unknown option", "got": args[i]})); return 2
    try:
        text = fetch(src)
    except Exception as exc:
        print(json.dumps({"error": "fetch failed", "source": src, "detail": str(exc)[:200]}))
        return 1
    if "BEGIN:VCALENDAR" not in text:
        print(json.dumps({"error": "not an iCalendar feed", "source": src}))
        return 1
    print(json.dumps(meetings(text, start, days), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
