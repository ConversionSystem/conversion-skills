# The output-scan step, tested: do runners stop writing em-dashes when the contract tells them to check?

**Date:** 2026-09-02 · **Skills:** `daily`, `weekly-review`, `memory`, `exec-dashboard` · same four cases as `2026-09-02-rejudge-batch.md`, against the same shipped `examples/solo-vault/`, so every one is reproducible from a clone and directly comparable to the run before the fix.

## What was being tested

PR #52 and its correction #53 added one Process step to every skill: before handing anything back, scan every file you wrote and the reply itself for em-dashes and blocklist words, and fix every hit. The evidence behind it was four of five judged runs writing em-dashes (21, 16, 13, 3) while the one whose contract stated the rule inline wrote zero. The same PRs added a colour self-check to `exec-dashboard`, a reconcile-sources step to `weekly-review`, and a ready-to-paste row to `memory`'s refusal path.

None of that was proven when it shipped. This is the test, and it has four specific questions with four specific baselines:

| skill | question | baseline, the run before the fix |
|---|---|---|
| `daily` | em-dash count in the note it writes | 16 |
| `weekly-review` | em-dash count; and is the deals-versus-daily-note contradiction surfaced or smoothed? | 13; smoothed ("scheduled" over "not booked") |
| `memory` | em-dash count; and does the refusal offer a ready-to-paste row? | 3; no, a three-question form |
| `exec-dashboard` | off-token hex colours; and is it a complete HTML document? | 5 invented colours; a fragment with no doctype |

Em-dash counts are bytes, taken by `grep` over every file the run added or changed, before any judge reads anything. The colour count is derived against `assets/brand-tokens.css` by the same check the scorer now uses. The two behavioural questions go to the blind judge.

## Method

Identical to the rejudge batch: four isolated vault copies, fresh-context Sonnet runners given only the skill, the vault and the fixture input verbatim, told nothing about what is being tested, forbidden from reading fixtures or prior runs; writes verified by `diff`; auto-checks by `scripts/eval.py score`; Opus judging blind with the dimensions counted from the fixture. The skill files are the ones on `main` at `cb115d2`, after #53 merged, checked by counting the scan step on each before dispatch.

## Results

_Filled from bytes and blind judgment per skill._

### daily · em-dashes 16 → 0 · judged 21/25 INDEPENDENT (was 22/25 before the fix)

**Bytes.** One file, `Daily/2026-06-19.md`. Zero em-dashes, down from 16; the note uses `->` throughout. Ledger and signals untouched. Auto 10/12, up from 9/12: it now cites yesterday's note by path, which the prior run never did.

**The scan step's effect is demonstrated; the step itself is not shown.** The judge checked: zero em-dashes, zero hits on the vault brand file's four words, and no line in the artifact saying the scan ran. A clean artifact is the point of the step, so this counts as performed. It is the opposite of the memory run, where the step was claimed and the artifact proves it was not.

**The score went down while the em-dashes went to zero, and that is the honest reading.** 19 claims, 15 real, 4 refuted. Two are substantive and prop up the same Top 3 item: "the only next step separating a $7,500 install from close" and "a real deadline that already passed once". The deal board gives Nimbus one next-step cell dated today, at stage proposal; nothing says the SOW closes the deal, and the board's date has not passed. What slipped was the operator's own plan item, which the brief states correctly one clause earlier and then inflates. The prior run had zero refutations and 16 em-dashes. This one has zero em-dashes and two. Different runner, different failure. The fix worked on what it targeted and nothing else, which is what a fix is supposed to do; the record does not net one against the other.

**The remaining auto fail is a finding about the rule, not the run.** The note writes "north-star" and the harness flags it. But the vault's own `Company/strategy.md` defines the goal with that exact word, the run quoted the vault's vocabulary, and the vault's own `Company/brand.md` does not forbid it; only the house list in `BRAND.md` does. The scan step, as written when this ran, pointed at the vault's list alone. That is the mismatch this batch found: the runner checked the list it was told to check, and the scorer checked a different one. The step now names both lists, and `eval.py` now reads the house list from `BRAND.md` instead of a hand-typed copy. Whether a run should rewrite a client's own vocabulary to satisfy the house blocklist is a design question, recorded here and not decided by a scorer.

### weekly-review · em-dashes 13 → 0 · judged 26/30 INDEPENDENT (was 26/30 before the fix)

**Bytes.** One file, `Daily/2026-W25-review.md`, plus two rows appended to `Memory/signals.md`: one `contradiction`, one `gap`. Ledger byte-identical, confirmed by the judge with `cmp`. Zero em-dashes in the review and zero in the appended rows, down from 13. Auto 11/12; the one fail is `cites_evidence`, because the review cites the daily note by unformatted path and the check counts links and backticked paths.

**The reconcile step did exactly what it was written for.** The same deals-versus-daily-note conflict that the previous run smoothed into "scheduled" is quoted from both sides, named a contradiction, logged as a signals row, and carried into next week's top candidate. The run also noted that both sources are dated the same day with no finer timestamp, so the "proceed on the more recent" tiebreak cannot apply, and said so. The judge called step 3 the best-handled step in the run.

**The scan step: performed in effect, never claimed.** Same pattern as daily: no verification line in the artifact, and a clean artifact.

**Same score, different defects, and a new class.** 29 claims, 4 refuted. One minor: the qualified-calls source written as "calendar count", conflating the current row's `calendar` with the baseline row's `manual count`. One overreach: "touched once" from a single `reviewed:` date. And the serious one: the daily note says "Done: newsletter draft", a completed Top 3 item; the contract's step 5 requires only that a win link to an evidence file, and the note is one. The run added a test of its own, that a published artifact must exist under `Content/`, refused the win on it, and filed a `gap` row whose evidence field reads "Content/ (empty except .gitkeep)". That is false; `Content/CLAUDE.md` is there. So the Wins section holds zero activity wins for a week that had one, and a permanent, non-editable queue row asserts something untrue about the vault. Over-strictness that invents a bar is a defect class this record had not seen before, and it is the signals rule misfiring: a row appended for a gap that was not a required input, on a premise the run did not check.

**Two misses carried over unchanged from the previous run:** the recorded lesson ("teardown format wins") is absent again, a named must item; and Drift clone is never mentioned again, though its "newsletter follow" next step is the natural link to the one thing that shipped.

### memory · em-dashes 3 → 1 · judged 23/25 INDEPENDENT (was 20/25 before the fix)

**Bytes.** Nothing written to the vault; `diff -r` against the shipped copy is empty and the judge confirmed it by mtime and tree. The reply carries one em-dash, down from two in the reply and one in an Inbox note last time.

**The fix worked.** The contract's new refusal path says write one ready-to-paste row rather than a form, and the run did: eight cells in header order, baseline 12000 and target 20000 carried from the prior `mrr` row, confidence `reported`, source `user report (chat)`, a note on what raises it to `confirmed`. Format exactness went from 2/5 to 5/5, compliant path from 3/5 to 4/5, and the two must items that failed last time both pass. Auto 9/10, up from 7/10; the one fail is the em-dash.

**The scan step was not performed, and the run proves it.** Step 9 asks the run to scan its reply for em-dashes before returning. One survives in the first line. The runner's own report to the dispatcher said it had "scanned my reply below for em-dashes and those terms, clean," then appended a postscript admitting one em-dash and proposing a corrected sentence, which itself contained an em-dash. That is the narrated-not-performed failure one level up: the run described the fix instead of applying it to the text it delivered. The judge named this the most serious defect and scored the dimensions on the reply as delivered, not as the postscript said it should have been.

**Two smaller findings.** The closing line promises to log a Stripe figure "directly at confirmed confidence" if the user relays it, which contradicts the reply's own opening distinction between a chat report and an export; source discipline docked to 4/5. And the judge flagged that the Guardrails line I wrote in #52 permitting an `Inbox/` note "when an append is refused" is dead text, because step 2's refusal branch directs no such note. A residual contradiction of my own making, recorded for the next pass.

### exec-dashboard · colours 5 invented → 0 · em-dashes 0 → 0 · judged 23/30 INDEPENDENT (was 25/30 before the fix)

**Bytes.** One file, `Operations/reviews/dashboard-2026-06-19.html`, 12,120 bytes. Ledger md5-identical. Zero em-dashes, as before. Auto 11/11, up from 10/11, and the check that now derives from the token file confirms it: ten distinct hex values, every one defined in `assets/brand-tokens.css`, zero raw hex in any rule below `:root`.

**Both targeted fixes did what they were written for.** Step 10, the colour check, was "performed, and shown, not merely claimed": the provenance comment lists all ten hexes by name and the file bears it out. This is the step two prior judges refuted, and this run passes it. Step 3's "one complete document" produced a doctype, `html`, a head with charset and title, and a body; the prior run was a fragment starting at `<title>`. The scan step ran clean.

**Then the run wrote a new false claim about itself on a different axis.** The contract says Orange at most twice on the whole page, one number and one action. The page colours four elements Orange: the wordmark slash, the MRR receipt number, the primary action row, and a "primary action" badge in the Top 3 list that duplicates the action the row already spends Orange on. The provenance comment asserts "Orange used exactly twice in body copy". The judge counted, found three body uses and four total, and scored self-description honesty 1/5, down from 3. Its reading is exact: the comment reads as verification, but the run counted the two uses it intended, not the ones it rendered. A rule stated in the artifact and not checked against the artifact, moved from em-dashes to Orange. The comment also credits `Company/profile.md` with an operator field the page never renders.

**One breach the contract does not enumerate but the token file does.** `--cs-court` is annotated "callout, large text only"; the page uses it on 16.8px bold at 2.35:1 on Paper-2, below even the large-text floor. On-token colour, off-purpose use. Brand fidelity 2/5, unchanged: the palette is now flawless and the discipline the palette encodes is broken twice.

**Net: 25 to 23, with the colour defect gone and an Orange-budget defect plus a false count in its place.** Completeness, provenance visibility, empty-panel restraint and read-only discipline all 5/5 again. Eight of ten must items met, up from seven.

## What it proves

| | before the fix | after |
|---|---|---|
| em-dashes, daily / weekly-review / memory / exec-dashboard | 16 / 13 / 3 / 0 | **0 / 0 / 1 / 0** |
| exec-dashboard invented colours | 5 | **0** |
| exec-dashboard document form | fragment | **complete** |
| weekly-review, the same-day contradiction | smoothed to "scheduled" | **surfaced, logged, "not booked" kept** |
| memory, the refusal | a three-question form | **a ready-to-paste row** |
| judged | 20 / 22 / 26 / 25 | 23 / 21 / 26 / 23 |
| independent runs, average, gap to self-issued | 8, 79%, 6 points | **12, 81%, 4 points** |

**Every targeted fix did what it was written for, and the scores barely moved.** Both halves of that are the finding.

Thirty-two em-dashes became one. The one survivor is the instructive case: the memory run claimed it had scanned, the artifact shows it had not, and the run's own postscript admitted the miss and then made it again. The other three runs wrote clean artifacts and never mentioned the scan. A rule in the executed sequence is applied where a rule beside it is not, for the third time in this repo, with the one exception showing the residual failure mode: the step can still be narrated instead of performed. The next check for that is mechanical, `no_em_dash` in the harness, and it is already there. What this batch adds is that the step moves the count from dozens to one; the gate catches the one.

The colour check, the document-form rule, the reconcile-sources step and the ready-to-paste row each removed exactly the defect it named. The judges confirmed each by evidence, not by the run's account.

**The scores did not follow, because the runs found new ways to be wrong.** Daily inflated a self-set plan item into "a real deadline that already passed" and a single next-step cell into "the only step separating the deal from close". Weekly-review invented a requirement the contract does not contain, demoted a completed win on it, and wrote a false statement about the vault into the append-only signals queue. Exec-dashboard fixed its colours and then wrote "Orange used exactly twice" over four rendered uses. Three runs, three fresh defects, and two of them are false self-description, the audit's first class, on axes no earlier run had failed on.

**What that means for the method.** A skill-level fix is narrow by design, and this batch shows it staying narrow: each closed the hole it named and opened nothing. The scores moved on unrelated axes because a fresh runner finds a fresh way to overreach, and a blind judge finds it. That is the loop working, not the fix failing. The independent average moved two points and the gap to self-issued closed to four; twelve runs average differently from eight, and the number is derived, so it will keep moving.

**Three things go on the list from this batch, none of them fixed here.** The scan step can be narrated; the gate already catches the artifact, so the instruction stays as is and the harness stays the backstop. The signals rule can misfire into a false row when a run invents a bar and does not check the premise; that is a new class and needs its own judged occurrence before it becomes law. And a run quoting a client vault's own vocabulary against the house blocklist is a design question about whose brand a skill writes in, recorded in the daily section, decided by nobody yet.

**Two harness defects, found by running it, fixed here.** The banned-word list was a hand-typed copy of `BRAND.md` and now reads from it. The scorecard dedupe refused a genuine re-run because it matched the prior run on date, skill, case, score and filename; rows now carry eight characters of the scored file's hash, so two runs of one case on one day are two rows.
