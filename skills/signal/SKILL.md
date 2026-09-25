---
name: signal
description: Capture a knowledge signal (a gap, a contradiction, a stale fact, or a correction) as one queue row, and triage open signals into scheduled fixes, when you say /signal, log a signal, that answer was wrong, this doc is stale, flag a gap, or triage signals
---

# Signal

Keep the vault's knowledge honest by closing the loop between using it and fixing it. A signal is anything that should change what the vault says: an answer that turned out wrong, two files that disagree, a context doc past its review date, a question the vault could not answer. Signals land in one append-only queue so nothing is lost, and triage turns the open ones into scheduled work.

## When to use
- A skill run, a client call, or your own reading surfaced something off · a wrong number, a stale claim, a contradiction between two vault files, or a question the vault had no answer for.
- Someone corrects an output that was built from vault context, and the correction should outlive the conversation.
- On a cadence (inside `/daily` triage or `/weekly-review`) to work the queue · decide per open signal whether to fix now, schedule it, or dismiss it with a reason.
- NOT for watching external channels for market or competitor deltas (use `/monitor`), and NOT for stress-testing a single claim before it ships (use `/doubt-check`); this queues fixes to the vault's own knowledge.

## Inputs
- The signal itself · what is wrong, missing, stale, or contradicted, in a line.
- The evidence · the file path, ledger row, meeting note, or conversation that exposed it.
- `Memory/signals.md` (Solo/Team) or the active client's `Clients/{slug}/signals.md` (Agency) · the queue this appends to.
- For TRIAGE · the open rows in the queue, plus `_system/rules.md` for routing conventions.

## Process
1. **Route the intent.** LOG (default) records one signal. TRIAGE works the open queue. State which is running in one line.
2. **LOG · classify.** Type is one of `gap` (the vault has no answer), `contradiction` (two sources disagree · name both), `stale` (a fact or context doc is past trust), `correction` (a human corrected an output · capture what they said, verbatim where it matters).
3. **LOG · scope.** Solo/Team signals go to `Memory/signals.md`. A signal about one client's context goes to that client's `Clients/{slug}/signals.md` · never to the house queue, and never naming a sibling client.
4. **LOG · append.** If the queue file does not exist, create it with the exact header. Append one row: `| YYYY-MM-DD | type | detail | evidence | open |`. Evidence is a real path or row reference · a signal without evidence is an opinion, mark it so in the detail. Never edit or reorder prior rows.
5. **TRIAGE · read the open set.** List every row with status `open`, oldest first. For each, propose one of: fix now (name the exact edit and the file), schedule (name the skill run or conversation that will fix it, e.g. a `/client` session or a context re-review), or dismiss (say why it is not worth fixing).
6. **TRIAGE · act on approval.** The human picks per row. For a fix, make the edit and cite the signal row in the change. For a schedule, add the action to `Operations/tasks.md`. Then flip that row's status cell to `resolved`, `scheduled`, or `dismissed` · the status cell is the only cell that ever changes.
7. **Report.** One line per row touched · what came in, what happened to it.
8. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- One appended row per logged signal in `Memory/signals.md` or `Clients/{slug}/signals.md` (header `| date | type | detail | evidence | status |`).
- On triage · updated status cells, any approved context edits (each citing its signal row), and scheduled actions in `Operations/tasks.md`.
- A one-line summary of the queue after the run · open, scheduled, resolved counts.

## Guardrails
- The queue is append-only except the status cell. Never edit a row's date, type, detail, or evidence; never delete or reorder rows. Corrections to a bad signal are a new row.
- Every fix made in triage needs human approval first, and cites its signal row. No silent context edits.
- Agency firewall: a client-scoped signal lives in that client's `Clients/{slug}/signals.md`, is `confidential: true` territory, and never references a sibling client.
- A signal is not a task. Work items go to `Operations/tasks.md` at triage; the queue only tracks whether the knowledge got fixed.
- No external sends, no deletes outside the rules above, and the KPI ledger is never touched by this skill.

## References
- `Memory/signals.md` (house queue) and `Clients/{slug}/signals.md` (per-client queue) · exact columns `| date | type | detail | evidence | status |`, status in {open, scheduled, resolved, dismissed}.
- `_system/rules.md` · routing, frontmatter, Solo/Team vs Agency conventions.
- `/daily` and `/weekly-review` · the cadences that surface and work the queue.
- `/memory` · durable facts and decisions; a resolved contradiction often lands there as a decision.
