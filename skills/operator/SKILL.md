---
name: operator
description: Daily autonomous operator that reads the OS, pulls enabled connectors within budget, synthesizes the day into the Daily note, routes durable facts to canonical homes, and escalates human decisions · triggers include /operator, run the operator, daily run, sync my day, catch me up, and schedule the operator.
---

# Conversion Operator

The daily autonomous operator that keeps the OS current: read, pull, synthesize, route, escalate, draft.

## When to use
- A scheduled or manual cadence run ("run the operator", "daily run", "sync my day", "catch me up", "process today").
- After meetings or a workday to fold transcripts, Slack, email, calendar, CRM, and PM activity into the OS.
- One-time setup to generate the operator's own run-prompt and (optionally) wire a cron schedule ("schedule the operator", "set up the daily run").

## Inputs
- Today's date (ISO `YYYY-MM-DD`) and cadence label (e.g. daily, twice-daily).
- Root router `CLAUDE.md` and `_system/config.md` (budgets, signature, escalation contact, active profile).
- `_system/rules.md`, `_system/connectors.md` (which connectors are ENABLED), `references/connectors.md`.
- The bundled iCalendar connector `skills/_lib/ics_calendar.py` when a calendar row in `_system/connectors.md` is `active`: run it against the registered `.ics` URL for today's window and read the meetings from its JSON. It is the only connector with a shipped implementation. Every other row in that registry is a declaration with no code behind it, so a run with no active calendar row reads the vault alone and says so rather than implying it checked anything external.
- Latest `Daily/` note and current state of `Memory/kpi-ledger.md`.
- Optional setup flag: generate-run-prompt and/or schedule-cron.

## Process
Phase 0 · Setup sub-flow (only when invoked for setup):
1. Read `_system/config.md` for cadence, signature, and escalation contact. Compose the operator run-prompt (a self-contained instruction to "run the operator for {date} at {cadence}") and write it to `Library/prompts/operator-run.md` (status:draft, generated:true).
2. If a scheduler is available, schedule the run-prompt on the configured cron cadence and record the schedule in `_system/state/operator-schedule.md`. If no scheduler exists, OUTPUT the cron expression + run-prompt verbatim for the user to wire manually and note this in the Daily synthesis. Do not assume a scheduler.

Phase 1 · Startup read-routine:
3. Read root `CLAUDE.md` to load the router map. Read `_system/config.md` for the per-category budgets (reads/writes/transcripts/emails/dms/housekeeping), the signature, and the single escalation contact. Read `_system/rules.md` for active guardrails and the current profile (Solo/Team/Agency).
4. Read the latest `Daily/YYYY-MM-DD.md` and the tail of `Memory/kpi-ledger.md` to establish yesterday's state and avoid duplicate work.

Phase 2 · Pull from ENABLED connectors only, within budget:
5. From `_system/connectors.md`, take only connectors with `status: active` (the connect skill's status vocabulary is {active, paused, draft, unavailable, revoked}). Pull each category · meetings/transcripts, Slack, email, calendar, CRM, PM · strictly within its budget cap in `_system/config.md`.
6. When a category cap is hit, STOP that category cleanly and record `ran out of budget on {category}` in the synthesis. Never exceed a cap to "finish." Agency profile: never read across into a sibling `Clients/{slug}/`.

Phase 3 · Synthesize the day:
7. Append a synthesis section to today's `Daily/YYYY-MM-DD.md` (create it with universal frontmatter if absent): what happened, what changed, open loops, budget notes. Stamp the section with the signature from `_system/config.md`.

Phase 4 · Route durable facts to canonical homes (never dump in the Daily):
8. Decisions → `Memory/decisions/{slug}.md` (with `source` + `confidence`). Metric movements → APPEND rows to `Memory/kpi-ledger.md` using the exact columns and a `confidence` of {confirmed, reported, inferred, stale}. Meeting notes → `Operations/meetings/{slug}-{date}.md`. Tasks → `Operations/tasks.md` or the owning `Team/{person}/tasks.md`. Pipeline movement → `Pipeline/` (Solo/Team only). Ambiguous entities → `Inbox/`, never guess.

Phase 5 · Escalate the few human decisions:
9. Collect only items that need a human (approvals, blockers, pricing/offer/permission changes). Escalate them to the ONE escalation contact in `_system/config.md`. Dedupe against prior escalations so the same issue never re-pings; record escalated items in `_system/state/escalations.md`.

Phase 6 · Draft-only for outbound:
10. Anything outbound (emails, DMs, posts, replies) is written `status:draft` into the relevant file and surfaced to the escalation contact. Never send, publish, delete, change pricing/offers/permissions, or contact clients autonomously.
11. Close the signals loop before you hand anything back. If a required input was missing or stale, or two sources contradicted each other, append one row to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) naming the input, what was wrong with it, and the source you proceeded on. Then say so in the output. Narrating the gap without appending the row is the failure this step exists to prevent: append first, then describe. If every input was present and fresh, append no row and say that instead. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
12. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Daily/YYYY-MM-DD.md` · synthesis section appended, signed (created with universal frontmatter if new).
- `Memory/decisions/{slug}.md` · one decision per file, with `source` + `confidence`.
- `Memory/kpi-ledger.md` · APPEND-ONLY rows: `| date | metric | baseline | current | target | source | confidence | note |`.
- `Operations/meetings/{slug}-{date}.md` · routed meeting notes.
- `Operations/tasks.md` / `Team/{person}/tasks.md` · routed action items.
- `Inbox/` · ambiguous-entity captures.
- Outbound drafts written `status:draft` in their owning files.
- `_system/state/escalations.md` · deduped escalation log; `_system/state/operator-schedule.md` · schedule record (setup).
- `Library/prompts/operator-run.md` · the operator's run-prompt (setup, status:draft, generated:true).
- A row appended to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) for each missing, stale, or contradictory input, or an explicit statement that every input was present and fresh.

## Guardrails
- Human-approval gates: never autonomously send messages/email/DM, publish, delete files, change pricing/offers, edit permissions, or contact clients · draft and escalate to the ONE contact in `_system/config.md`.
- Operator budgets in `_system/config.md` are hard caps per category; stop cleanly and note `ran out of budget on {category}`.
- KPI ledger is APPEND-ONLY: never edit, reorder, or delete prior rows; `source` + `confidence` required on every row and on every decision file.
- Firewall (Agency): never read a sibling `Clients/{slug}/`; every client file `confidential:true`; route ambiguous entities to `Inbox/`.
- Every written `.md` carries universal frontmatter (type, status, owner, date, reviewed, tags≥2, confidential, source, generated). Route facts to canonical homes; one concept per file; kebab-case slugs, ISO dates.
- Dedupe escalations against `_system/state/escalations.md` so the same issue never re-pings.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output. Never silently work around bad context.

## Red flags
- Pulling from a connector whose `status` is not `active` in `_system/connectors.md`, or pulling a category past its budget cap in `_system/config.md` to "finish it off."
- Writing a synthesis claim into the Daily with no transcript, message, or CRM record behind it, or appending a kpi-ledger row with a blank `source` or `confidence`.
- Dumping decisions, metrics, or meeting notes inline in the Daily instead of routing them to `Memory/`, `Operations/`, or `Pipeline/`.
- Editing, reordering, or back-filling an existing kpi-ledger row instead of appending a new one.
- An outbound email, DM, or post drafted without `status:draft`, or any move to send, publish, delete, or change pricing/permissions without escalating first.
- Guessing a client or contact for an ambiguous entity instead of dropping it in `Inbox/`, or (Agency) reading across into a sibling `Clients/{slug}/`.

## Verification
- [ ] Every connector pulled had `status: active` in `_system/connectors.md`; no paused, draft, unavailable, or revoked source was touched.
- [ ] No category exceeded its cap; any stop is logged as `ran out of budget on {category}` in the synthesis.
- [ ] Every synthesis claim traces to a specific pulled record (transcript, message, email, CRM/PM item); nothing asserted from memory.
- [ ] Every kpi-ledger row was APPENDED with all columns filled, including `source` and `confidence` from {confirmed, reported, inferred, stale}; no prior row was edited.
- [ ] Durable facts were routed to canonical homes (decisions, meetings, tasks, pipeline), not left in the Daily; ambiguous entities went to `Inbox/`.
- [ ] Every outbound item is `status:draft` and surfaced to the escalation contact; nothing was sent, published, deleted, or changed (pricing/offers/permissions/clients).
- [ ] Escalations were deduped against `_system/state/escalations.md`; no prior issue re-pinged.
- [ ] Every written `.md` carries universal frontmatter; Agency runs touched no sibling `Clients/{slug}/`.

## Rationalizations
| Rationalization | Reality |
|---|---|
| "The budget cap is too low to cover everything today, I'll just go over this once." | Caps are hard. Stop the category and log `ran out of budget on {category}`. Silently blowing the cap is how a run balloons and nobody trusts the next one. |
| "This metric is obviously up, I'll log the row and backfill the source later." | A ledger row with no `source` and `confidence` is noise the next run can't reconcile. No source, no row. |
| "It's a tiny reply, sending it saves the human a step." | Outbound is draft-only, always. One autonomous send to the wrong contact costs more than every step you saved combined. |
| "This decision is small, I'll just note it in the Daily." | The Daily is not a canonical home. Unrouted facts vanish at the next synthesis; route it to `Memory/decisions/{slug}.md` with source and confidence. |
| "I'm fairly sure this note belongs to that client, I'll file it there." | Fairly sure is a guess. Guessing breaks the Agency firewall and mis-files records. Ambiguous entities go to `Inbox/`, never a `Clients/{slug}/` you inferred. |

## References
- `references/connectors.md` · per-connector pull recipes, auth, and category budget mapping.
- `_system/connectors.md` · which connectors are ENABLED in this vault.
- `_system/config.md` · budgets, signature, escalation contact, cadence.
