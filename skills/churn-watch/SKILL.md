---
name: churn-watch
description: Scans customers and accounts for churn-risk signals and produces a ranked save list with recommended plays · run when someone says /churn-watch, churn watch, who's at risk, retention check, which accounts might cancel, renewal risk, or which clients are slipping.
---

# Churn Watch

Sweep the active book of accounts for early warning signs of churn · usage drops, silence, missed goals, open escalations, weak metrics into a renewal · and turn them into a ranked risk list with a recommended save play per account, escalating the worst before they slip.

## When to use
- On a recurring cadence (weekly or monthly) to catch at-risk accounts before they quietly cancel.
- Before a renewal cycle, QBR, or retention push, to know which relationships need a save play first.
- After a rough delivery period, a missed goal, or an unresolved escalation, when someone asks "who's at risk", "which clients are slipping", or wants a retention read.
- Any time someone asks for a churn watch, a save list, or "which accounts might cancel".

## Inputs
- Solo/Team: `Pipeline/accounts/` · every account file (status, value, renewal date, last-touch, owner).
- Agency: the ACTIVE client only · `Clients/{slug}/` (context, goals, meetings); never a sibling client.
- KPI source: `Memory/kpi-ledger.md` (Solo/Team) OR `Clients/{slug}/goals.md` (Agency) · for missed goals, stale metrics, and current-vs-target gaps.
- Recent `Operations/meetings/` notes (Solo/Team) or `Clients/{slug}/` meeting notes (Agency) · for last meaningful contact and open escalations.
- The prior churn-watch report for this scope, if one exists (`Operations/reviews/{prev-date}-churn-watch.md` Solo/Team, `Clients/{slug}/reports/{prev-date}-churn-watch.md` Agency) · the prior risk list, to show what changed since last watch.
- `_system/config.md` · the escalation contact for high-risk accounts.
- `_system/rules.md` · routing, frontmatter, and Solo/Team vs Agency conventions.

## Process

### Phase 1 · LOAD
1. Determine profile and scope. Solo/Team: enumerate every file in `Pipeline/accounts/`. Agency: confirm the ACTIVE client slug, then operate only inside `Clients/{slug}/` · never read a sibling client.
2. Read the ledger source for the scope: `Memory/kpi-ledger.md` (Solo/Team) or `Clients/{slug}/goals.md` (Agency). Note each tracked metric's latest `current`, `target`, `source`, and `confidence`. Never edit it.
3. Read recent meeting notes for the scope (`Operations/meetings/` or `Clients/{slug}/`). Record each account's last meaningful contact date and any open or unresolved escalation.
4. If a prior churn-watch report for this scope exists (`Operations/reviews/` Solo/Team, `Clients/{slug}/reports/` Agency), load it so the new report can lead with what changed (newly at-risk, recovered, worsened).

### Phase 2 · SCORE
5. For each account, evaluate the churn signals and cite the evidence (path + date) behind each:
   - **Engagement drop** · usage or activity declining versus its own baseline.
   - **Contact gap** · no meaningful touch past the silence threshold (default: no contact in 30 days).
   - **Missed goals** · a ledger/goals metric `behind` or `regressed` against target, or marked `stale`.
   - **Open escalation** · an unresolved complaint, bug, or dissatisfaction in the notes.
   - **Renewal risk** · renewal approaching (default: within 60 days) with weak or behind metrics.
6. Assign a **risk level** per account · `high`, `medium`, or `low` · driven by signal count and severity (an approaching renewal with weak metrics or an open escalation lifts an account toward `high`). Never invent a metric to justify a level; if evidence is thin, mark the signal `inferred` and say so.
7. For each at-risk account, write a **recommended save play**: the concrete next move (check-in, value recap, goal reset, escalation fix, renewal conversation) named to a specific Conversion Skills skill or owner action where it fits. Save plays are recommendations only · never executed here.
8. Compute the roll-up: `at-risk-count` (high + medium) and `at-risk-value` (sum of those accounts' values), each tagged with its `source` and a `confidence`.

### Phase 3 · WRITE + ESCALATE
9. Write the report with `generated: true` and universal frontmatter. Solo/Team writes `Operations/reviews/{date}-churn-watch.md`; Agency writes the active client's `Clients/{slug}/reports/{date}-churn-watch.md` (slug-scoped so per-client runs never collide, and the report stays inside the client's firewall). Sections in order: CHANGE-SINCE-LAST (re-run only), RISK LIST (one table: `account | risk level | signals/evidence | recommended save play`), then HIGH-RISK CALLOUTS.
10. Append rows to the ledger source (`Memory/kpi-ledger.md` Solo/Team, or `Clients/{slug}/goals.md` Agency) for `at-risk-count` and `at-risk-value`, using the exact column order and a `confidence` from {confirmed, reported, inferred, stale}. Append only · never edit or reorder prior rows.
11. Escalate every `high`-risk account to the contact in `_system/config.md`: surface the account, its signals, and the recommended save play as a flagged callout. Do not contact the customer.
12. Append a one-line entry to today's `Daily/YYYY-MM-DD.md` noting the watch ran, the at-risk count/value, and the high-risk names.
13. Close the signals loop before you hand anything back. If a required input was missing or stale, or two sources contradicted each other, append one row to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) naming the input, what was wrong with it, and the source you proceeded on. Then say so in the output. Narrating the gap without appending the row is the failure this step exists to prevent: append first, then describe. If every input was present and fresh and no two sources disagreed, append no row and say that instead. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
14. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Operations/reviews/{date}-churn-watch.md` · the generated risk list (`generated: true`); sections in order: CHANGE-SINCE-LAST (re-run only), RISK LIST, HIGH-RISK CALLOUTS.
- Appended rows in the ledger source (`Memory/kpi-ledger.md` Solo/Team OR `Clients/{slug}/goals.md` Agency):
  - `| YYYY-MM-DD | at-risk-count | <baseline> | <current> | <target> | <source> | <confidence> | <note> |`
  - `| YYYY-MM-DD | at-risk-value | <baseline> | <current> | <target> | <source> | <confidence> | <note> |`
- A high-risk escalation flagged to the `_system/config.md` contact (one callout per high-risk account; never customer-facing).
- One appended line in `Daily/YYYY-MM-DD.md` · watch ran, at-risk count/value, high-risk names.
- A returned summary: risk list headline, at-risk count and value, and the high-risk accounts with their save plays.

## Guardrails
- DRAFT-ONLY: save plays are recommendations. NEVER contact a customer, send, email, post, change a renewal, or take any account action autonomously · a human runs the play.
- Reads only, with three write exceptions: its own report file, the two appended ledger rows, and the one-line Daily entry. Touch nothing else.
- `Memory/kpi-ledger.md` / `Clients/{slug}/goals.md` is APPEND-ONLY · never edit, reorder, or hand-edit a prior row; only append the two new rows with the exact column set.
- PROVENANCE: every signal and risk level traces to a real file (path + date) or ledger row. Never invent a metric or a churn reason; if evidence is thin, mark it `inferred` and surface the gap.
- Agency FIREWALL: operate inside the ACTIVE client's `Clients/{slug}/` only; never read a sibling client; the report is `confidential: true`. Solo/Team writes to `Operations/reviews/`.
- Escalate high risk to the `_system/config.md` contact, not to the customer.
- Every `.md` written carries universal frontmatter (type, status, owner, date, reviewed, tags >=2, confidential, source, generated); the report is `generated: true` and regenerated on re-run, never patched by hand.
- Route outputs to canonical homes; kebab-case slugs and ISO dates throughout.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output. Never silently work around bad context.

## Red flags
- Assigning a `high`/`medium`/`low` risk level off a hunch, without naming the specific signals and a path+date behind each.
- Writing a save play that "checks in" or "emails" the customer, instead of a recommendation a human runs.
- Reading a sibling client under `Clients/` (Agency) to compare or borrow context, breaking the active-client firewall.
- Reporting an `at-risk-count` or `at-risk-value` with no baseline row and no `source`/`confidence` tag.
- Calling a metric `behind` or `regressed` when the ledger never tracked it, or editing the ledger instead of appending the two rows.
- Skipping CHANGE-SINCE-LAST on a re-run when a prior `{prev-date}-churn-watch.md` exists, so worsened/recovered accounts go unflagged.

## Verification
- [ ] Every signal cites a real file (path + date) or a ledger row; none invented, thin evidence marked `inferred`.
- [ ] Every risk level traces to its named signals, not a vibe; severity logic (renewal + weak metrics, open escalation) is shown.
- [ ] Two ledger rows appended (`at-risk-count`, `at-risk-value`), exact column order, each with `source` and a `confidence` from {confirmed, reported, inferred, stale}; no prior row edited or reordered.
- [ ] Report written to the correct home (`Operations/reviews/` Solo/Team), `generated: true`, universal frontmatter, sections in order.
- [ ] Agency firewall held: only the ACTIVE `Clients/{slug}/` was read, no sibling client; report is `confidential: true`.
- [ ] Every `high`-risk account escalated to the `_system/config.md` contact, not to the customer.
- [ ] Daily line appended with at-risk count/value and high-risk names; nothing sent, emailed, posted, or changed on any account.
- [ ] Every save play is a draft recommendation; no renewal date, account, or customer was touched.

## Rationalizations
| Rationalization | Reality |
|---|---|
| "Usage is obviously down, I don't need to dig up the file." | Cite the path + date or it's a guess. An uncited drop is an unfalsifiable claim a renewal call can't act on. |
| "This account is clearly cooked, just mark it high." | Risk level is signal count + severity, not a feeling. No named signals, no level. Mark it `inferred` and show the gap. |
| "I'll just peek at the other client to see what normal looks like." | The firewall is absolute. One sibling read leaks confidential data and burns the engagement. Baseline against the account's own history. |
| "Renewal's in 3 weeks, I'll just send the check-in myself." | DRAFT-ONLY. The skill recommends; a human runs the play. An autonomous customer touch is the failure mode, not the save. |
| "I'll fix that stale ledger row while I'm in there." | The ledger is append-only. Editing a prior row destroys the baseline every future watch charts against. Append the two new rows, nothing else. |

## References
- `_system/config.md` (escalation contact)
- `_system/rules.md` (routing + frontmatter, Solo/Team vs Agency)
- `Memory/kpi-ledger.md` / `Clients/{slug}/goals.md` (append-only ledger source, confidence in confirmed/reported/inferred/stale)
- `Pipeline/accounts/` (Solo/Team account files) or `Clients/{slug}/` (Agency, active client only)
- `Operations/meetings/` / `Clients/{slug}/` meeting notes (last contact, open escalations)
- `Operations/reviews/{prev-date}-churn-watch.md` (prior watch, for change-since-last)
