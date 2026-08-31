---
type: signals
status: active
owner: jordan
tags: [memory, signals]
confidential: false
source: multiple
generated: false
---

# Signals · knowledge queue

Rules: one row per signal. Rows are append-only except the `status` cell, which
triage flips to scheduled, resolved, or dismissed. Evidence is a real path or
row reference. `type` ∈ {gap, contradiction, stale, correction}.

| date | type | detail | evidence | status |
|------|------|--------|----------|--------|
| 2026-06-10 | stale | offers.md still lists the retired teardown offer | Company/offers.md vs Memory/decisions/2026-06-02-retire-teardown.md | resolved |
| 2026-06-18 | gap | no documented answer for how the retainer handles scope overruns | Daily/2026-06-18.md, prospect call notes | open |
