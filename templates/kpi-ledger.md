---
type: kpi-ledger
status: active
owner: {{owner}}
tags: [memory, ledger]
confidential: false
source: multiple
generated: false
---

# KPI Ledger · append-only
<!-- One row per metric moved. NEVER edit/reorder prior rows. confidence ∈ {confirmed, reported, inferred, stale} -->
<!-- `confirmed` is read from a system of record: a payment processor, an analytics or CRM export, a connector. `reported` is what a person or a displayed figure says, unchecked against one. `inferred` is worked out by a run, and that includes any number a run produced itself, such as the count of a draft it wrote or a zero for a page not yet live. `stale` was once confirmed or reported but is older than the window it is read in. -->
<!-- A baseline or current no system of record shows is `unknown`, never 0 or a guess, and its row is `inferred` at most. A target nobody set is `unset`. -->

| date | metric | baseline | current | target | source | confidence | note |
|------|--------|----------|---------|--------|--------|------------|------|
| {{YYYY-MM-DD}} | {{metric}} | {{baseline}} | {{current}} | {{target}} | {{source}} | {{confidence}} | {{note}} |
