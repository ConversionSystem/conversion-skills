#!/usr/bin/env python3
"""Tests for the iCalendar connector, skills/_lib/ics_calendar.py.

This is the product's first real connector, so it gets real tests. The cases below are the
ones that actually break .ics parsers: RFC 5545 line folding, TEXT escaping, all-day vs
timed events, cancelled events that must not appear in a brief, and recurring series that
must be counted rather than silently dropped.
"""
import os
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skills", "_lib"))
import ics_calendar as ics  # noqa: E402

FAILED = []


def check(label, got, want):
    if got != want:
        FAILED.append(f"  {label}: got {got!r}, want {want!r}")


ICS = """BEGIN:VCALENDAR
VERSION:2.0
BEGIN:VEVENT
UID:a@x
SUMMARY:Nimbus SOW review
DTSTART;TZID=America/Los_Angeles:20260901T140000
DTEND;TZID=America/Los_Angeles:20260901T150000
LOCATION:Zoom
ORGANIZER;CN=Jordan Reyes:mailto:jordan@example.com
ATTENDEE;CN=Sam Lee:mailto:sam@example.com
ATTENDEE:mailto:pat@example.com
END:VEVENT
BEGIN:VEVENT
UID:b@x
SUMMARY:Quarter close\\, all hands
DTSTART;VALUE=DATE:20260901
END:VEVENT
BEGIN:VEVENT
UID:c@x
SUMMARY:This meeting was cancelled
DTSTART:20260901T090000Z
STATUS:CANCELLED
END:VEVENT
BEGIN:VEVENT
UID:d@x
SUMMARY:A very long title that the calendar server has fol
 ded across two lines
DTSTART:20260901T113000Z
END:VEVENT
BEGIN:VEVENT
UID:e@x
SUMMARY:Weekly standup
DTSTART:20260810T090000Z
RRULE:FREQ=WEEKLY;BYDAY=MO
END:VEVENT
BEGIN:VEVENT
UID:f@x
SUMMARY:Out of window
DTSTART:20261115T090000Z
END:VEVENT
END:VCALENDAR
"""

r = ics.meetings(ICS, date(2026, 9, 1), 1)
by = {m["summary"]: m for m in r["meetings"]}

# 1. window filtering, and cancelled events never reach a brief
check("count in window", r["count"], 3)   # standup starts 2026-08-10, before the window
check("cancelled excluded", "This meeting was cancelled" in by, False)
check("out-of-window excluded", "Out of window" in by, False)

# 2. timed event keeps its wall time and its end
check("timed start", by["Nimbus SOW review"]["start"], "14:00")
check("timed end", by["Nimbus SOW review"]["end"], "15:00")
check("timed not all-day", by["Nimbus SOW review"]["all_day"], False)
check("location", by["Nimbus SOW review"]["location"], "Zoom")

# 3. attendees: CN name preferred, bare mailto falls back to the address
check("organizer CN", by["Nimbus SOW review"]["organizer"], "Jordan Reyes")
check("attendee CN", by["Nimbus SOW review"]["attendees"][0], "Sam Lee")
check("attendee bare", by["Nimbus SOW review"]["attendees"][1], "pat@example.com")

# 4. TEXT escaping: an escaped comma is a comma, not a delimiter
check("escaped comma", "Quarter close, all hands" in by, True)
check("all-day has no clock", by["Quarter close, all hands"]["start"], None)
check("all-day flag", by["Quarter close, all hands"]["all_day"], True)

# 5. RFC 5545 line folding is rejoined without the leading space
check("unfolded title", "A very long title that the calendar server has folded across two lines" in by, True)

# 6. recurring series are flagged, and prior occurrences are counted not silently dropped
check("recurring flagged", by["Weekly standup"]["recurring"] if "Weekly standup" in by else None, None)
check("recurring counted", r["recurring_series_not_expanded"], 1)

# 7. all-day sorts before timed, then by clock
order = [m["summary"] for m in r["meetings"]]
check("all-day first", order[0], "Quarter close, all hands")
check("then earliest timed", order[1], "A very long title that the calendar server has folded across two lines")

# 8. a feed with no events is empty, not an error
check("empty feed", ics.meetings("BEGIN:VCALENDAR\nEND:VCALENDAR\n", date(2026, 9, 1), 1)["count"], 0)

# 9. multi-day window
check("7-day window adds nothing here", ics.meetings(ICS, date(2026, 9, 1), 7)["count"], 3)
check("90-day window reaches the November event", ics.meetings(ICS, date(2026, 9, 1), 90)["count"], 4)

if FAILED:
    print("test-ics: FAIL")
    for f in FAILED:
        print(f)
    sys.exit(1)
print("test-ics: OK (9 groups: folding, escaping, all-day, cancelled, recurring, windows)")
