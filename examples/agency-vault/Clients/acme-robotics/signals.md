---
type: signals
status: active
owner: alex
tags: [client, signals]
confidential: true
source: multiple
generated: false
---

# Signals · acme-robotics knowledge queue

Rules: one row per signal. Rows are append-only except the `status` cell, which
triage flips to scheduled, resolved, or dismissed. Evidence is a real path or
row reference. `type` ∈ {gap, contradiction, stale, correction}.

| date | type | detail | evidence | status |
|------|------|--------|----------|--------|
| 2026-06-15 | contradiction | context/icp.md targets plant managers, profile.md says procurement leads | context/icp.md vs profile.md | open |
