---
name: portfolio-watch
description: Owner-only agency roll-up that aggregates every client's health, trend, risk, and renewal into one portfolio board · run when /portfolio-watch, the owner says portfolio watch, how's the whole book doing, client health board, which accounts are at risk across all clients, renewal radar, or give me the agency overview.

---

# Portfolio Watch

Aggregate the whole client book into a single owner-only health board · per-client status, metric trend, risk flags, renewal radar, and growth opportunities · by reading each client's profile, goals, and recent reports under explicit owner permission. This is the one legitimate cross-client roll-up; the output is an aggregate for the owner alone and never leaks one client's specifics into another.

## When to use
- On a recurring cadence (weekly or monthly) when the agency owner wants a single view of the entire book: who's healthy, who's slipping, what renews soon.
- Before a leadership review, board update, or capacity-planning session that needs portfolio-level numbers (active clients, at-risk value, portfolio MRR).
- After a rough stretch across several accounts, when the owner asks "how's the whole book doing", "which clients are at risk", or wants a renewal radar across all clients.
- Any time the owner asks for a portfolio watch, a client health board, or an agency overview.

## Inputs
- `_system/permissions.md` · REQUIRED gate. Confirm the requester is `owner` with `clients: all` before reading across clients. If not owner, refuse and stop.
- `Clients/{slug}/profile.md` for every client · name, status, plan, value/MRR, renewal date, owner-side lead.
- `Clients/{slug}/goals.md` for every client · the per-client append-only ledger; read each tracked metric's latest `current`, `target`, `source`, `confidence`, and the prior row to compute trend.
- `Clients/{slug}/` recent reports, especially the latest `Clients/{slug}/reports/{date}-churn-watch.md` for that client (if present) · to inherit risk signals rather than re-derive them.
- `Operations/reviews/{prev-date}-portfolio.md`, if one exists · the prior board, so the new one can lead with what changed.
- `_system/config.md` · firm context and the escalation contact.
- `_system/rules.md` · routing, frontmatter, and Solo/Team vs Agency conventions.

## Process

### Phase 1 · PERMISSION GATE
1. Read `_system/permissions.md`. Confirm the requesting principal has `role: owner` and `clients: all`. If the requester is a member or contractor, REFUSE · write nothing, return a one-line denial, and log the attempt to `_system/audit/`. This skill exists only for the owner. When the check passes, the board states it in one line: the principal, their role and client scope, and the file that says so. A check that leaves no trail cannot be told apart from a check that never ran.
2. Confirm profile is `agency`. On Solo/Team there is no client book to roll up; tell the user to use `pipeline-review` or `churn-watch` instead and stop.

### Phase 2 · LOAD (cross-client, aggregate-only)
3. Enumerate every `Clients/{slug}/` workspace. For each, read only `profile.md`, `goals.md`, and the most recent report(s) needed for status · nothing more than the roll-up requires. Record in the board, for each client, whether its read was done by a dispatched `portfolio-client` agent or inline, so the board carries its own orchestration trail.
4. From each `goals.md`, take the latest row per tracked metric plus its immediate prior row; derive a **trend** (`up`, `flat`, `down`, or `stale`) with the metric's `source` and `confidence`. Never edit any `goals.md`.
5. If a client has a recent `churn-watch` report, inherit its risk level and signals. Otherwise, infer a provisional risk read from goals (behind/regressed/stale metrics, missed targets) and mark those signals `inferred`.
6. If a prior `Operations/reviews/{prev-date}-portfolio.md` exists, load it to lead the new board with movement (improved, worsened, new client, churned).

### Phase 3 · AGGREGATE
7. Build the **per-client row**: client | status | headline metric + trend | risk flag (`high`/`medium`/`low`) | renewal date | one-line note. Keep each row to that client's own data only.
8. Build the **renewal radar**: every client with a renewal inside the window (default 90 days), sorted by date, flagged where metrics are weak going into it.
9. Build the **risk roster**: clients flagged `medium`/`high`, each tied to its source signal (inherited churn-watch path + date, or the specific behind/stale metric).
10. Build the **opportunities** list: clients beating targets, ripe for upsell/expansion/case-study, each pointing at the supporting metric.
11. Compute firm roll-ups, each tagged with `source` and `confidence`: `active-clients` (count of `status: active`), `at-risk-value` (sum of value/MRR for medium+high-risk clients), `portfolio-mrr` (sum of recurring value across active clients). Never invent a number; if a client's value is missing, exclude it and note the gap.

### Phase 4 · WRITE (owner-only)
12. Write the board to `Operations/reviews/{date}-portfolio.md` with `generated: true`, `confidential: true`, owner-only. Universal frontmatter. Sections in order: CHANGE-SINCE-LAST (re-run only), PORTFOLIO ROLL-UP (the three firm numbers), PER-CLIENT BOARD (one table), RENEWAL RADAR, RISK ROSTER, OPPORTUNITIES.
13. Append firm-level rows to `Memory/kpi-ledger.md` for `active-clients`, `at-risk-value`, and `portfolio-mrr`, in the exact column order with a `confidence` from {confirmed, reported, inferred, stale}. Append only · never edit or reorder prior rows. (These are firm metrics, so they live in `Memory/kpi-ledger.md`, NOT in any client's `goals.md`.) Each row's note carries firm aggregates only, never one client's figures, metrics, or risk flag: this ledger is loaded in every session, including sessions for team members scoped to a single client, so client specifics belong in the owner-only board and nowhere else. A firm number contradicted by an open signal is recorded no higher than `reported`, with the conflict named in the note: the ledger is append-only, so an overstated confidence can never be corrected once written.
14. Append a one-line entry to today's `Daily/YYYY-MM-DD.md`: portfolio watch ran, active-clients / at-risk-value / portfolio-mrr, and the high-risk client count.
15. Return the board headline to the owner: the three firm numbers, the high-risk clients, and the next renewals.
16. Close the signals loop before you hand anything back. If a required input was missing or stale, or two sources contradicted each other, append one row to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) naming the input, what was wrong with it, and the source you proceeded on. Then say so in the output. Narrating the gap without appending the row is the failure this step exists to prevent: append first, then describe. If every input was present and fresh and no two sources disagreed, append no row and say that instead. In the firm queue, describe a cross-client conflict in firm aggregates only, for the same reason. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
17. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Operations/reviews/{date}-portfolio.md` · the generated, owner-only board (`generated: true`, `confidential: true`); sections in order: CHANGE-SINCE-LAST (re-run only), PORTFOLIO ROLL-UP, PER-CLIENT BOARD, RENEWAL RADAR, RISK ROSTER, OPPORTUNITIES.
- Appended rows in `Memory/kpi-ledger.md` (firm ledger):
  - `| YYYY-MM-DD | active-clients | <baseline> | <current> | <target> | <source> | <confidence> | <note> |`
  - `| YYYY-MM-DD | at-risk-value | <baseline> | <current> | <target> | <source> | <confidence> | <note> |`
  - `| YYYY-MM-DD | portfolio-mrr | <baseline> | <current> | <target> | <source> | <confidence> | <note> |`
- One appended line in `Daily/YYYY-MM-DD.md` · watch ran, the three firm numbers, high-risk client count.
- A returned summary: the three firm numbers, high-risk clients, and upcoming renewals.

## Guardrails
- OWNER-ONLY: this is the single legitimate cross-client exception. Read `_system/permissions.md` FIRST; proceed only if the requester is `owner` with `clients: all`. Any non-owner request is refused and logged to `_system/audit/`.
- AGGREGATE-ONLY, NEVER LEAK: the board is a roll-up for the owner. NEVER write one client's specifics into another client's folder, and NEVER expose one client's data to a non-owner. The report lives in `Operations/reviews/` (firm space), is `confidential: true`, and is never placed inside any `Clients/{slug}/`.
- DRAFT-ONLY: this skill observes and reports. NEVER contact a client, send, post, change a renewal, or take any account action autonomously · a human runs every play.
- Reads only, with three write exceptions: its own report file, the three appended firm ledger rows, and the one-line Daily entry. Touch nothing under any `Clients/{slug}/`.
- `Memory/kpi-ledger.md` is APPEND-ONLY · never edit, reorder, or hand-edit a prior row; only append the three new firm rows with the exact column set. Firm metrics go here, never into a client's `goals.md`.
- PROVENANCE: every status, trend, risk flag, and firm number traces to a real file (path + date) or ledger row. Never invent a metric or a risk reason; if evidence is thin, mark it `inferred` and surface the gap. Exclude clients with missing values from the sums and note it.
- Every `.md` written carries universal frontmatter (type, status, owner, date, reviewed, tags >=2, confidential, source, generated); the report is `generated: true` and `confidential: true`, regenerated on re-run, never patched by hand.
- Route outputs to canonical homes; kebab-case slugs and ISO dates throughout.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output. Never silently work around bad context.

## Red flags
- A per-client row carries a status, trend, or risk flag with no `goals.md` row or report path behind it (you are narrating, not aggregating).
- One client's specifics (a named metric, a churn signal, a note) land inside another client's row or another client's folder.
- You are computing `at-risk-value` or `portfolio-mrr` while one or more clients have a missing value field, and you silently treated it as zero instead of excluding and noting the gap.
- You inferred a risk level from goals but left the signals unmarked `inferred`, so the board reads as confirmed when it is not.
- You are drafting or sending a renewal nudge, client email, or account action instead of stopping at an owner-only report.
- You edited, reordered, or reformatted a prior row in `Memory/kpi-ledger.md` or any `goals.md` rather than appending the three new firm rows only.

## Verification
- [ ] `_system/permissions.md` was read first and confirmed `role: owner` with `clients: all`; any non-owner run was refused, wrote nothing, and was logged to `_system/audit/`.
- [ ] Profile is `agency`; on Solo/Team the run stopped and pointed the user to `pipeline-review` or `churn-watch`.
- [ ] Every per-client status, trend, and risk flag cites a real file (path + date) or an inherited churn-watch report; nothing is asserted from memory.
- [ ] The three firm numbers (`active-clients`, `at-risk-value`, `portfolio-mrr`) each carry `source` and `confidence`, and any client with a missing value is excluded from the sums with the gap noted.
- [ ] Three rows appended to `Memory/kpi-ledger.md` in exact column order with a confidence from {confirmed, reported, inferred, stale}; no prior row edited or reordered; no firm metric written into any `goals.md`.
- [ ] The board lives only at `Operations/reviews/{date}-portfolio.md` with `generated: true` and `confidential: true`; nothing was written inside any `Clients/{slug}/`.
- [ ] No client was contacted, no renewal changed, no account action taken; the output is a draft for the owner.
- [ ] One line appended to `Daily/YYYY-MM-DD.md` and the headline returned to the owner (three numbers, high-risk clients, next renewals).

## Rationalizations
| Rationalization | Reality |
|---|---|
| "The owner asked verbally, I can skip the permissions.md check this once." | Read the gate file every run. The verbal ask is not the gate; a member impersonating an owner ask is exactly what the gate stops. |
| "This client's value is blank, I'll estimate it so the MRR sum looks complete." | An invented number poisons the firm ledger and every re-run that charts against it. Exclude the client, note the gap. |
| "I remember this account is shaky, I'll flag it high-risk without digging up the report." | A flag with no path is a guess wearing a label. Cite the churn-watch report or mark the goals-derived signal `inferred`. |
| "It's faster to drop one client's metric note into the other's row for context." | That is the leak the skill exists to prevent. Each row holds only that client's own data; cross-client specifics never travel. |
| "Renewal is 10 days out and metrics are weak, I'll just queue the nudge." | This skill stops at the board. Drafting or sending any client touch is a human's call; you observe and report, nothing else." |

## Orchestration
Fan out one `agents/portfolio-client` per connected client, each reading only its own client (the firewall holds). The owner skill merges the rows into the book; no client's numbers cross into another's. See `docs/orchestration.md`.

## References
- `_system/permissions.md` (owner gate · required; role/clients check)
- `_system/config.md` (firm context, escalation contact)
- `_system/rules.md` (routing + frontmatter, Solo/Team vs Agency)
- `Clients/{slug}/profile.md` and `Clients/{slug}/goals.md` (per-client status, value, renewal, metric trend)
- `Clients/{slug}/reports/{date}-churn-watch.md` (inherited per-client risk signals, where present)
- `Memory/kpi-ledger.md` (firm append-only ledger; confidence in confirmed/reported/inferred/stale)
- `Operations/reviews/{prev-date}-portfolio.md` (prior board, for change-since-last)
