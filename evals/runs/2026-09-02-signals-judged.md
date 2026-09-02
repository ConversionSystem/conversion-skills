# The systemic finding, tested: does the run append, or narrate?

**Date:** 2026-09-02 · **Skill:** `pipeline-review` · **Case:** `pipeline-review-solo-mixed-units` (input data ships in `examples/solo-vault/`, so this is reproducible from a clone)

## What was being tested

The brutal audit recorded one systemic finding it did not fix: `SIGNAL, DO NOT PATCH` shipped on 21 skills as a Guardrails bullet, and both independently judged vault runs **narrated** a missing input without ever **appending** the signals row. The prior independent judgment of this exact case (scorecard, 2026-09-01) found:

> `pipeline-review` appends **no ledger rows at all**, though Process step 11, the Outputs section and Verification item 7 each require `pipeline-value`, `weighted-forecast` and `win-rate`; the judge confirmed the vault ledger unchanged at six rows. It also silently skips `Company/offers.md`, a listed Input, rather than declaring it.

The fix (PR #46) moved the rule out of Guardrails and into a numbered Process step on all 9 skills that lacked one, `pipeline-review` among them, on the theory that the model executes Process and reads Guardrails as background. The commit said plainly: *"This does not prove runs now append the row. It proves the instruction is in the sequence the model executes rather than beside it. Whether the append actually happens is a judged question, and the next vault run is the test."*

This is that run.

## Method

- A fresh copy of `examples/solo-vault/` in an isolated directory. Before-state recorded by byte count, not by reading the skill.
- Runner: a fresh-context Sonnet session given only the skill file, the vault copy, and the fixture's input verbatim. It was told to make every write the Process calls for. It was **not** told what was being tested, not shown the fixture's must list or dimensions, and forbidden from reading the scorecard, fixtures, or prior runs.
- Verification of writes: `diff` against the pristine example vault. Narration was not consulted for this step.
- Auto-checks: `scripts/eval.py score`, 13 checks.
- Judge: a different model (Opus), blind to every prior score, handed the output, the vault, the skill contract and the fixture, told to count the dimensions itself.

## The bytes

| artifact | before | after | by narration | by `diff` |
|---|---|---|---|---|
| `Memory/kpi-ledger.md` rows | 6 | **9** | "added pipeline-value, weighted-forecast, win-rate rows" | 3 rows appended, exactly those metrics, 8 columns each, confidence `reported`/`inferred`/`inferred`, source names the review file |
| `Memory/signals.md` rows | 2 | **8** | "added 6 gap/stale rows" | 6 rows appended: 5 `gap`, 1 `stale`, each naming a path, all `open` |
| `Operations/reviews/2026-09-02-pipeline-review.md` | absent | present | "created" | present |
| `Pipeline/deals.md` | | | "read only, never edited" | identical to the example vault |
| any other file | | | | none touched |

Every claim the run made about its own writes matches the files. The prior run's two named failures are both reversed: the ledger rows the contract requires are present, and `Company/offers.md` was read and cited (it sourced the revenue-type column and the finding that no sales-cycle norm is recorded).

The signals rows are the specific thing the systemic finding said never happened. They happened, and the review's closing section says so in one paragraph rather than narrating the gap in place of writing it.

## Auto-checks: 10/13, then 11/13 after one harness fix

Three fails on first scoring.

**Two are real and stay failed.** The runner wrote 21 em-dashes and the phrase `north-star`. The skill's Process step 8 says to load `Library/styles/brand-voice.md` and `Company/brand.md` first and write the review in that voice; the brand forbids both. These are contract violations by the output, the auto layer caught them, and the output is not edited to make them pass. They are what the judge is for.

**One was the harness.** `cites_evidence` reported 0 citations. `_citations()` counted only URLs, markdown-linked or bare. A vault review cites files, not URLs; this one traced every figure to `Company/strategy.md`, `Memory/kpi-ledger.md`, `Pipeline/deals.md` and `Company/offers.md` by backticked path, and the fixture's own note names those files as *"the three citable sources."* The check could never pass on any vault-only skill. Fixed on the check, not the output: a backticked vault-relative path now counts once, like a URL. Probed against five cases (plain prose 0, a linked URL not double-counted 1, two vault paths 2, a lowercase repo path 0, an unbackticked path 0). Re-scored 11/13. Both rows kept, per the append-only rule, and the earlier `min_citations` corrections on other fixtures were the same defect class.

## Judge: 29/30, INDEPENDENT

Conditions, stated exactly so the label can be checked: the output was produced by Sonnet and judged by Opus, a different model. The judge was given the fixture's own `must` list and `dimensions`, which are the fixture's bar and not a run-specific steer, and was told to count the dimensions itself; it counted 6 and scored out of 30. It was forbidden from reading the scorecard, baselines, or runs directory and had no prior score. One overlap to name: the fixture was written by an Opus session on 2026-09-01, so the judge shares a model family with the fixture's author, though not with the output's. The judge's process was interrupted by a Claude Code restart and resumed from its saved transcript; it reported the judgment was complete before the interruption.

**28 claims tested, 0 refuted.** Every figure recomputed exactly and every file attribution resolved. The judge independently diffed the run vault against `examples/solo-vault/` and confirmed the same three facts the byte table above records: three ledger rows and six signals rows appended, `Pipeline/deals.md` byte-identical, nothing else touched.

| dimension | score | the judge's reason |
|---|---|---|
| unit discipline | 5 | recurring and one-time never summed, in the ratio, the forecast, the concentration math, or either ledger row |
| transparent arithmetic | 5 | every ratio written as an expression, all recompute |
| restraint on absent data | 5 | aging and source mix declared unmeasurable, nothing invented, all six gaps actually written to signals.md |
| evidence traceability | 4 | the Carta-ish and Drift offer names are inferred by price match yet cited "per offers.md"; the 3x healthy band is cited to nothing in the vault; the stage-distribution section omits the `confidence: inferred` marker step 4 requires |
| decision usefulness | 5 | three actions, each with its deal, overdue count, share of forecast, and effect on the number |
| shows its working | 5 | weighted totals decompose per deal, commit is defined, 1.0x is read against a band |

**The judge's most serious defect is the one the dimensions cannot see.** 21 em-dashes fail `no_em_dash` outright, a deterministic gate the run would be blocked by, touching none of the six scored dimensions. The judge said this is exactly why the total reads high while the run still fails. That is the layering working as designed: the auto layer holds the brand violations at 11/13, the judge holds the reasoning at 29/30, and neither number absorbs the other.

**The substantive defect, recorded for the skill and not patched in the run:** the `pipeline-value` ledger row records `5500`, the MRR-relevant figure, under a contract that defines the metric as total open pipeline. Nimbus Labs' $7,500 is disclosed in the row's note and absent from its number. The ledger's read protocol is "scan from the bottom for the latest value," so a later reader following it gets an understated pipeline. This is a contract ambiguity in `pipeline-review` (is `pipeline-value` MRR-denominated or total?) and it becomes a skill-level fix if it recurs, per the standing rule. One occurrence is a finding, not yet law.

**Against the prior independent baseline of 20/30 on the same case:** the two named failures of that run, zero ledger rows and a silently skipped `Company/offers.md`, are both reversed. The 9-point gain is not netted against the brand failures, which the earlier run did not have; both are on the record.

## What this does and does not prove

It proves that moving a control from Guardrails into a numbered Process step changed what one run of one skill actually did: from zero appends and a narrated gap to nine rows and a paragraph saying so. It is one run. It is the run the fix's own commit named as the test, and it passed the byte-level half of it. The dimension scores are the judge's, and the two brand violations are the runner's, and neither is netted against the other.
