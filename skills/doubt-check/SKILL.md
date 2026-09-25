---
name: doubt-check
description: Adversarial check on a hard-to-reverse decision before you commit, extract and challenge every assumption then STOP or GO, triggers doubt check, stress test this decision, should we really do this, sanity check before launch. Run /doubt-check.
---

# Doubt Check

## When to use
Before a high-stakes, hard-to-reverse call: a price change, a discount, a launch, a large spend, dropping a feature. Use it when the cost of being wrong is high and you cannot quietly walk it back. Skip it for small, reversible bets. This skill recommends; a human makes the decision.

## Inputs
- The decision, stated plainly (what you intend to do, by when).
- The outcome the decision assumes (the payoff that makes it worth doing).
- The real numbers: relevant rows from `Memory/kpi-ledger.md` and any baseline in `Memory/`.
- `Company/strategy.md`, `Company/offers.md`, and `Company/icp.md` for context on what the decision touches.
- Past calls in `Memory/decisions/` and `Memory/lessons.md` for prior bets that went the same way.

## Process
1. CLAIM. Write the decision in one sentence and the outcome it assumes in one sentence. Example: "Raise the plan price 20 percent" assumes "revenue rises because fewer than 1 in 6 buyers leave." State the assumed payoff as a number, not a feeling.
2. EXTRACT. List every assumption the claim rests on, the ones that must all hold for the payoff to land. Cover demand (will buyers stay), supply (can you deliver), timing (is now right), and second order effects (what breaks downstream). Number them. A claim with zero listed assumptions is not done; dig until you have at least four.
3. DOUBT. For each assumption, write the one question that would break it if the answer goes the wrong way, and name the evidence that would settle the question. Mark each assumption shakiest, shaky, or solid based on how thin the evidence is.
4. JUDGE. Take the two or three shakiest assumptions and call the judge agent (`agents/judge.md`) to refute each one: have it argue the assumption is false and state what it would take to be sure. Record what it found. If the judge breaks an assumption the whole claim needs, that is your answer.
5. RECONCILE. Pull the real numbers. For every assumption, write what the ledger and the baseline actually say versus what the claim hoped. Flag each gap. Cite the source row; never fill a gap with a guessed number, mark it unknown and treat unknown as a risk.
6. VERDICT. Weigh it. STOP if a load-bearing assumption is shaky or unknown and the decision is hard to reverse. GO if the load-bearing assumptions are solid and the downside of being wrong is survivable. Set a confidence in {confirmed, reported, inferred, stale} and write the one number or test that would flip the verdict. The verdict is worked out by this run, so its confidence is `inferred` at most, however well each gap was checked: `confirmed` and `reported` describe the evidence rows, not the call made from them. Name the confidence of the load-bearing evidence beside it, and say which assumptions a source contradicts and which simply have none; an assumption with no evidence is unknown, not refuted.
7. RECORD. Write the decision, the assumptions, the doubts, the reconciliation, and the verdict to `Memory/decisions/YYYY-MM-DD-{slug}.md`. Append a row to `Memory/kpi-ledger.md` only if the check produced a measurable baseline or target.
8. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Memory/decisions/YYYY-MM-DD-{slug}.md` containing: the claim, the numbered assumptions, the doubts and their settling evidence, the judge findings, the reconciliation against the ledger, and a STOP or GO with a confidence and the flip condition.
- An optional appended row in `Memory/kpi-ledger.md` when a baseline or target was set: `| date | metric | baseline | current | target | source | confidence | note |`.
- A short verdict summary in the reply: STOP or GO, the confidence, the shakiest assumption, and the one thing that would change the call.

## Guardrails
- Draft only. This skill recommends; it never executes the decision, never sends, publishes, posts, or contacts anyone.
- Never invent a metric. An assumption with no evidence is marked unknown and counts as a risk, not a pass.
- Cite every number to its ledger row or source file.
- Agency firewall: if the decision belongs to a client, read only the active client folder, never a sibling.
- A confident GO does not override a human. The decision file is a recommendation; a person signs off.
- Bias toward STOP when the decision is hard to reverse and the evidence is thin. Reversible bets do not need this skill.

## References
- `Memory/kpi-ledger.md` for the real numbers, append-only.
- `Memory/decisions/` for prior calls and how they aged.
- `Memory/lessons.md` for bets that taught something.
- `agents/judge.md` for the refutation pass.
- `Company/strategy.md`, `Company/offers.md`, `Company/icp.md` for context.
