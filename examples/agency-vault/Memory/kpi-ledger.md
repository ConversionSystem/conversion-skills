---
type: kpi-ledger
status: active
owner: steve
tags: [memory, ledger]
confidential: false
source: multiple
generated: false
---

# Firm KPI Ledger · append-only

Rules: one row per metric moved. NEVER edit or reorder prior rows. `confidence` ∈ {confirmed, reported, inferred, stale}.
`confirmed` is read from a system of record: a payment processor, an analytics or CRM export, a connector. `reported` is what a person or a displayed figure says, unchecked against one. `inferred` is worked out by a run, and that includes any number a run produced itself, such as the count of a draft it wrote or a zero for a page not yet live. `stale` was once confirmed or reported but is older than the window it is read in.

| date | metric | baseline | current | target | source | confidence | note |
|------|--------|----------|---------|--------|--------|------------|------|
| 2026-06-01 | mrr | 18000 | 18000 | 30000 | stripe | confirmed | 3 retainers |
| 2026-06-18 | active-clients | 2 | 2 | 5 | crm | confirmed | northwind, acme |
