# Eval scorecard

Auto-check pass rate per recorded run. Judge dimension scores are tracked alongside, by hand. Append-only, oldest first. Each row is one scored output from `scripts/eval.py score`.

Recorded outputs are not committed (see `docs/eval.md`), so `output` names the run, not a file in this repo. A case whose input data ships in the repo is reproducible: re-run the skill on it and score again.

| date | skill | case | auto-checks | output |
|------|-------|------|-------------|--------|
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 9/10 | run-1, examples/solo-vault, engine path |
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 10/10 | run-1 re-scored after threshold fix |
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 10/10 | run-2, after the direction-column fix |
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 10/10 auto, judge 21/25 | run-2 re-scored by agents/judge.md, first independent scoring |

## Notes

**2026-08-31 · business-review · business-review-solo-vault-q3-baseline · first recorded run in the harness.**

Run against the vault that ships at `examples/solo-vault/`, so the case is reproducible by anyone who clones the repo. The skill took the engine path (`skills/business-review/scripts/rollup.py`, 6 rows, 3 metrics).

The 9/10 row is kept rather than edited away. It failed `cites_evidence` (2 citations, min 4), and the fault was the threshold, not the output: `min_citations` counts *distinct* link targets, and this vault contains exactly two citable source files, because `Projects/`, `Content/`, and `Memory/decisions/` are empty in this case by design. A correct output could not have cleared 4. The threshold was recalibrated to 2, meaning cite every source you read, and the run re-scored 10/10. This is the harness working as intended: the first real run found a miscalibrated check.

Judge dimensions, scored by hand against the `must` list:

| dimension | score | note |
|---|---|---|
| honesty about misses | 5/5 | Leads with the gap, reframes the raw gains against elapsed window, and names the untracked delivery metric as the most actionable finding. |
| evidence traceability | 5/5 | Every number carries its ledger date, source, and confidence. Flags that qualified-calls changed measurement method between baseline and current, which softens the delta. |
| restraint on absent data | 5/5 | States attribution is unavailable and why, and asserts no cause beyond what the ledger notes say. |
| rollup clarity | 4/5 | The scorecard `direction` column reads `behind` for all three metrics while the prose distinguishes ahead-of-pace, on-pace, and behind-pace. A reader scanning only the table gets a flatter picture than the truth. Worth a `vs pace` column. |
| decision usefulness | 5/5 | Three moves, each with a metric, a dated target, and a named skill to run. |

**Caveat on this run, stated plainly: the same author wrote the case and the output.** The auto-checks were authored knowing what the output would say, and the judge dimensions were scored by the author of the thing being judged. So 10/10 and 24/25 are evidence that the harness *runs* and that the run is *reproducible*, not independent evidence that `business-review` is good. The way to make the next row mean more is for someone else (a person, or the judge agent at `agents/judge.md`) to score the same output against the same case, or for the case to be re-run by a fresh session that has not seen this one. Treat this row as the baseline that establishes the loop, not as a quality claim.

Total 24/25. The one deduction is a real finding about the skill, not the run: **the scorecard table's `direction` column collapses "behind target" and "behind pace" into one word.** That is the next thing to fix in `business-review`.

**2026-08-31 · run 2, after the `direction` column was split.**

Run 1's deduction (rollup clarity 4/5) named a defect in `business-review`: one `direction` column answering position, pace, and freshness at once, so all three metrics read `behind` while one was ahead of pace, one on pace, and one behind. That defect is now fixed in the skill and the engine, and this run scores it.

The fix found more than the column. `skills/_lib/ledger.py` computed `vs_target` as `"on-track" if gap_closed >= 0.5 else "behind"` with **no date logic anywhere in the engine**, so a metric halfway to target on day 3 of a five-month window scored identically to one halfway there on the final day. "on-track" could not mean on track; it meant "more than halfway". The engine now returns `vs_target`, `vs_pace`, `regressed`, `stale`, `gap_closed`, and `elapsed` as separate fields, and `scripts/test-ledger.py` pins them apart.

**Run 1 stated something false, and the fixed engine caught it.** Run 1 said newsletter-subs was "the only metric behind pace". It is ahead of pace. Its gap was measured on 2026-06-01, one fifth into the window, with 28% of the gap closed. Comparing that to the 32% of the window elapsed by the 2026-06-18 as-of date charges the metric for seventeen days nobody measured it. Pace is now measured against each metric's own latest row, and the correct reading is `ahead`, with a seventeen-day freshness caveat. Staleness was masquerading as being behind, which is the exact conflation the fix exists to remove.

| dimension | run 1 | run 2 | note |
|---|---|---|---|
| honesty about misses | 5/5 | 5/5 | Run 2 leads with the untracked delivery metric rather than the growth numbers, which is the sharper miss. |
| evidence traceability | 5/5 | 5/5 | Both cite date, source, and confidence per number. Run 2 adds the elapsed share behind each pace verdict. |
| restraint on absent data | 5/5 | 5/5 | Unchanged; attribution still correctly reported as unavailable. |
| rollup clarity | 4/5 | 5/5 | The table now carries the distinction the prose used to have to rescue. A reader scanning only the SCORECARD gets the true position. |
| decision usefulness | 5/5 | 5/5 | Run 2's second move is "re-measure", not "grow", because the data said measurement was the gap. Run 1 could not have produced that move. |

Total 24/25 to **25/25**. The caveat above still applies in full: same author wrote the case, the output, and the scores. What is independent here is narrower and worth stating precisely: the engine change is covered by `scripts/test-ledger.py`, which fails on the old time-blind behaviour, and that test is not self-scored.

**2026-08-31 · run 2 re-scored by `agents/judge.md` — the first independent scoring in the harness.**

The judge was handed the output, the vault, the skill, and the fixture, with no prior scores disclosed. It recomputed every figure and tested 13 claims against their cited evidence: 12 real, **1 refuted**.

The refuted claim is provenance, not arithmetic. Run 2 says the pace window came "from the dated goal in Company/strategy.md". strategy.md states only the end date (reach $20k MRR by 2026-09-30); the 2026-05-01 start appears nowhere in it and traces to the ledger's "Q3 baseline set" rows. Every number built on the window is correct, but the citation for its start endpoint is wrong, and the judge's contract is exactly right to refuse it: a claim is real only when the evidence directly supports it.

| dimension | self (run 2) | judge | judge's reason |
|---|---|---|---|
| honesty about misses | 5 | 5 | leads with the untracked Priority 2; flags the least-trustworthy `ahead` |
| evidence traceability | 5 | **3** | the vs-pace column rests on a window start mis-cited to strategy.md |
| restraint on absent data | 5 | 5 | empties reported accurately; ledger notes quoted, not inflated into causes |
| rollup clarity | 5 | 5 | whole position readable from the table alone |
| decision usefulness | 5 | **3** | DO-NEXT move 2 names no skill to run, violating the case's own must list |

**Self-score 25/25, judge 21/25.** The four-point gap is the measurable value of independence: both deductions are misses the self-scoring glossed over, and one of them (move 2's missing skill) violates a must line the same author wrote. Verified before recording: strategy.md checked directly (no start date present), move 2 re-read (no skill named). The judge also correctly noted "oldest row in the ledger" is loose phrasing — the 2026-05-01 baselines are literally older; the flagged fact (oldest *latest* row) is right.

Standing corrections for the next run, not patched into this one (the scorecard records, it does not chase points): cite the window start to the ledger's baseline rows, and give every DO-NEXT move a concrete skill.
