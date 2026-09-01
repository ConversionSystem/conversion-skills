---
type: context
status: active
owner: system
reviewed: 2026-06-18
tags: [connectors, system]
confidential: false
source: Conversion Skills Setup
generated: false
---

# _system/connectors.md · connector registry

No connectors are wired yet (zero-infra default). Add one row per connector.
Credentials live in a secret manager, NOT here.

| connector | purpose | scope | tos/rate notes | status |
|-----------|---------|-------|----------------|--------|
| calendar (ics) | read meetings for the day's brief | a published .ics URL, read-only, next 7 days | none: no auth, no key, no rate limit | disabled |
<!-- The calendar row is the only connector with a shipped implementation:
     skills/_lib/ics_calendar.py. Set status to active and record the .ics URL
     to enable it. Every other connector you add here is a declaration only. -->
