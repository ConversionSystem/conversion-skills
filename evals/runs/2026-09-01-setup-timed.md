---
type: record
status: final
owner: steve
date: 2026-09-01
reviewed: 2026-09-01
tags: [setup, timing, evidence]
confidential: false
source: timed run against an empty folder, 2026-09-01
generated: true
---

# Timed `/setup` run · 2026-09-01

The "10 minutes" claim shipped on six surfaces with no measurement behind it. This is the first run anyone timed. It is recorded here so the claim on the pricing page can be checked rather than believed.

## Method

Empty folder, cold start. Agency profile. Import source `https://conversionsystem.com/` (fetched live, HTTP 200, 96 KB). All nineteen Process steps executed, ending with the report card the skill requires. Clock started before the folder existed and stopped after the last file was written.

## Result

| measure | value |
|---|---|
| Machine time, cold start to report card | **1 minute 39 seconds** |
| Files produced | 35 · 28 authored, 7 templates copied |
| Directories | 20 |
| Vault size | 140 KB |
| Universal frontmatter on authored files | 28 / 28 |
| Ledger header exact | yes |
| Routers written | root + 10 folder routers |

## What this measurement does not include

**The human's answers.** The skill requires the operator to choose a profile, supply a site URL, answer the gaps the import leaves, name an outbound-approval contact, set or accept operator budgets, and answer the constraints question. This run supplied those instantly because one agent played both parts. A real operator thinks about them, and for a regulated business the constraints question alone is not a ten-second answer.

So the honest statement is: **the machine work is under two minutes, and the rest is however long it takes you to answer.** Ten minutes is a reasonable total for someone who knows their business and has their URL to hand. It was never measured before this run, and it is still not measured end to end with a real human.

## Two findings the run surfaced

- **The live site says "112 AI skills"; the repo ships 115.** Caught by the import step reading the real page, and logged to the produced vault's signals queue. The marketing site drifted from the product.
- **Copied templates carry `{{placeholders}}` and therefore fail the universal-frontmatter rule** that Process step 16 states for "every `.md` written". Templates are copied rather than written, so this is an ambiguity in the skill's wording rather than a defect in the run, but a strict reading of step 16 fails 7 of 35 files.

## Reproducing

Point the skill at an empty folder with a real site URL and time it. The vault this run produced is not committed: it contains nothing another run would not regenerate.
