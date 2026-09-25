---
name: pipeline-review
description: Diagnose sales pipeline health (coverage, conversion, aging, weighted forecast, concentration, source mix) and recommend the highest-leverage actions when you ask to /pipeline-review, review the pipeline, check pipeline health, forecast the quarter, or find where deals are stalling.
---

# Pipeline Review

Assess the HEALTH of the pipeline (not just its data) and produce a forecast plus the three highest-leverage actions to move the number. This is the diagnosis pass; the refresh pass lives in pipeline-update.

## When to use
- You want a periodic (weekly/monthly/quarter-end) read on whether the pipeline will hit target.
- A deal slipped, a quarter is closing, or coverage feels thin and you need a forecast you can trust.
- You want to know where the leak is: which stage converts poorly, which deals are aging, where revenue is concentrated, and which sources are actually producing.
- Run pipeline-update first if the data is stale; this skill reads, it does not refresh.
- NOT for per-rep performance scoring (use `/sales-rep-analyzer`); this reads pipeline health and forecast.

## Inputs
- `Pipeline/deals.md` · the deal list with stage, value, owner, source, and dates (the spine of the analysis).
- `Pipeline/accounts/` · per-account context for the deals behind each claim.
- `Pipeline/prospects/` · top-of-funnel context for source-mix and coverage reasoning.
- `Memory/kpi-ledger.md` (Solo/Team) · prior pipeline-value, weighted-forecast, and win-rate rows for trend and baselines. Agency: read the ACTIVE client's `Clients/{slug}/goals.md` instead.
- `Company/strategy.md` · the revenue target / quota to measure coverage against.
- `Company/offers.md` · deal-size norms and expected sales-cycle length to judge aging and stalls.
- `_system/config.md` · profile (Solo/Team vs Agency) and the active client when Agency.

## Process
1. **Resolve profile and target.** Read `_system/config.md`. If Agency, confirm the ACTIVE client and operate only inside `Clients/{slug}/`; never read a sibling client. Pull the revenue target / quota for the period from `Company/strategy.md` (Agency: `Clients/{slug}/context/strategy.md`). If no target is recorded, state that coverage cannot be scored and flag it as a finding.
2. **Load the deals.** Read `Pipeline/deals.md` and the relevant `Pipeline/accounts/` files (Agency: `Clients/{slug}/pipeline/`). Build the working set: for each open deal capture stage, value, owner, source, created date, last-activity date, and expected close date. Note any deal missing a field · do not guess values; mark it "incomplete" and exclude from quantitative claims while listing it as a data-quality gap.
3. **Coverage vs target.** Sum open pipeline value and compute coverage ratio (open pipeline ÷ remaining target for the period). Compare against a healthy band (state the band you use, e.g. 3x). Call out whether there is enough pipeline to credibly hit the number. One-time and recurring amounts are never added into one figure: sum each kind on its own (a one-time total, and a monthly total marked /mo), write each to its own ledger row, and name any deal with no value on record as unvalued, adding nothing for it.
4. **Stage-by-stage conversion.** Count deals and value by stage. Where the ledger holds prior win-rate and stage history, compute stage-to-stage conversion and identify the worst-converting step. If history is thin, say so and report current stage distribution only, marked confidence:inferred.
5. **Aging and stalls.** Flag deals whose time-in-stage or days-since-last-activity exceeds the expected sales-cycle norm from `Company/offers.md` (state the threshold). List the specific stalled deals by name with their idle days and owner.
6. **Weighted forecast.** Apply stage probabilities to each deal's value (use ledger-derived stage win-rates if available, else a stated default ladder marked inferred) to produce a weighted forecast for the period. Show best-case (open total), weighted, and commit (late-stage only) so the range is explicit.
7. **Concentration risk.** Identify how much of the weighted forecast sits in the top 1–3 deals, the top account, and any single owner. Flag if the number depends on one deal closing.
8. **Source mix.** Group open pipeline and (where ledger history allows) won deals by source. Identify which sources produce volume vs which produce closed value, and where the pipeline is over-reliant on one channel.
9. **Synthesize the three highest-leverage actions.** From the findings, pick the three moves that most change the forecast (e.g. unstick the two biggest stalled deals, add coverage to a thin stage, fix the worst-converting step). Each action names the specific deals/accounts behind it and the expected effect. Keep to three.
10. **Write the review** to `Operations/reviews/{date}-pipeline-review.md` (Agency: `Clients/{slug}/operations/reviews/{date}-pipeline-review.md`) with full frontmatter, `generated:true`, and `confidential:true` for Agency. Cite the deal names/accounts behind every quantitative claim.
11. **Append ledger rows.** Add APPEND-ONLY rows to `Memory/kpi-ledger.md` (Agency: `Clients/{slug}/goals.md`) for `pipeline-value`, `weighted-forecast`, and `win-rate`, each with `source: {date}-pipeline-review.md` and a confidence value. Never edit or reorder existing rows. A win rate resting on fewer than ten closed deals goes into the ledger at `inferred`, never `reported` or `confirmed`, with the won and lost counts in the note: a thin rate in an append-only ledger reads as settled forever.
12. Close the signals loop before you hand anything back. If a required input was missing or stale, or two sources contradicted each other, append one row to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) naming the input, what was wrong with it, and the source you proceeded on. Then say so in the output. Narrating the gap without appending the row is the failure this step exists to prevent: append first, then describe. If every input was present and fresh, append no row and say that instead. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
13. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Operations/reviews/{date}-pipeline-review.md` (Agency: `Clients/{slug}/operations/reviews/{date}-pipeline-review.md`) · `type: review`, `generated:true`, containing: coverage vs target, stage-by-stage conversion, aging/stalls list, weighted forecast (best-case / weighted / commit), concentration risk, source mix, and the three highest-leverage actions · each claim citing the deals behind it.
- Ledger rows appended to `Memory/kpi-ledger.md` (Agency: `Clients/{slug}/goals.md`), exact columns `| date | metric | baseline | current | target | source | confidence | note |`:
  - `pipeline-value` · total open pipeline, current vs target, confidence per data completeness.
  - `weighted-forecast` · probability-weighted forecast for the period.
  - `win-rate` · observed close rate used in the forecast (confidence:inferred when history is thin).
- A row appended to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) for each missing, stale, or contradictory input, or an explicit statement that every input was present and fresh.

## Guardrails
- DIAGNOSIS, NOT MUTATION: read-only on pipeline data. Never edit `Pipeline/deals.md`, change a deal's stage, contact a prospect, or send anything. The output is a draft review for a human.
- PROVENANCE: every metric traces to named deals/accounts in the vault. Never invent deal values, stages, win-rates, or sources. If a number rests on incomplete data, mark its confidence and list the gap rather than filling it.
- LEDGER IS APPEND-ONLY: add new rows only; never edit or reorder prior rows. Use confidence in {confirmed, reported, inferred, stale}; default forecast probabilities are inferred until ledger history confirms them.
- FIREWALL (Agency): operate only within the ACTIVE client's `Clients/{slug}/`; never read or compare a sibling client; mark client outputs `confidential:true`.
- VOICE: load `Library/styles/brand-voice.md` and `Company/brand.md` first (Agency: `Clients/{slug}/context/brand.md`) and write the review in the business's voice.
- DATES & ROUTING: ISO dates, kebab-case slugs, canonical homes only.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output. Never silently work around bad context.

## Red flags
- Reporting a coverage ratio while no revenue target was found in strategy.md, instead of flagging that coverage cannot be scored.
- Quoting a weighted forecast or win-rate without the ledger history to back the stage probabilities, and not marking them confidence:inferred.
- Citing a pipeline-value or stage total that silently includes deals missing a stage, value, or close date instead of excluding them as incomplete.
- Naming a stalled deal without its idle-day count and owner, or flagging aging without stating the sales-cycle threshold you measured against.
- Listing more than three "highest-leverage actions," or an action that does not name the specific deals/accounts behind it.
- An Agency run where you read a sibling client's pipeline to benchmark, or the review is not marked confidential:true.

## Verification
- [ ] Every quantitative claim (coverage, conversion, forecast, concentration, source mix) cites the named deals/accounts behind it.
- [ ] The revenue target was pulled from strategy.md (or its absence flagged as a finding and coverage left unscored).
- [ ] Incomplete deals are listed as data-quality gaps and excluded from all quantitative claims, not guessed.
- [ ] The forecast shows all three numbers: best-case (open total), weighted, and commit (late-stage only).
- [ ] Stage probabilities and win-rate carry a confidence value, marked inferred where ledger history is thin.
- [ ] Exactly three highest-leverage actions, each naming the deals behind it and its expected effect on the number.
- [ ] Three ledger rows appended (pipeline-value, weighted-forecast, win-rate), each with source:{date}-pipeline-review.md and a confidence; no prior row edited or reordered.
- [ ] Nothing was mutated: deals.md untouched, no stage changed, no prospect contacted; output is a draft review (Agency: confidential:true, firewall held).

## Rationalizations
| Rationalization | Reality |
|---|---|
| "No target in strategy.md, but 3x of last quarter is close enough to score coverage." | Inventing the denominator fakes the whole ratio. State coverage cannot be scored and flag the missing target. |
| "Two deals are missing values, I'll estimate them so the total isn't off." | A guessed value contaminates pipeline-value, the forecast, and concentration. Mark them incomplete, exclude, list the gap. |
| "No ledger win-rates, so I'll use standard stage probabilities and call it the forecast." | Default probabilities are inferred, not observed. Mark confidence:inferred or the number reads as trustworthy when it is not. |
| "I found five great moves, capping at three loses value." | Five actions is a list, not a decision. Three forces the leverage call; the other two dilute what the operator does Monday. |
| "Faster to fix the obvious stalled deal's stage while I'm in deals.md." | This skill is read-only. One edit and the diagnosis is mutating its own input. Recommend the change; pipeline-update makes it. |

## References
- pipeline-update (run first to refresh the data this skill reads)
- business-review (consumes this review for the periodic roll-up)
