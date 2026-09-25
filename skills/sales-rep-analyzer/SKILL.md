---
name: sales-rep-analyzer
description: Analyze sales performance from Pipeline and a CRM export to surface conversion by stage and rep, cycle time, win rate, and coaching points when you ask to /sales-rep-analyzer, review sales reps, analyze the pipeline, or score rep performance
---

# Sales Rep Analyzer

Turn Pipeline data and a CRM export into a sourced read on who is closing, where deals stall, and what to coach.

## When to use
- You want win rate, cycle time, and stage conversion broken out by rep.
- A quarter or month closed and you need a performance review backed by the actual deals.
- A rep is underperforming and you want concrete coaching points, not a gut call.
- You are prepping a one-on-one or a forecast and need to know where the pipeline leaks.
- NOT for whole-pipeline health or a forecast (use `/pipeline-review`); this scores per-rep performance.

## Inputs
- `Pipeline/` deal files (Solo and Team profiles), one record per deal with owner, stage, amount, open date, close date, and outcome.
- A CRM export dropped in `Inbox/` (CSV or markdown table) with the same fields. Used to fill gaps and reconcile against `Pipeline/`.
- `Company/strategy.md` and `Company/offers.md` for target win rate, target cycle time, and deal size context.
- `Memory/kpi-ledger.md` for the prior win-rate baseline.
- Agency profile: read only the active client under `Clients/{slug}/`, never a sibling. Use that client's `goals.md` for their targets.

## Process
1. Resolve scope. Solo and Team read `Pipeline/`. Agency reads only `Clients/{slug}/Pipeline/` for the active client. Confirm the date window (default: trailing 90 days by close date).
2. Load deals from `Pipeline/` and the CRM export in `Inbox/`. Match records by deal id or by company name plus owner. Where the two disagree, prefer the source with the later timestamp and note the conflict.
3. Normalize fields per deal: owner (rep), stage, amount, open date, close date, outcome (won, lost, open). Drop deals missing an owner or a stage and list them as excluded.
4. Compute stage conversion. For each stage, count deals that entered versus advanced, and report the advance rate. Do this overall and per rep. Conversion needs stage history: a stage log, or the date each deal entered each stage. From a snapshot of current stages only, say stage conversion cannot be computed and compute none; an open date is not a stage-entry date.
5. Compute win rate per rep: won divided by (won plus lost) over the window. Compute the team win rate the same way. Cite the deal ids behind each numerator and denominator. A deal with no close date sits outside any window set by close date: name it and leave it out of every rate, never place it by its open date, its last activity, or any other date.
6. Compute cycle time per rep: median days from open date to close date for won deals. Flag reps whose median runs more than 30 percent over the team median.
7. Find the leak. Identify the stage with the steepest drop in advance rate per rep, and name two or three deals that died there as evidence. Without stage history (step 4), say the leak cannot be located and name none.
8. Write coaching points. For each rep, write two or three concrete actions tied to a number and a named deal (for example, "first-call to demo conversion is 22 percent versus 41 percent team; rework discovery on Acme and Borealis").
9. Compare to targets from `Company/strategy.md` (or the client's `goals.md`). Mark each metric against target as ahead, on, or behind.
10. Write the analysis to `Operations/reviews/{date}-sales-analysis.md` with front matter `generated: true`. Agency: write to `Clients/{slug}/Operations/reviews/{date}-sales-analysis.md` with `confidential: true`.
11. Append win-rate rows to `Memory/kpi-ledger.md`: one for the team and one per rep whose window holds five or more closed deals, using the exact columns. A rep with fewer gets no row, and the report says why: a noisy rate in an append-only ledger can never be taken back. Never edit prior rows. A win rate resting on fewer than ten closed deals goes into the ledger at `inferred`, never `reported` or `confirmed`, with the won and lost counts in the note: a thin rate in an append-only ledger reads as settled forever.
12. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Operations/reviews/{date}-sales-analysis.md` (`generated: true`), containing: scope and date window, excluded deals, stage conversion table (overall and per rep), win rate per rep with cited deal ids, cycle time per rep, the leak with named deals, per-rep coaching points, and a metric-versus-target line. Agency path: `Clients/{slug}/Operations/reviews/{date}-sales-analysis.md` (`confidential: true`).
- Appended rows in `Memory/kpi-ledger.md`, append-only, exact columns `| date | metric | baseline | current | target | source | confidence | note |`. One row for `team win rate` and one per rep with five or more closed deals in the window (metric `win rate {rep}`). `source` cites the report path and the deal ids; `confidence` is `confirmed` when both `Pipeline/` and the CRM export agree, `reported` when only one source has it, `inferred` when reconstructed from partial data, `stale` when the export predates the window.

## Guardrails
- Draft only. Never message a rep, update the CRM, or change a deal record.
- Cite the deals behind every claim. Every win rate, cycle time, and leak names the deal ids it rests on. Never invent a deal, a metric, or a quote.
- Append a ledger row whenever a win rate moves; never overwrite a prior row.
- Agency firewall: read only the active client's `Pipeline/`, never a sibling. All client outputs carry `confidential: true`.
- When sources conflict or a field is missing, say so in the report and lower the confidence rating rather than guessing.
- Numbers come from the deals on file. If the window has too few closed deals to be meaningful (fewer than five), say so instead of reporting a noisy rate.

## References
- `_system/rules` for vault-wide guardrails and confidence definitions.
- `Memory/kpi-ledger.md` for the append-only ledger contract.
- `Company/strategy.md`, `Company/offers.md`, and (agency) `Clients/{slug}/goals.md` for targets.
