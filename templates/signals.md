---
type: signals
status: active
owner: {{owner}}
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
