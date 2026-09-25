---
type: kpi-ledger
status: active
owner: dana
tags: [client, goals]
confidential: true
source: gsc
generated: false
---

# Northwind · goals (append-only)

`confirmed` is read from a system of record: a payment processor, an analytics or CRM export, a connector. `reported` is what a person or a displayed figure says, unchecked against one. `inferred` is worked out by a run, and that includes any number a run produced itself, such as the count of a draft it wrote or a zero for a page not yet live. `stale` was once confirmed or reported but is older than the window it is read in.

| date | metric | baseline | current | target | source | confidence | note |
|------|--------|----------|---------|--------|--------|------------|------|
| 2026-05-01 | organic-signups | 40 | 40 | 120 | gsc | confirmed | baseline |
| 2026-06-18 | organic-signups | 40 | 71 | 120 | gsc | confirmed | content live |
