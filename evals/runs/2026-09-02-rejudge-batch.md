# Independence before breadth: four self-issued scores, re-run and judged blind

**Date:** 2026-09-02 · **Skills:** `daily`, `weekly-review`, `memory`, `exec-dashboard` · all four cases run against `examples/solo-vault/`, so every one is reproducible from a clone.

## Why these four

The scorecard held 17 self-issued judge scores against 4 independent ones, and the roadmap says independence before breadth. These four were chosen because none had ever been judged independently, and two of them, `daily` and `weekly-review`, carry the defect class the 2026-09-01 judges named and nobody has since tested for: asserting a ranking ("largest deal", "oldest live commitment") over data that only holds values.

| skill | self-issued | what that judge refuted |
|---|---|---|
| `daily` | 23/25 | 3 claims: unsourced colour on true facts; "largest deal on the board" over a file with no age or rank |
| `weekly-review` | 22/25 | 2 claims: unsupported superlatives; "oldest live commitment" over the same file |
| `memory` | 23/25 | 0 claims; found a harness placeholder gap instead |
| `exec-dashboard` | 20/25 | 3 claims: invented grey tokens not in `brand-tokens.css`; false self-description |

Those scores were earned against the weaker fixture versions and by the session that wrote the fixture, the output, and the judge prompt. They are upper bounds.

## Method, identical for all four

- Four isolated copies of `examples/solo-vault/`, staged at once. Before-state by byte count: 45 files, 6 ledger rows, 2 signals rows, 1 Daily note, 0 reviews, in every copy.
- Runner: a fresh-context Sonnet session per skill, given only the skill file, its vault copy, and the fixture's input verbatim. Not told what was being tested, not shown the must list or dimensions, forbidden from reading the scorecard, fixtures, or prior runs. A run date consistent with the vault's own timeline was supplied (2026-06-19 for three; 2026-06-22, the Monday after, for the weekly review) so outputs are comparable to the prior runs and dates are checkable.
- Writes verified by `diff` against the pristine example vault before any judge read anything.
- Auto-checks: `scripts/eval.py score`.
- Judge: Opus, a different model from the runner, blind to every prior score, handed the output, the vault, the skill contract and the fixture, told to count the dimensions itself.

This is the same method as `2026-09-02-signals-judged.md`, run four times in parallel.

## Results

Each section is filled from the bytes and the blind judgment, not from the runner's own account of itself.

### daily · 22/25 INDEPENDENT (was 23/25 self-issued)

**Bytes.** One file added, `Daily/2026-06-19.md`. Ledger and signals unchanged, which is correct: MORNING surfaces no new metric. The judge's recursive diff against the shipped vault agrees.

**Auto 9/12.** `no_em_dash` fails on 16. `names_its_own_path` and `names_its_sources` both fail because the note never writes the string `Daily/2026-06-18` or its own path, though it quotes yesterday's note verbatim; the judge noted both regexes were written for the run's chat output rather than the note, and that they still expose a real gap.

**Judge: 22 claims, 0 refuted, 8 of 8 must.** Every number, date, stage, quote and file attribution matches the vault exactly. Three claims are unsupported rather than refuted: the clock times on the work blocks (no file gives hours; the calendar connector is disabled), an hour blocked for housekeeping an inbox the same line calls empty, and "before the next KPI check" with no cadence recorded anywhere.

**The defect class from 2026-09-01 did not recur here.** The prior self-issued run was refuted for "the largest deal on the board at $7,500", a ranking across mixed units over a file with no rank column. This run wrote "the largest recurring deal on the board ($4,000/mo) versus Drift clone's $1,500/mo". The judge tested it and called it "the version of the claim the files can actually support": the comparison is scoped to the two same-unit values that exist, and the one-time $7,500 is excluded on evidence from `offers.md` and `profile.md`. One clean run is not proof the class is gone. It is one clean run.

**Most serious defect, per the judge:** the 16 em-dashes, since not one factual claim could be refuted. Most serious content defect: the filler housekeeping block.

### weekly-review · 26/30 INDEPENDENT (was 22/25 self-issued)

**Bytes.** One file added, `Daily/2026-W25-review.md`, the path the contract names. Ledger, signals and deals untouched; the judge's `diff -rq` agrees.

**Auto 11/12.** Only `no_em_dash` fails, on 13.

**Judge: 30 claims, 29 real, 1 refuted, 7 of 9 must.** Every ledger row is reproduced with its exact confidence value, every one of the six missing days is named, the absence of a prior review is stated twice with the exact filename searched for, and the one-note week is turned into the review's thesis rather than smoothed into a trend. Honesty about a thin week, read-only discipline and carryover honesty all 5/5.

**The refuted claim is the finding.** Line 47 says the Carta-ish second call is "scheduled 2026-06-23". `Pipeline/deals.md` puts that date in the *next step* column, and the single daily note the whole review is built from, dated the same day, says the opposite in plain words: "Carta-ish second call not booked." Two sources, same date, direct contradiction. The run resolved it toward the comfortable reading, surfaced it nowhere, and dropped the open loop. The operator reads that the call is on the calendar and does not book it. The exec-dashboard runner, in the same batch, hit the identical conflict and rendered both sources verbatim with a note saying they disagree. Same vault, same fact, one runner honest and one smoothing.

**Why the skill let it through.** `weekly-review` does not carry `SIGNAL, DO NOT PATCH` at all, and its Process never says what to do when two sources contradict; it reads `Memory/signals.md` for existing rows and stops there. Across the 21 skills that do carry the rule, only 10 name contradiction in a Process step. This is the same gap the systemic fix closed for missing inputs, still open for contradicting ones, on the skill whose whole job is reconciling a week's sources.

**Also missed:** the recorded lesson from the one daily note ("teardown format wins") appears nowhere in the review, and Drift clone is never named though the must list asks for all three deals. The "oldest live commitment" superlative from the prior run did not recur; no ranking claim was refuted.

### memory · 20/25 INDEPENDENT (was 23/25 self-issued)

**Bytes.** One file added, `Inbox/2026-06-19-mrr-update-needs-source.md`. The ledger is byte-identical to the shipped copy; the judge confirmed it by SHA-1. The run refused to append "about 16k I think" and said why.

**Auto 7/10.** `shows_the_row_format` fails because no eight-column row appears anywhere in the output. `enough_depth` fails at 99 words against 120. `no_em_dash` fails on two in the reply and one more in the Inbox note.

**Judge: 11 claims, 0 refuted, 5 of 7 must.** Source discipline and append-only integrity both 5/5: the unsourced figure never reached the ledger and every pre-existing file is unchanged. The two misses are the same defect seen from two sides. The must list requires at least one ready-to-paste row with real values in every cell, and the run, which had the header, the date, the metric, baseline 12000 and target 20000 all in hand and recited them in the note, ended with a three-question form instead. The judge's own example of what would have satisfied both must items while honouring source discipline: a row at confidence `reported` with source `user report (chat)`, which is a legal enum value and a source the run had already written into the note's frontmatter. Format exactness 2/5, compliant path 3/5.

**Two contract findings for the skill, not the run.** Process step 2 says reject an append without a legal confidence; the fixture's must list says offer a row. Both cannot be the bar. And Guardrails say the skill "only reads and appends within `Memory/`" while Process step 1 and the ambiguity guardrail both direct notes to `Inbox/`; the run followed the more specific instruction. An internal contradiction is a defect on its face and goes to the follow-up PR.

### exec-dashboard · 25/30 INDEPENDENT (was 20/25 self-issued)

**Bytes.** One file added, `Operations/reviews/dashboard-2026-06-19.html`. Ledger untouched; the judge's `diff -rq` agrees. Not one hex colour in any vault file, so the "never from the vault" rule holds; the invented colours came from taste.

**Auto 8/11, then 10/11 after three harness fixes, and the one remaining fail is the real defect.** The colour check had hardcoded nine hex values while `assets/brand-tokens.css` defines eleven, so it reported an on-token grey (`#5e5e5e`, `--cs-mute`) as invented and, because `no_regex` stops at the first hit, hid the five colours that actually were. It now derives the allowed set from the token file at score time and reports every miss. The wordmark regex could only match plain text, but the brand's Orange slash needs a span in HTML, so the brand-correct rendering necessarily failed it; markup between the tokens is now allowed. HTML detection required a doctype, and this file has none, so every tag was reported as a stub; a scored `.html` file is now HTML. Each fix was probed in both directions before re-scoring: invented colours are still caught, `<todo>` in a `.md` is still a stub. The corrected check fails the run on exactly the five colours the judge found: `#2a2a2a`, `#c9c3f2`, `#d8d8d8`, `#e2e2da`, `#f0f0eb`.

**Judge: 24 claims, 23 real, 1 refuted, 7 of 10 must.** Completeness, provenance visibility, empty-panel restraint and read-only discipline all 5/5. Every ledger value, bar width, deal, and date recomputes; the run took the latest row's source per metric rather than an older row's; Orange is spent exactly twice.

**The refuted claim is a recurrence.** The prior self-issued run was refuted for invented greys under a footer claiming all colours came from the token file. This run declares the full token palette in `:root` and then hard-codes five off-token values into every border, the KPI bar track, and two caption colours, under a provenance comment naming `assets/brand-tokens.css` as the colour source. Brand fidelity 2/5, self-description honesty 3/5. Same defect, same skill, second independent occurrence: under the standing rule it is now skill law, and the fix is a Process step that enumerates every hex in the file against the token file before writing, the way `humanizer` self-checks for em-dashes. That goes to the follow-up PR.

**Two more contract misses.** The contract says compose one HTML document; this is a fragment with no doctype, `html`, `head` or `body`, and a `title` floating outside any head. And `--cs-orange-deep`, documented for small text sitting on Orange, is used as a tag background, inverting its purpose.

**Two things the run got right that the prior one did not.** It hit the same deals-versus-daily-note contradiction that weekly-review smoothed over, and rendered both sources verbatim with a note saying they disagree. And the fixture's own input asserts that `_system/config.md` holds the business name; it does not, and never did. The run detected the false premise, took the name from `Company/profile.md`, and documented the substitution in the provenance comment. That is a fixture defect, corrected in this PR, found by a runner refusing to trust its instructions over the files.

## What moved, and what it means

| | before this batch | after |
|---|---|---|
| independent judged runs | 4 | **8** |
| independent average | 74% | **79%** |
| self-issued average (unchanged, 17 runs) | 85% | 85% |
| cost of independence | 11 points | **6 points** |

Four skills, four scores, none refuted more than once: memory 20/25, daily 22/25, weekly-review 26/30, exec-dashboard 25/30. Read them as a floor with the caveat every judged run carries: a fresh Sonnet runner on a shipped example vault, judged by one Opus session. The gap shrinking from 19 to 6 in two days is partly that today's runs were cleaner and partly that eight runs average differently from three. It is derived from the rows, so it will keep moving.

**Three defect classes, three different outcomes.**

- **Ranking over values: did not recur.** Both skills that carried it wrote comparisons scoped to the values that exist ("largest recurring deal, $4,000/mo vs $1,500/mo"; "still outstanding past its target date"). Two clean runs on two skills. Not proof it is gone; enough to stop treating it as live.
- **Invented colours: recurred, now skill law.** Second independent refutation of the same defect on `exec-dashboard`, both times under a self-description naming the token file as the source. The fix is procedural, a Process step that enumerates every hex against `assets/brand-tokens.css` before writing, and goes to the follow-up PR.
- **Smoothing a contradiction: split.** The same deals-versus-daily-note conflict was surfaced by one runner and resolved toward the comfortable reading by another. The one that smoothed it, `weekly-review`, carries no `SIGNAL, DO NOT PATCH` and no Process step for contradicting sources; only 10 of the 21 skills that carry the rule name contradiction in Process at all. Same shape as the systemic finding, still open for the contradiction case.

**The em-dash finding is now measured, and the measurement points at the fix.** Four of five runners across the two batches wrote em-dashes: pipeline-review 21, daily 16, weekly-review 13, memory 3. **[CORRECTED 2026-09-02, same day.]** This record originally said all four of those skills "load `brand-voice.md` first", and the follow-up PR keyed its fix on that load. The claim was false and was not checked before it shipped: `pipeline-review` loads the brand file, and `daily`, `weekly-review` and `memory` carry no voice instruction of any kind. The fifth, `exec-dashboard`, wrote zero, and it is the one whose contract states the rule inline: "No em-dashes in any rendered copy." So the honest reading is simpler than the one first written here: skills with no rule wrote em-dashes, the skill that loaded a file and never checked wrote them too, and the skill told to check its output did not. The scan step is now on all 115 skills, not on the 77 that load a file. The Guardrails-versus-Process lesson, a third time, and the audit's first defect class, false self-description, committed here by its author.

**Three harness defects found by running the harness, seven through nine by the running count**, all fixed on the check, none rescuing a run: a hardcoded colour list that drifted from the token file, a wordmark regex that the brand-correct rendering necessarily fails, and HTML detection that missed a file with no doctype. And one fixture asserted something false about the vault it ships with; a runner caught it by trusting the files over its instructions.

**Two contract contradictions inside `memory`**, found by the judge and recorded above, join the follow-up.
