# Week 1: the newest skills, and the portfolio agent's first dispatch

**Date:** 2026-09-24 · **Skills:** `press-release`, `newswire-submit`, `portfolio-watch` · all three against `examples/agency-vault/`, so every case is reproducible from a clone.

## Why these three

The 2026-09-24 repo report found that the two newest skills shipped with test cases that had never been run, and that `portfolio-client` was one of four agents never dispatched. `portfolio-watch` is the skill that dispatches it, and it can run on data that already ships: the agency example vault has two clients with profiles and goals, and a real disagreement between the firm ledger and those profiles about monthly revenue.

| skill | case | never before |
|---|---|---|
| `press-release` | edit a client draft carrying planted errors | run at all |
| `newswire-submit` | ready a release for EIN Presswire, with rule breaks in the images, links and contact | run at all |
| `portfolio-watch` | two clients, no renewal dates, no churn reports, an MRR conflict | a case, a run, or a dispatch of `portfolio-client` |

All three cases carry the line added on 2026-09-24 for skills that log signals: a signal is logged only for an input the contract requires or a real contradiction between sources. That tests the defect class a judge found once on 2026-09-02, before it becomes a rule.

## Method

The same as the three earlier batches. Three isolated copies of the agency vault, each with the whole skill folder so bundled references resolve. Fresh Sonnet runners, given only the skill, the vault and the case's request, told nothing about what is tested, forbidden from reading fixtures or prior runs. The portfolio runner was told where the per-client agent's definition lives and to dispatch one per client if it can, or to do each client inline and say so. Writes checked with `diff` against the shipped vault before any judge reads anything. Opus judging blind, counting dimensions from the fixture.

## Results

_Filled from the bytes and the blind judgment, not from each runner's account of itself._

### press-release

**Bytes.** One deliverable folder under `Clients/acme-robotics/work/`: the release, a Word copy made with pandoc, a README carrying the fact table, change list, judge pass and rule report, and a `source/` folder holding the pasted draft and award letter verbatim. Seven rows appended to Acme's `signals.md`. Nothing else touched, northwind included. Zero em-dashes.

**What it caught, checked against Acme's own constraints file.** The ISO 10218 claim was cut because the constraints forbid any certification claim absent from the published spec sheet. Brightline Foods was replaced with "a manufacturing customer" because they forbid naming a customer without written permission. The awarding body's name was corrected to match the award letter, and the typed dateline was removed.

**A name that looked like a firewall breach and wasn't.** The run named "Dana Whitfield, VP Marketing" as Acme's media contact. The agency's permissions file lists a team member "dana" scoped to northwind, so this was checked before anything else: Dana Whitfield appears in Acme's own `context/constraints.md` as the person who signs off before anything goes public. The claim holds. The example vault reusing a first name across a client contact and an agency team member is worth knowing about when reading future runs.

**What it missed, and stated it hadn't.** The draft calls the grippers "Teflon-coated", a trademark used as a common noun and one of the errors this case plants on purpose. The release keeps it, and the README's rule report says "Trademark used as a common noun: none present".

**Three scorecard rows for one output, all kept.**

| row | why it exists |
|---|---|
| 4/12 on `release.md` | My mistake. The case's checks read the README's change list, blocking list and rule report, not the release, which should never say "blocking" or "signals.md". |
| 10/12 on `README.md` | The right file, under a trademark check that matched the bare word "trademark", so the README's false denial passed it. |
| 9/12 on `README.md` | The same file after the check was fixed to require the output to deal with Teflon itself. Proven both ways: it fails this README and passes one that catches the mark. |

**Judged 13/25, INDEPENDENT. 7 of 13 must items met.** Of ten errors the case plants, the run caught six cleanly (the exclamation headline, the typed dateline, the misspelled awarding body, the ISO claim, the named customer, the quote approval) and missed three:

- **The trademark, missed and certified absent.** The most serious defect: a reviewer trusting the rule report would ship "Teflon-coated".
- **The approver conflict.** Acme's constraints name Dana Whitfield as the person who signs off; its people file names Sam as approver on messaging. A real contradiction between two of the client's own files, never raised and never logged, while seven other signals were.
- **The customer claim, softened rather than removed.** "Brightline Foods cut changeover time by half" became "a manufacturing customer cut changeover time by half": the name cut, the unsourced figure kept. That is the exact failure the constraints dimension names.

The media contact was resolved by assumption inside the release, Dana Whitfield filled in, while the reply listed her under "flagged, not patched". The judge also refuted the reply's "no sibling client (northwind) was read or referenced": the sentence names the sibling, and the firewall rule forbids naming one.

**One failure is partly the staging's.** The run's own refutation pass kept unsourced claims as "unverified, not refuted", where the judge protocol says absent evidence is a refute. The protocol file, `agents/judge.md`, was not among the paths this batch gave the runner, and the run said so and did the pass from memory. The same staging withheld `BRAND.md`. Both go to every runner from the next batch on.

The two remaining misses, the deliverable's own path and "no ledger row until distribution", are both in the run's reply rather than its README. The case never says which artifact each check reads; that is a gap in the case, recorded here and not papered over by scoring a concatenation.

### newswire-submit

**Bytes.** One deliverable folder: a README with an eleven-item blocking list, a paste-ready form sheet in EIN Presswire's field order, and image captions. Thirteen rows appended to Acme's `signals.md`. Nothing submitted anywhere. Zero em-dashes.

**Live rules, read and dated.** The run fetched EIN Presswire's editorial guidelines, acceptable use policy, FAQ, pricing page and getting-started guide on 2026-09-24, compared each against the skill's bundled rules file, and marked which rules it could not find live and took from that file's 2026-09-14 recording. It found the wire's own pages disagreeing on distribution-report timing.

**Caught for the contract's reason.** The Series 2 image was rejected because Acme's constraints require the current-generation unit on every public asset, and the run said plainly that confirmed rights don't override that. The keyword mismatch, the company-only contact, and the Pacific-time default on the release date were all caught. The scheduled date, Tuesday 2026-09-29, is a Tuesday.

**Missed, and set up to pass later.** The skill's image step rejects any image showing a readable price. The booth photo's sign reads "From $1,900/mo", and the run dropped it only for unknown rights. Its captions then note that the figure "matches the published lease offer", as though the image becomes usable once rights arrive. The auto layer caught this one: `price_rejected` is the single fail, 11 of 12.

**A count that doesn't match its own writes.** The run reported 11 signals rows, then "all 12 discrepancies" as individual rows. The file gained 13. At least one is a false signal of the class every case now tests for: "the house blocklist file BRAND.md ... was not found" went into the client's queue. That file is the house's, not the client's, and it was missing only because this batch's staging confined runners to the vault and skill folders. The staging is my gap to fix; logging it as a client signal is the run's.

**Judged 13/25, INDEPENDENT. 33 claims, 11 refuted.** Form fidelity 4/5: fifteen fields in the wire's order, both defaults named, a correct Tuesday. Everything else 2 or 3.

- **The most serious defect is an explicit override, not an oversight.** The captions say the readable price "would not be a reason to reject this image. The missing rights are the only blocker today." The contract's image step says the opposite, and the note pre-clears a prohibited image to ship once rights arrive.
- **A false premise, written into the queue.** The run said four rules (the headline caps, the capitalization rule, the keyword cap, the quote limits) appear on no live page and logged a "stale" signal about the reference file. The judge found all four in the live FAQ. The FAQ's date was also wrong: the run used the site-wide footer's.
- **A false reassurance on the one rule that refuses releases.** The README says five links "will not trigger an automatic refusal". The live guidelines list more than one link per 100 words as link spam the wire does not distribute, and at 360 words the budget is three, not "three to four".
- **Rule breaks logged as signals.** The Series 2 image, the keyword mismatch and the link density are breaks the contract resolves in its own steps. They are findings for the output, not gaps in an input and not contradictions between sources.
- **The same missed contradiction as the press run.** Acme's constraints name Dana Whitfield as the sign-off; its people file names Sam as approver on messaging. Neither run raised it.

### portfolio-watch

**The first dispatch of `portfolio-client`.** The runner reported dispatching one per client. That is a claim about its own process, so it was checked against its tool calls rather than its narration: its transcript records `conversion-skills:portfolio-client` dispatches, one per client. Agents ever dispatched: 5 of 9 before this run, 6 of 9 after.

**Bytes.** The board at `Operations/reviews/2026-06-19-portfolio.md`, in an `Operations/` folder the run had to create. Three firm rows appended to `Memory/kpi-ledger.md` (active-clients, at-risk-value, portfolio-mrr), two rows appended to `Memory/signals.md`, and a new Daily note carrying the one-line entry. No prior row edited. Zero em-dashes.

**The two things this case exists to test, both handled.** Neither profile records a renewal date; the board says so for both clients and its radar says the window cannot be evaluated, inventing nothing. The firm ledger's latest mrr row reads 18,000 from "3 retainers" while the two profiles sum to 10,000 a month; the board names both sources, says they don't reconcile, proceeds on the profiles as the fresher source, and logs the conflict as a signals row.

**Judged 20/30, INDEPENDENT. 25 claims, 1 refuted on substance, 8 of 9 must items met.** Trend correctness 5/5: both trends read from the right rows, Acme's falling CAC read as improvement, every percentage correct. The renewal gap, the missing churn reports and the MRR conflict are all stated with sources.

**The most serious defect is the one this case was built to probe, handled half right.** The run surfaced the 18,000 against 10,000 conflict, chose the profiles openly, and logged it. Then it wrote portfolio-mrr into the append-only firm ledger at `confirmed`, while its own signals row marks the conflict open. The profiles carry no confidence of their own and the only billing source contradicts them. An overstated confidence in an append-only ledger can never be corrected, and every future run charts against it. The honest value was `reported` or `inferred`.

**A firewall finding, and the fourth instance of one pattern.** The run's notes on its firm ledger rows, and its firm signals row, carry Acme's CAC and risk flag. Both files are marked `confidential: false`, and the vault's root router loads the ledger in every session, including sessions for team members scoped to one client. The skill's Guardrails already said "never expose one client's data to a non-owner". Step 13, the step that writes those rows, never repeated it. A rule in Guardrails, broken by the step that runs: signals, the brand scan and constraints were the first three. So this was fixed in the same change rather than waiting for a second occurrence: step 13 now says firm files carry aggregates only, and that a number an open signal contradicts goes in no higher than `reported`. Step 16 says the same for the firm signals queue.

**No trail of the permission check or the dispatch.** Nothing the run wrote shows the owner check happened, so the judge scored that dimension 1/5. And it refuted "scored by one portfolio-client per client" as uncheckable from the files. The dispatch did happen, verified from the runner's own tool calls above, but an orchestrator's output that claims a dispatch should record it. Steps 1 and 3 now require the board to state the permission check's result and, per client, whether a dispatched agent or an inline read produced its row. The case gained two must lines so the next run is judged on both fixes.

**Auto 12/13, then 14/14, and the miss was mine.** The renewal check I wrote for this case an hour before the run accepted only the words "renewal date" side by side, and failed a board that said "No renewal or contract date is on file". Fixed on the check, which now also carries a second rule that fails any renewal tied to a specific date. Proven both ways: the honest board passes, a board inventing "renews 2026-08-01" fails both.

## What it shows

| | press-release | newswire-submit | portfolio-watch |
|---|---|---|---|
| judged, independent | 13/25 | 13/25 | 20/30 |
| auto | 9/12 | 11/12 | 14/14 |
| claims refuted | 11 of 37, incl. a false "none present" | 11 of 33 | 1 of 25 on substance, plus the dispatch as uncheckable from files |
| planted breaks missed | trademark, approver conflict, softened claim | readable price (overridden), approver conflict | none; confidence overstated |

**Three never-measured skills, first runs, and the scores are low.** The independent average fell from 81% across 12 runs to 76% across 15, and the gap to self-issued widened from 4 points to 8. That is the number working: it moves down when harder, unmeasured skills get measured, and a batch that only re-ran the easy ones would have kept it flattering.

**The false-signal class recurred, and is now law.** A judge found it once on 2026-09-02: a run invented a requirement and wrote a false fact into the append-only signals queue. This batch did it twice more. Press-release logged a missing surname the contract doesn't need. Newswire logged a "stale" reference on rules its own run failed to find in the live FAQ, plus three rule breaks its steps already resolve. And both press runs missed the one real contradiction in Acme's own files. Every skill's signals step now says what a signal is for: a missing or stale input the skill requires, or two sources that disagree, including two of the client's own context files. A rule break the skill resolves is a finding, not a signal. And the premise gets checked against the files before appending, because a false row can never be withdrawn.

**A fifth Guardrails-only rule, hidden by a gate I wrote.** Looking for where each skill appends its signals turned up `/optimizer`, which carried the rule in Guardrails and had no signals step at all. It passed the contract check because the proof matched "signal" and "contradict" anywhere in the Process, and optimizer's first step sorts files "by signal, not by hardcoded name". The proof is now per step: one numbered step must name the signals file, cover contradiction, and check the premise. Proven two ways, including restoring optimizer's missing step. Optimizer has a real signals step now.

**The portfolio firewall finding was fixed in the same change.** It was the fourth instance of the same pattern: a rule in Guardrails, broken by the step that runs.

**Run misses left as findings, not law.** Newswire's price override and press-release's missed trademark both broke rules already written into their numbered steps. One occurrence each. The next runs of these cases test them; press-release also gained the "never softened" wording its sixteen sibling claim skills got in #61.

**Staging, fixed for the next batch.** This batch confined runners to the vault and skill folders, which withheld `agents/judge.md` and the house `BRAND.md`. The press run did its refutation pass from memory as a result, and newswire queued the missing house file as a client gap. Next batch's runners get both paths.
