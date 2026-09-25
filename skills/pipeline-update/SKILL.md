---
name: pipeline-update
description: Refreshes the sales pipeline from CRM exports, call notes, or user input by moving deal stages, updating values and next steps, adding prospects, recomputing pipeline value, and surfacing stalled deals, triggered by /pipeline-update, "update the pipeline", "log a won deal", or "refresh deals"
---

# Pipeline Update

Refresh the sales pipeline from new inputs, recompute totals, log outcomes and ledger rows, and surface stalled deals with next actions.

## When to use
- After a CRM export, sales call, or pipeline review when deal data has changed.
- When a deal moves stages, changes value, or needs a new owner or next step.
- When a new prospect must be captured into the pipeline.
- When a deal is won or lost and the outcome must be recorded.
- When the user asks to "update the pipeline", "refresh deals", "log a closed deal", or "what's stalled".

## Inputs
- `Pipeline/deals.md` · the canonical deal register (read first).
- `Pipeline/accounts/` · account context files.
- `Pipeline/prospects/` · existing prospect files (`{slug}.md`).
- New info from one of: a CRM export (CSV/paste), call notes, or direct user input.
- `Memory/kpi-ledger.md` · for prior pipeline-value rows and trend context.
- `_system/config.md` · escalation contact for any outreach drafts.
- `_system/rules.md` · routing and frontmatter conventions.

## Process
1. **Load state.** Read `Pipeline/deals.md`, scan `Pipeline/accounts/` and `Pipeline/prospects/` for the deals and accounts referenced. Note current stage, value, owner, next-step, and last-touch date for each open deal.
2. **Ingest new info.** Accept the CRM export, call notes, or user input. Normalize each item to a deal: account, contact, stage, value, owner, next-step, open-date, expected-close, last-touch, segment, competitor. Capture segment and competitor when the source names them (win-loss and sales-rep-analyzer read these; leave blank rather than guessing). If the source is ambiguous or unmappable, route the raw item to `Inbox/` rather than guessing.
3. **Reconcile deals.** For each existing deal, apply changes: move `stage`, update `value`, `owner`, `next-step`, and `last-touch`. Preserve deal history in-line (do not delete prior context). Use kebab-case slugs and ISO dates.
4. **Add new prospects.** For each new prospect not already tracked, create `Pipeline/prospects/{slug}.md` with universal frontmatter and fields: account, contact, source, stage, value, owner, next-step, last-touch. Link to or create the matching `Pipeline/accounts/{slug}.md` if an account file is warranted.
5. **Handle won/lost outcomes.** For each deal marked won or lost, write a decision note at `Memory/decisions/YYYY-MM-DD-{slug}.md` (frontmatter + outcome, value, reason, segment, competitor, close-date, what-worked / what-failed, lessons). Record the close-date and carry segment and competitor onto the deal row so win-loss can cluster by them. Mark the deal's `status` accordingly in `Pipeline/deals.md`.
6. **Recompute pipeline value.** Sum open-deal values into a total pipeline value; tally `deals-won` and `deals-lost` for the period. Tag each figure with its `source` (e.g. crm-export, call-notes, user-input) and a confidence level. One-time and recurring amounts are never added into one figure: sum each kind on its own (a one-time total, and a monthly total marked /mo), write each to its own ledger row, and name any deal with no value on record as unvalued, adding nothing for it.
7. **Append ledger rows.** Append (never edit) rows to `Memory/kpi-ledger.md` for `pipeline-value`, and for `deals-won` / `deals-lost` when outcomes occurred, using the exact column order and a `confidence` from {confirmed, reported, inferred, stale}.
8. **Draft outreach only.** If any next-step implies contacting a prospect, write the message with `status: draft`, save it under the relevant prospect/account, and escalate to the contact in `_system/config.md`. NEVER send, email, or contact a prospect autonomously.
9. **Surface stalled + next actions.** Flag deals with no movement past the stall threshold (default: no `last-touch` update in 14 days, or stuck in-stage beyond its norm). List each stalled deal with its owner and a recommended next action, and present the period summary (new prospects, stage moves, won/lost, new pipeline value).
10. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Updated `Pipeline/deals.md` (stages, values, owners, next-steps, statuses).
- New prospect files at `Pipeline/prospects/{slug}.md` (one per new prospect).
- Updated/created account files at `Pipeline/accounts/{slug}.md` as needed.
- Decision notes at `Memory/decisions/YYYY-MM-DD-{slug}.md` (one per won/lost deal).
- Appended rows in `Memory/kpi-ledger.md`:
  - `| YYYY-MM-DD | pipeline-value | <baseline> | <current> | <target> | <source> | <confidence> | <note> |`
  - `| YYYY-MM-DD | deals-won | <baseline> | <current> | <target> | <source> | <confidence> | <note> |` (when applicable)
  - `| YYYY-MM-DD | deals-lost | <baseline> | <current> | <target> | <source> | <confidence> | <note> |` (when applicable)
- Any outreach saved as `status: draft` (never sent), with an escalation flag to the `_system/config.md` contact.
- A returned summary: stage moves, new prospects, won/lost outcomes, recomputed pipeline value, and the stalled-deal list with next actions.

## Guardrails
- Human-approval gate: NEVER autonomously send, publish, email, or contact a prospect. All outreach is `status: draft` and escalated to the `_system/config.md` contact.
- `Memory/kpi-ledger.md` is APPEND-ONLY · never edit or reorder prior rows; only append new ones with the exact column set.
- Generated rollups carry `generated: true` and are never hand-edited.
- Every `.md` written carries universal frontmatter (type, status, owner, date, reviewed, tags >=2, confidential, source, generated).
- Agency firewall: only read the active client's pipeline; never read sibling `Clients/{slug}/` data. If an input is ambiguous or unroutable, send it to `Inbox/` instead of guessing.
- Route facts to canonical homes; use kebab-case slugs and ISO dates throughout.
- Never change pricing, alter `_system/permissions.md`, or delete deal history as part of an update.

## References
- `_system/config.md` (escalation contact)
- `_system/rules.md` (routing + frontmatter)
- `Memory/kpi-ledger.md` (append-only ledger spec)
- `Pipeline/deals.md`, `Pipeline/accounts/`, `Pipeline/prospects/`
- `Memory/decisions/` (won/lost notes)
