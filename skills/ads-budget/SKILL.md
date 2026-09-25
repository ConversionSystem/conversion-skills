---
name: ads-budget
description: Allocate and pace ad budget across campaigns by return, find waste, shift spend to winners, and set a weekly pacing plan, run when asked to /ads-budget, "allocate budget", "pace spend", "where is my ad budget leaking", or "rebalance campaigns"
---

# Ad Budget
Rank campaigns by return, move spend off losers onto winners, and write a weekly pacing plan you approve before any live change.

## When to use
- Spend is flat but results are not, and you want to know which campaigns to cut or feed.
- A new week or month starts and you need a pacing plan against a fixed budget.
- A metric moved (cac up, roas down) and you want the spend shift that answers it.
- You are reviewing a client account and need a defensible allocation, not a guess.

## Inputs
- A spend export per campaign: spend, conversions, revenue, and dates. Pull from the ad platform UI export, or from a connector listed in `_system/connectors.md` if one is registered.
- The total budget for the period and any per-campaign caps or floors.
- Target cac and target roas. Read from `Company/strategy.md` (Solo/Team) or `Clients/{slug}/goals.md` (Agency). If absent, ask once and record the answer.
- Prior baselines from `Memory/kpi-ledger.md` so you compare against last period, not zero.
- Voice from `Library/styles/brand-voice.md` (Agency: the client's voice).

## Process
1. Confirm scope. Solo/Team: write to `Projects/{slug}/`. Agency: confirm the active client, write to `Clients/{slug}/`, set `confidential: true`, and never read a sibling client. Then, before any channel is planned, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel it prohibits is refused by name with its reason, never planned around or quietly swapped for a neighbour. A restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending any channel. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. Load the spend export and the targets. If a number is missing, mark it and lower confidence rather than inventing it.
3. Compute per campaign: spend, conversions, cac (spend / conversions), revenue, roas (revenue / spend). Carry the date range and the source for each row.
4. Rank campaigns by return against target. Sort into three buckets: winners (roas at or above target, cac at or below target), middle (one of two on target), losers (both off target).
5. Find waste. Flag every loser and every campaign spending above its cap for no return. Sum the dollars sitting in losers as the recoverable pool.
6. Propose the shift. Move the recoverable pool toward winners that have room to scale, respecting caps and floors. Keep a reserve line (default 10 percent) for tests so you do not starve learning.
7. Build the weekly pacing plan. Split the period budget into weekly targets per campaign, with a daily run-rate and a checkpoint date to re-pull and re-rank.
8. Write the allocation to `Projects/{slug}/final/ad-budget-{date}.md` (Agency: `Clients/{slug}/work/ad-budget-{date}.md`): the bucketed table, the proposed shift with dollar deltas, the weekly pacing plan, and the assumptions.
9. Append ledger rows for each metric that moved (spend, cac, roas) to `Memory/kpi-ledger.md`, one row per metric, with the export as source and a confidence value.
10. Stop at draft. List the exact changes for the operator to make by hand in the platform. Never touch a live budget or bid.
11. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Projects/{slug}/final/ad-budget-{date}.md` (Agency: `Clients/{slug}/work/ad-budget-{date}.md`): bucketed campaign table, recoverable waste total, proposed shift with dollar deltas, weekly pacing plan with daily run-rate and a re-pull checkpoint, and the assumptions and gaps.
- Appended rows in `Memory/kpi-ledger.md` for spend, cac, and roas, one per metric, columns exactly: date, metric, baseline, current, target, source, confidence, note. Confidence in {confirmed, reported, inferred, stale}. Prior rows are never edited.
- A short operator checklist of manual platform changes to apply after approval.

## Guardrails
- DRAFT-ONLY. Never change a live budget, bid, or campaign state. Output is a plan the operator applies by hand.
- PROVENANCE. Cite the export or connector for every number. Never invent a metric. Append a ledger row whenever a metric moves.
- FIREWALL (Agency). Active client only. Never read a sibling client. Client outputs carry `confidential: true`.
- VOICE. Match `Library/styles/brand-voice.md` (Agency: the client's voice).
- CONNECTORS. Ad platforms and analytics are optional connectors in `_system/connectors.md`. Default to a provided export. Credentials never live in the vault.
- Keep a test reserve so a rebalance does not kill learning, and respect every cap and floor the operator set.
- CONSTRAINTS FIRST. Before planning or recommending any channel, read `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel listed there as prohibited is refused BY NAME with its reason, never planned around, substituted silently, or hedged; a restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending paid spend.

## References
- `_system/connectors.md`
- `Company/strategy.md`
- `Clients/{slug}/goals.md`
- `Memory/kpi-ledger.md`
- `Library/styles/brand-voice.md`
