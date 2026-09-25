---
name: weekly-review
description: Roll up the past week into Daily/YYYY-Www-review.md leading with what is behind, then surface next-week Top 3 candidates and a follow-up nudge, when asked to /weekly-review, run a weekly review or close out the week
---

# Weekly Review

Compose the week's rollup: lead with what is behind, then wins, drag patterns, metric movement, cadence check, and next-week Top 3 candidates.

## When to use
- End of a working week (or start of the next), to close out the prior week and set direction.
- When asked to "run the weekly review", "roll up the week", "close out the week", or "do the Www review".
- Before a monthly `/business-review`, to feed it a clean week-by-week trail.

## Inputs
- The week's `Daily/YYYY-MM-DD.md` notes (Monday through Sunday of the target ISO week).
- `Pipeline/deals.md` · current deal stages and movement (Solo and Team modes).
- Any client reports under `Clients/{slug}/` that the operator owns · respect the agency firewall; read only the operator's own clients, never sibling clients.
- `Memory/kpi-ledger.md` · metric baseline/current/target rows for movement analysis.
- `Operations/reviews/` and the prior `Daily/YYYY-W(ww-1)-review.md` (last week's review) for cadence and carried-over Top 3.
- Target ISO week (default: the week just ended). Confirm the week number and its date range before reading.

## Process
1. **Resolve the window.** Compute the target ISO week (`YYYY-Www`) and its Monday–Sunday date range. Default to the week that just ended. List the `Daily/YYYY-MM-DD.md` files that fall inside it.
2. **Read the week.** Load each daily note in range, `Pipeline/deals.md`, the operator's own `Clients/{slug}/` reports, and `Memory/kpi-ledger.md`. Load last week's review (`Daily/YYYY-W(ww-1)-review.md`) if it exists.
3. **Reconcile the sources before you rank anything.** Where two files in the window disagree on the same fact, for example a deal board whose next step reads "second call 2026-06-23" and a same-day note whose open loops read "second call not booked", show both verbatim and say they disagree. Never resolve it toward the more comfortable reading and never drop the open loop; the disagreement is the finding, and a review that writes "scheduled" over a note that says "not booked" sends the operator to a call that is not on the calendar. Append one row to `Memory/signals.md` (Agency: the client's `Clients/{slug}/signals.md`) per contradiction, then proceed on the more recent source and say so in the review. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
4. **Lead with what is behind.** Before anything else, identify what slipped: carried-over Top 3 that did not land, deals that stalled, stale context (`reviewed` dates past their cadence), open rows in `Memory/signals.md`, missed cadence items. State it plainly at the top · this section opens the review.
5. **Collect wins.** Pull concrete wins from the daily notes and deal movement. Every win links to its evidence file (e.g. `[shipped landing page](../Projects/acme-relaunch/final/index.html)`). No win without a file reference.
6. **Name what dragged.** Identify the *pattern* behind the drag · a recurring cause (e.g. "discovery calls slipping to next day"), not a list of excuses. One pattern, stated honestly.
7. **Read metric movement.** From `Memory/kpi-ledger.md`, report each tracked metric's baseline → current → target and direction. Flag any row with `confidence: stale` as needing a refresh. Never edit or reorder ledger rows · read only.
8. **Cadence check.** Confirm whether the week's expected rituals ran (dailies written, reviews logged, pipeline touched). Note gaps.
9. **Next-week Top 3 candidates.** Propose three candidate priorities for the coming week, drawn from what is behind plus open deals and stale context. Mark as candidates, not commitments · the operator confirms.
10. **Compose the review.** Write `Daily/YYYY-Www-review.md` with full frontmatter (`generated: true`), in this section order: What's Behind → Wins → What Dragged → Metric Movement → Cadence Check → Next-Week Top 3 Candidates → Suggested Follow-up.
11. **Suggest a follow-up.** End with one concrete nudge: e.g. run `/business-review` if a month has closed, refresh the stale ledger rows flagged in step 6, or re-review context files past their cadence.
12. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Daily/YYYY-Www-review.md` · the generated weekly rollup, frontmatter `generated: true`, `type: review`, `status: final`, sections in the order above. Never hand-edited after generation; re-run this skill to refresh it.
- No KPI ledger rows are written by this skill · it reads `Memory/kpi-ledger.md` only. If the review surfaces a new confirmed metric the operator wants tracked, that is a separate append by the operator to `Memory/kpi-ledger.md` (append-only, exact columns, never reorder prior rows).

## Guardrails
- Generated artifact: `Daily/YYYY-Www-review.md` carries `generated: true` and is never hand-edited · re-run to refresh.
- Append-only ledger: read `Memory/kpi-ledger.md` only; never edit, reorder, or rewrite existing rows. New rows are the operator's manual append.
- Agency firewall: read only the operator's own `Clients/{slug}/` reports; never read sibling clients. If ownership is ambiguous, route the question to `Inbox/` and skip that client.
- Human-approval gates: Top 3 are candidates, not commitments, and follow-up is a suggestion · never auto-send, publish, or contact clients. Any outbound stays `status: draft`; escalate to the contact in `_system/config.md`.
- Honesty over comfort: "What's Behind" and "What Dragged" lead and name patterns, not excuses. Do not soften or bury the lede.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output. Never silently work around bad context.
- Size budget: keep the review within the context budget (<=150 lines); link to evidence files rather than inlining their content.

## References
- `Memory/kpi-ledger.md` (read-only source for metric movement)
- `Daily/YYYY-W(ww-1)-review.md` (prior week's review, for carry-over)
- `/business-review` (suggested monthly follow-up)
