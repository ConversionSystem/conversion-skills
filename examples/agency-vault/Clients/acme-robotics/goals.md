---
type: kpi-ledger
status: active
owner: marco
tags: [client, goals]
confidential: true
source: ads-platform
generated: false
---

# Acme Robotics · goals (append-only)

`confirmed` is read from a system of record: a payment processor, an analytics or CRM export, a connector. `reported` is what a person or a displayed figure says, unchecked against one. `inferred` is worked out by a run, and that includes any number a run produced itself, such as the count of a draft it wrote or a zero for a page not yet live. `stale` was once confirmed or reported but is older than the window it is read in.

| date | metric | baseline | current | target | source | confidence | note |
|------|--------|----------|---------|--------|--------|------------|------|
| 2026-05-01 | cac | 320 | 320 | 200 | ads | confirmed | baseline |
| 2026-06-18 | cac | 320 | 268 | 200 | ads | reported | creative refresh |
