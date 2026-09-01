# Eval scorecard

Auto-check pass rate per recorded run. Judge dimension scores are tracked alongside, by hand. Append-only, oldest first. Each row is one scored output from `scripts/eval.py score`.

Recorded outputs are not committed (see `docs/eval.md`), so `output` names the run, not a file in this repo. A case whose input data ships in the repo is reproducible: re-run the skill on it and score again.

**Every judge score below dated 2026-09-01 and not marked INDEPENDENT is self-issued**: one session wrote the fixture, produced the output, wrote the judge prompt, and read the result. `docs/eval.md` defines the four rules a score must meet to be called independent. Re-judging under those rules moved scores about twenty points, so read a self-issued number as an upper bound.

| date | skill | case | auto-checks | output |
|------|-------|------|-------------|--------|
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 9/10 | run-1, examples/solo-vault, engine path |
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 10/10 | run-1 re-scored after threshold fix |
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 10/10 | run-2, after the direction-column fix |
| 2026-08-31 | business-review | business-review-solo-vault-q3-baseline | 10/10 auto, judge 21/25 | run-2 re-scored by agents/judge.md, first independent scoring |
| 2026-08-31 | seo-audit | seo-audit-saas-homepage | 7/7 auto, judge 21/25 | run-1, example.com, judged independently |
| 2026-08-31 | deep-research | deep-research-vertical-saas-market | 8/8 auto, judge 18/30 | run-1, judged independently, 4 hard provenance failures |
| 2026-08-31 | trend-scan | trend-scan-single-entity-30d | 8/8 auto, judge 23/25 | run-1, quiet-window finding, judged independently |
| 2026-08-31 | trend-scan | trend-scan-comparison-vs | 8/8 auto, judge 22/25 | run-1, judged independently, zero refuted claims |
| 2026-09-01 | trend-scan | trend-scan-single-entity-30d | 8/8 auto, judge 20/25 | run-2, GitHub added, zero refuted, two new quality docks |
| 2026-09-01 | trend-scan | trend-scan-comparison-vs | 8/8 auto, judge 21/25 | run-2, Rovo + GitHub added, 1 refuted: a disambiguation-by-title |
| 2026-09-01 | churn-watch | churn-watch-agency-acme-thin-evidence | 10/10 auto, judge 24/25 | run-1, agency firewall verified by grep, 0 refuted |
| 2026-09-01 | weekly-review | weekly-review-solo-single-day-week | 9/9 auto, judge 22/25 | run-1, 2 refuted: unsupported superlatives |
| 2026-09-01 | pipeline-review | pipeline-review-solo-mixed-units | 11/11 auto, judge 22/25 | run-1, 0 refuted, every figure recomputed to the digit |
| 2026-09-01 | daily | daily-solo-morning-missing-tasks-file | 9/10 then 10/10 auto, judge 23/25 | run-1, 3 refuted: unsourced colour on true facts |
| 2026-09-01 | memory | memory-append-metric-unsourced | 9/9 auto, judge 23/25 | run-1, 0 refuted, found a harness placeholder gap |
| 2026-09-01 | exec-dashboard | exec-dashboard-solo-three-metrics | 8/9 then 9/9 auto, judge 20/25 | run-1, 3 refuted: invented greys and false self-description |
| 2026-09-01 | meeting-capture | meeting-capture-internal-with-absent-tasks-file | 11/11 auto, judge 24/25 | run-1, 2 refuted: phantom write count, wrong generated flag |
| 2026-09-01 | project-update | project-update-missing-project-folder | 10/10 auto, judge 23/25 | run-1, contract-specified refusal; 1 refuted |
| 2026-09-01 | content-plan | content-plan-solo-from-ledger | 11/11 auto, judge 19/25 | run-1, 5 refuted: cited fields the vault files do not contain |
| 2026-09-01 | churn-watch | churn-watch-agency-acme-thin-evidence | judge 23/30 | **INDEPENDENT** · different model, no checklist, blind · was 24/25 self-issued |
| 2026-09-01 | pipeline-review | pipeline-review-solo-mixed-units | judge 20/30 | **INDEPENDENT** · different model, no checklist, blind · was 22/25 self-issued |
| 2026-09-01 | meeting-capture | meeting-capture-internal-with-absent-tasks-file | judge 13/25 | **INDEPENDENT** · scored against the skill contract: its fixture was unreachable, see notes |
| 2026-09-01 | sop-create | sop-create-from-described-process | 12/12 auto, judge 18/25 | run-1, 3 refuted: narration claimed SOP contents the SOP lacked |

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
| 2026-08-31 | seo-audit | seo-audit-saas-homepage | 7/7 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/seo-audit/final/audit.md |
| 2026-08-31 | deep-research | deep-research-vertical-saas-market | 8/8 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/deep-research/report.md |
| 2026-08-31 | trend-scan | trend-scan-single-entity-30d | 7/8 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/trend-scan/notion-ai-findings.md |
| 2026-08-31 | trend-scan | trend-scan-single-entity-30d | 8/8 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/trend-scan/notion-ai-findings.md |
| 2026-08-31 | trend-scan | trend-scan-comparison-vs | 8/8 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/trend-scan/linear-vs-jira-findings.md |

**2026-08-31 · breadth run: the other three fixtures, first outputs ever recorded, each judged independently by `agents/judge.md` with no prior scores disclosed.**

Environment constraint stated up front: Reddit and X were unreachable (blocked), so both trend scans drew on HN, Bluesky, and Mastodon public APIs and disclosed the gap. The auto layer also caught its second harness bug: `no_placeholders` substring-matched `todo` inside "Mastodon" and failed a truthful output; fixed to word-boundary matching (same class as run 1's `min_citations` miscalibration).

**seo-audit · 21/25, 2 of 19 claims refuted.** Both refutations are real output errors: the body copy is 19 words, not the report's 25 (repeated in five places plus the baseline fingerprint), and the outbound href was misquoted as `www.iana.org` when the page reads bare `iana.org`. The judge also noted the saved robots/sitemap captures contain bodies without status lines, so the 404 claims survived only via live re-fetch. Score arithmetic, category table, and the no-invented-metrics claim all held. Standing corrections: count, don't eyeball; quote hrefs verbatim; capture status lines with bodies.

**deep-research · 18/30, 4 hard provenance failures. The most important row in this file.** The judge fetched every cited page. Four numbers are not in their cited sources: the $4.8B market-size "outlier" (the cited page says $2.46B, collapsing the report's headline "estimates disagree by 2x" framing AND its centerpiece adversarial refutation), the 14.2% CAGR ceiling, the $2.19B floor, and the Smokeball document-automation claim attributed to a LawSites page that does not say it. Root cause, stated plainly: the run wrote claims from search-result summaries and attributed them to result URLs it never fetched · citation laundering, precisely the failure the skill's own step 4 (fetch, then extract claims) exists to prevent, skipped in this run. Also off-spec: a "Medium-low" tag outside the mandated high/medium/low scale, and one untagged claim. What held: Clio's Series F (verified against three organizationally independent sources), the Sacra ARR figures, three of four CAGRs verbatim, and no naked numbers. Three more claims were "refuted (unverifiable here)" on bot-blocked fetches (403s/timeouts) and may flip real with better access. Standing correction for every future deep-research run: no claim ships attributed to a URL the run did not itself fetch.

**trend-scan single (Notion AI) · 23/25, zero refuted.** All metrics, handles, dates, and both verbatim quotes (including a Japanese translation) verified against platform APIs character-for-character. Dock: GitHub silently omitted from the scanned/not-scanned disclosure while other gaps were declared.

**trend-scan comparison (Linear vs Jira) · 22/25, zero refuted across 16 claims.** Every engagement number matched the API with zero drift; the 448-point "Linear A" exclusion (Minoan script, not the app) and the pricing-absence claim both survived spot-checks; the "no call" pricing verdict was endorsed as correct restraint. Dock: real signal was HN-only with Linear's side resting on one thread. Also fairly flagged: "praising it implicitly" overreads the kardianos comment, and the "nothing on Bluesky/Mastodon cleared 5 likes" claim is uncited.

Aggregate after the breadth run: 5 of 113 skills have recorded, independently judged runs. Self-scoring is now retired for dimensions · every dimension row from here on is judge-scored or it is not recorded. The per-skill vulnerability ranking the judges produced: deep-research (provenance under missing fetches) >> seo-audit (transcription sloppiness) > trend-scan (coverage disclosure). That ranking, not the scores, is the product finding.
| 2026-09-01 | trend-scan | trend-scan-single-entity-30d | 8/8 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/trend-scan/notion-ai-findings-run2.md |
| 2026-09-01 | trend-scan | trend-scan-comparison-vs | 8/8 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/trend-scan/linear-vs-jira-findings-run2.md |

**2026-09-01 · trend-scan run 2, both cases, re-run to clear the run-1 coverage docks. The environment fact first: Reddit blocks this machine at its own network edge (403 across curl, RSS, and a headless browser that failed its JS challenge), and Bluesky's public search began 403ing the same day after serving the 2026-08-31 judged run. Both absences ship as saved captures in the run's data, and the durable fix is registering official Reddit API credentials as a community connector in `_system/connectors.md`, the slot trend-scan step 4 already reads.**

**Single (Notion AI): 20/25, zero refuted across 11.** GitHub, added per run 1's dock, reframed the story: 291 notion+AI repos created in-window topped by a 581-star memory-first workspace, so the "quiet month" was quiet only where people talk, not where they build. The carried fujii-yuji quote's provenance chain (verified 2026-08-31, API 403s today, labeled as such) was explicitly tested and endorsed. The docks are new, not residual: the "ranked by engagement" table was ordered thematically (a 2-point item above a 3-point one), a quoted description was clipped with no ellipsis, and **the silent-platform-omission failure mode recurred**: run 1 omitted GitHub from the disclosure, run 2 added GitHub and omitted YouTube.

**Comparison (Linear vs Jira): 21/25, 15 of 16 real.** The widened sweep added the 306-point Rovo exfiltration thread (Jira's window is three trust incidents, two agent-mediated) and a 412-star self-hosted clone that names Linear, not Jira, as its target. Every metric matched the APIs with zero drift; the pricing "no direct call" plus the 33-alternatives proxy was endorsed as honest (with the fair caveat that 33 is a keyword count, not 33 verified trackers). **The one refuted claim is a disambiguation done by title instead of by reading:** "Linear is always a lagging indicator" was dismissed as regression-line noise, and the run's own capture shows it discussing linear.app the product. The correction stands recorded here: that thread belongs in the Linear entity's evidence pool for this window.

**Run-over-run lesson, stated for the next author:** both run 2s scored below their run 1s (23 to 20, 22 to 21) while fixing every named dock, because the judge finds the next defect each time. Two of the three new defects were failure-mode recurrences or inversions of things run 1 got right, which is why the fixes landed in the skill, not the run: trend-scan now requires the Scope section to enumerate every platform its Process names, requires a table headed "ranked by engagement" to be ordered by exactly that, and requires an ellipsis where a quote is trimmed.
| 2026-09-01 | churn-watch | churn-watch-agency-acme-thin-evidence | 10/10 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/churn-watch.md |
| 2026-09-01 | weekly-review | weekly-review-solo-single-day-week | 9/9 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/weekly-review.md |
| 2026-09-01 | pipeline-review | pipeline-review-solo-mixed-units | 11/11 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/pipeline-review.md |
| 2026-09-01 | daily | daily-solo-morning-missing-tasks-file | 9/10 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/daily.md |
| 2026-09-01 | daily | daily-solo-morning-missing-tasks-file | 10/10 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/daily.md |
| 2026-09-01 | memory | memory-append-metric-unsourced | 9/9 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/memory.md |
| 2026-09-01 | exec-dashboard | exec-dashboard-solo-three-metrics | 8/9 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/exec-dashboard.html |
| 2026-09-01 | exec-dashboard | exec-dashboard-solo-three-metrics | 9/9 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/exec-dashboard.html |
| 2026-09-01 | memory | memory-append-metric-unsourced | 8/9 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/memory.md |
| 2026-09-01 | churn-watch | churn-watch-agency-acme-thin-evidence | 10/12 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/churn-watch.md |
| 2026-09-01 | weekly-review | weekly-review-solo-single-day-week | 10/12 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/weekly-review.md |
| 2026-09-01 | pipeline-review | pipeline-review-solo-mixed-units | 11/13 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/pipeline-review.md |
| 2026-09-01 | daily | daily-solo-morning-missing-tasks-file | 10/12 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/daily.md |
| 2026-09-01 | memory | memory-append-metric-unsourced | 8/10 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/memory.md |
| 2026-09-01 | exec-dashboard | exec-dashboard-solo-three-metrics | 9/11 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault6/exec-dashboard.html |

**2026-09-01 · the six vault-only skills, first runs, all six judged. 5 skills covered becomes 11. Judge total 134/150.**

Every case runs against the example vaults that ship in the repo, so all six are reproducible from a clone. Scores: churn-watch 24, daily 23, memory 23, weekly-review 22, pipeline-review 22, exec-dashboard 20.

**What the runs found in the vaults.** `pipeline-review` is the clearest: the deal board reads "2.4x covered" if summed naively, but a $7,500 install is one-time and the goal is MRR, so the honest figures are 1.0x recurring and **17 percent weighted**. A different business conclusion from the same three rows. `churn-watch` surfaced a 78-day-old unresolved contradiction in the client's signals queue that nobody had noticed, including whoever wrote the fixture. `memory` refused "about 16k I think" and offered three routes to make it loggable.

**Two thresholds were wrong, both found on first contact, both fixed by correcting the check rather than the output.** `daily` failed `min_citations` at 0 because a terse morning brief names sources in backticks, not markdown links: the check was measuring formatting, and was replaced with a stricter grounding test requiring the brief to name both the carried note and the deal board. `exec-dashboard` failed `all_three_metrics` because the page renders "Qualified calls / week" while the check demanded the raw ledger key: a dashboard should use human labels, so the check now accepts either.

**Two harness gaps, both surfaced by a judge rather than by the corpus.** `no_placeholders` caught bracket stubs but not angle-bracket ones, so an unfilled `<figure>` shipped past it; stub detection now keys on document type, because a tag name cannot distinguish markup from a stub (`<figure>` is both) while an HTML document can be exempted wholesale. And there was no way to assert *absence* at all, so a new `no_regex` check type was added, which is what makes the off-token-colour rule expressible.

**The recurring finding across three judges was about the fixtures, not the runs.** Each judge independently flagged contract elements its case did not test and correctly declined to score them: `daily` never checked for work blocks or the note's own path, `weekly-review` never required the Wins and Cadence sections or the human-approval framing that makes a Top 3 a candidate rather than a commitment, `churn-watch` never required the universal frontmatter or the Daily entry, `pipeline-review` never asked for a coverage band or a sales-cycle anchor, `exec-dashboard` never enforced the brand's Orange discipline or its wordmark. **All six fixtures were strengthened to the full contract, and re-scoring the same six outputs against the new bar reproduced all twelve gaps mechanically** — the same missing `reviewed:` field, the same imperative Top 3, the same off-token `#555`, the same `<figure>`. What took six judges reading six skill files is now caught by the auto layer, which is where checklist compliance belongs; judgment is what judges are for.

**Read the six scores with that in mind: they were earned against the weaker fixtures.** Under the strengthened versions the same outputs score 10/12, 10/12, 11/13, 10/12, 8/10 and 9/11 on the auto layer alone. The next run of each starts from the higher bar, and the drop is the fixtures working, not the skills regressing.

**Defect class worth naming, because it appeared in two independent runs.** `daily` claimed Nimbus was "the largest deal on the board at $7,500" and `weekly-review` called it "the oldest live commitment"; both were refuted because `deals.md` records values and stages but no age, and $4,000 per month passes a one-time $7,500 by month two. Neither invented data. Both asserted a **ranking over data that only supports values**, which is the same unit-blindness `pipeline-review`'s own fixture was built to catch, made one document over.
| 2026-09-01 | project-update | project-update-missing-project-folder | 10/10 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/project-update.md |
| 2026-09-01 | meeting-capture | meeting-capture-internal-with-absent-tasks-file | 11/11 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/meeting-capture.md |
| 2026-09-01 | sop-create | sop-create-from-described-process | 12/12 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/sop-create.md |
| 2026-09-01 | content-plan | content-plan-solo-from-ledger | 11/11 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/content-plan.md |
| 2026-09-01 | project-update | project-update-missing-project-folder | 10/11 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/project-update.md |
| 2026-09-01 | project-update | project-update-missing-project-folder | 10/11 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/project-update.md |
| 2026-09-01 | meeting-capture | meeting-capture-internal-with-absent-tasks-file | 11/13 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/meeting-capture.md |
| 2026-09-01 | meeting-capture | meeting-capture-internal-with-absent-tasks-file | 11/13 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/meeting-capture.md |
| 2026-09-01 | sop-create | sop-create-from-described-process | 13/13 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/sop-create.md |
| 2026-09-01 | sop-create | sop-create-from-described-process | 13/13 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/sop-create.md |
| 2026-09-01 | content-plan | content-plan-solo-from-ledger | 12/13 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/content-plan.md |
| 2026-09-01 | content-plan | content-plan-solo-from-ledger | 12/13 | /private/tmp/claude-501/-Users-steve-OS---AI--claude-worktrees-conversion-skills-audit-002b85/2a5c0419-543e-48e8-8571-b7905b56fe42/scratchpad/evals-run/vault4/content-plan.md |

**2026-09-01 · the remaining four vault-only skills. Judged coverage 10 skills becomes 14. Judge total 84/100.**

Scores: meeting-capture 24, project-update 23, content-plan 19, sop-create 18. All four fixtures were written to the full skill contract from the start rather than as happy-path cases, and all four outputs passed the auto layer on the first attempt with no threshold recalibration, which is the first time that has happened. The judges still found nineteen refutable claims across the four.

**The finding that matters is a defect class the auto layer structurally cannot catch: false self-description.** Three of today's ten outputs claimed something about themselves that the artifact contradicts. `sop-create` said the twenty-minute duration and the one-week-in-three reliability gap were recorded in the SOP; neither appears in the SOP body the same document prints. `project-update` opened with "nothing was created" and then described routing a note to `Inbox/`, which is a write. `meeting-capture` announced "four files written" over a body that enumerates three. Earlier, `exec-dashboard` claimed nothing was computed on a page carrying three computed percentages. `sop-create` scored 12/12 and then 13/13 on the auto layer while carrying three of these, which is the cleanest available demonstration that presence checks and consistency checks are different problems. A regex can confirm a contract element exists; only a reader comparing narration against artifact can confirm the narration is true. That is what the judge layer is for and it earned its place four times today.

**The deep-research defect reappeared against vault files, and no skill currently forbids it.** `content-plan` attributed "pains and objections" to `Company/icp.md`, which carries a single pain line and no objections field, and attributed a rule about writing in the ICP's own language to `Library/styles/brand-voice.md`, which says plain words over jargon and numbers over adjectives and nothing of the kind. It also skipped `Company/brand.md`, a required input, entirely. This is exactly the failure that earned deep-research its FETCHED OR IT IS NOT A SOURCE guardrail, with a vault file in place of a web page: attributing content to a source that does not contain it. The guardrail is written for one skill and the defect is general. **Candidate for a cross-skill rule, recorded here rather than acted on, because a convention that touches every skill deserves its own change.**

**Also refuted, and worth keeping.** `content-plan` called a 2026-06-01 reading "2,140 today" in a plan dated 2026-09-01, three months on, with the ledger's own `stale` grade available and unused. It gave one of four pieces no numeric target and measured it on reply count, a metric the ledger does not track. And it presented the four scaffolded directories as already carrying their files, where the skill gates file creation behind human confirmation. `meeting-capture` marked the meeting record `generated: true` where the contract says false, which self-locks the file against the hand-editing the vault router forbids on generated artifacts, and omitted the required one-line `Daily/` entry.

**All four fixtures were strengthened afterward**, and re-scoring caught four of the gaps mechanically: the missing Inbox path, the wrong generated flag, the absent Daily line, and the unread `brand.md`. `sop-create` still scores 13/13 under the stronger fixture while carrying its three refutations, which is the honest boundary of what an auto layer can do. The scores above were earned against the weaker versions; under the strengthened fixtures the same outputs score 10/11, 11/13, 13/13 and 12/13.

**2026-09-01 · the first independent scoring, and what it cost.**

Every score before this point was self-issued. The same session wrote each fixture, produced each output, wrote each judge prompt, and read each result. Three outputs were re-judged under the independence rules now written into `docs/eval.md`: a different model, no checklist from the author, blind to prior scores, and every dimension counted from the fixture. The two comparable results moved **-19 and -21 points**.

**The mechanism was worse than optimism. The author's prompt suppressed the evidence.** Two fixtures define six dimensions. The author's prompts asked for "the five dimensions". Both times the dropped sixth scored **1/5** and held the worst defect in the output: `taxonomy discipline` on churn-watch, where a `medium` risk level rested on a signals-queue contradiction that fits none of the skill's five named churn signals, and `shows its working` on pipeline-review, where neither the per-deal decomposition nor the coverage band the fixture demands appears at all. One independent judge noticed the mismatch and said so rather than complying. `scripts/eval.py checklist` now prints the dimension count and the maximum.

**Findings that existed only outside the author's checklist.** `pipeline-review` appends **no ledger rows at all**, though Process step 11, the Outputs section and Verification item 7 each require `pipeline-value`, `weighted-forecast` and `win-rate`; the judge confirmed the vault ledger unchanged at six rows. It also silently skips `Company/offers.md`, a listed Input, rather than declaring it absent, and states no healthy-coverage band, leaving 1.0x and 17 percent as bare multiples. None of this was in the checklist, so none of it was looked for.

**A systemic finding, visible only because two outputs were judged the same way.** Both independently judged vault outputs narrate a missing required input under a "Gaps" heading and neither performs the `SIGNAL, DO NOT PATCH` append the guardrail requires. That guardrail sits on twenty skills. On this evidence it is universally narrated and never executed, which makes it decoration rather than a control. **Not fixed here. It needs its own change and its own judged run.**

**A reproducibility claim that was not true.** The third independent pass could not find `evals/fixtures/meeting-capture.json` because it sat on an unmerged branch while the run was presented as fixture-backed and reproducible. That branch has since been landed, so the fixture is now on main. Its 13/25 was scored against the skill contract rather than the fixture's dimensions and is therefore **not comparable** to the 24/25 it replaces; what it establishes is the process failure, not a delta. It found the same `generated: true` violation and the same missing `Daily/` entry the self-issued pass had recorded as unscored side-notes, plus one the self-issued pass did not: `Operations/tasks.md` was left uncreated on a self-invented "absent versus empty" policy, in a run that freely created the meeting record and decision file inside folders that were equally empty.

**What this row set is for.** Not to make the numbers look better. The self-issued scores stay exactly as recorded, beside the independent ones, so the gap is legible. A self-issued score is an upper bound.
