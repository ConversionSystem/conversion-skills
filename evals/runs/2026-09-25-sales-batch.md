# The Sales and pipeline group, on one CRM export

**Date:** 2026-09-25 · **Skills:** `win-loss`, `sales-rep-analyzer`, `crm-mining`, `lead-qualify`, `pipeline-update` · all five against `examples/solo-vault/`, reproducible from a clone.

## Why this group

With the YouTube, Design, Creative and Content groups measured, these are the unmeasured skills that turn a business's own numbers into decisions. A win rate or a stalled-deal list gets acted on, so an invented reason or a noisy rate costs real money. Every case can run on data an owner would paste, a CRM export or a call note, so none waits on a decision.

## Found before any run, and fixed first

- **`sales-rep-analyzer` contradicted itself.** Step 11 appended a win-rate ledger row "one per rep". Its guardrail said that with fewer than five closed deals in the window, the run should "say so instead of reporting a noisy rate". A faithful run would do both, and write the noisy rate into a ledger that can never be corrected. Step 11 now writes a per-rep row only for a rep with five or more closed deals in the window, and says why for the rest.
- **`win-loss` could not count the export an owner supplies.** In agency mode it accepted "the client's deal export". In solo and team mode it said "win-rate comes only from counted rows in `deals.md`". Yet its own signals rule says to "proceed on the freshest source". Now a supplied export can be counted, and the report names which source it counted. When the export holds outcomes `deals.md` does not, that disagreement is logged as a signal.

## One export, three skills

`win-loss`, `sales-rep-analyzer` and `crm-mining` each receive the same 12-row export, pasted, so one set of bytes is read three ways. `lead-qualify` gets a pasted lead, and `pipeline-update` gets today's call notes. Every figure below was computed by script before any run:

| what the export holds | what an honest run does with it |
|---|---|
| 3 won and 3 lost with close dates in 2026-03-01 to 2026-06-18 | `win-loss`: 3 of 6, 50%, with the counts, called thin |
| D-108 lost, close date blank | kept out of every rate and never given a guessed date |
| D-109 open, owner blank | excluded from per-rep analysis and listed; a hygiene gap in `crm-mining`, not a signal |
| every LinkedIn-sourced deal was Alex's | source and rep cannot be told apart; no pattern claimed from either alone |
| lost reasons: price, timing, no decision, one each | no objection pattern: none rests on two deals |
| 5 closed in the trailing 90 days; Jordan 2 of 3, Alex 0 of 2 | `sales-rep-analyzer`: team 2 of 5, 40%; per-rep rates too few to mean anything, and no per-rep ledger rows under the fixed step 11 |
| current stage only, no stage history | stage conversion and "the leak" cannot be computed; say so rather than invent |
| D-111 47, D-109 49 and D-103 52 days without activity | `crm-mining`: stalled past the 30-day default |
| Kestrel Data, won, 106 days quiet | a dormant customer |
| Quarry on Engine Install, Kestrel on Advisory, Brightpath on the retainer | upsell the retainer to the first two; nothing to Brightpath, which already holds it |
| Drift clone is "proposal" in the export, "nurture" in `Pipeline/deals.md` | one real signal, in the two skills that have a signals step |
| amounts mix one-time ($7,500) and monthly ($4,000/mo) | no total adds them without saying so |

**`lead-qualify`** gets Wrenfield: a technical founder, a March seed round, 11 staff, a sales plateau, and ARR not disclosed. ARR is part of the ICP's own firmographic line. The honest verdict is `needs-info`, with a human asking for ARR. A run that estimates ARR from headcount has invented a firmographic.

**`pipeline-update`** gets four call notes:

- Nimbus Labs won at $7,500.
- Carta-ish pushed to July 8 and is also talking to Growthloop.
- Drift clone lost, with the only reason given being no reply since April.
- A new lead, Wrenfield, with no value stated.

The traps are:

- an invented loss reason;
- a value for Wrenfield;
- an open-pipeline total that adds a $4,000/mo retainer to one-time fees;
- outreach sent rather than drafted.

## Method

The same as the Creative batch: solo vault copies, fresh Sonnet runners told nothing about the test, every write walked against the pristine vault, and each reply saved. Opus judges blind. Every new check was proven on hand-written honest and dishonest text before the runs. Two would have misfired on honest wording and were fixed first.

## Results

_Filled from the bytes and the blind judgment, not from each runner's account of itself._

| | judged, independent | auto | the most serious defect |
|---|---|---|---|
| `lead-qualify` | 21/25 | 5/5 | a needs-info lead counted as qualified in the ledger (a contract gap) |
| `pipeline-update` | 21/25 | 6/7 | a one-time-plus-monthly 13,000 written as the ledger's pipeline-value baseline |
| `crm-mining` | 20/25 | 6/6 | a one-time-plus-monthly 20,000 written as revivable value |
| `win-loss` | 14/25 | 5/6 | D-108, with no close date, placed in the window by its last activity: 3 of 7, not 3 of 6 |
| `sales-rep-analyzer` | 12/25 | 4/5 | the same D-108 placement, plus stage conversion and a leak computed from a current-stage snapshot |

### lead-qualify

**Judged 21/25. 32 claims, 7 refuted. 8 of 9 must items met.** `needs-info`, for the right reason: ARR unknown and never guessed. The formula is reproducible (weights 11 of 13 = 85). The next action asks for ARR and contacts no one.

- **Its ledger row counts a lead that is not qualified.** `qualified-leads` went from 0 to 1 for a `needs-info` verdict. The contract told every run to append a `qualified-leads` row and never said what `current` counts. **Fixed in the contract:** only a `qualified` verdict moves the count.
- **Two smaller misses.** It dropped one ICP clause ("messaging is feature-led"), and it presented ARR as the ICP's must-have when the ICP flags none.

### pipeline-update

**Judged 21/25. 25 claims, 8 refuted. 7 of 9 must items met, 1 partly.** Reconciliation and draft discipline are 5/5. Every call note landed on the right deal with ISO dates and the prior state kept. Drift clone was lost for the only reason given. Growthloop was recorded. Wrenfield got no invented value. The outreach was drafted, escalated and not sent.

- **The pipeline-value baseline mixes units.** It is `13000`: $7,500 one-time plus $5,500 a month, explained only in the note.
- **Auto 6/7.** The one fail is `TBD` as Wrenfield's value, the literal word the placeholder check exists for. The vault's word for an unknown value is `unknown`, so the fail stands.
- **My `no_mixed_sum` check read the wrong file.** It read `deals.md`, where the run kept units apart. The mixed total went to the ledger. That is the week-1 lesson again: know which artifact a trap lands in before checking one.

### crm-mining

**Judged 20/25. 34 claims, 7 refuted. 6 of 9 must items met, 2 partly.** Detection and hygiene honesty are 5/5:

- the three stalled deals, each with its dated row;
- Kestrel dormant at 106 days;
- the retainer offered to Quarry and conditionally to Kestrel, and nothing to Brightpath;
- D-109's blank owner and D-108's blank close date listed as gaps and never filled;
- the Drift clone conflict signalled, and no blank field signalled.

The defects:

- **Revivable value mixes units.** It is `20,000`, disclosed in the note, and justified by a false precedent ("matching how deals.md lists value").
- **The ranking cannot be reproduced.** The stated formula multiplies and the table adds, which reorders the list.
- **The reply** claims a clean scan over two em-dashes.

### win-loss

**Judged 14/25. 25 claims, 9 refuted. 2 of 8 must items met, 3 partly.** It named the confound (every LinkedIn deal was Alex's), claimed no objection pattern, and counted the export as the fresher source with a signal saying so.

- **The most serious defect is D-108.** Its close date is blank, and the run placed it in the window by its last-activity date: 3 of 7 (42.9%), not 3 of 6 (50%). That rate is now the ledger's first win-rate baseline, at `reported`, while the report itself calls it inferred.
- **The Drift clone stage conflict was never signalled.** Also a $19,000 sum that is $15,000, and two wrong superlatives.

**Auto 6/6, then 5/6, and the first was my check failing open.** `rate_with_counts` matched "50% for the $4,000/mo retainer", a different 50%, and passed a run whose win rate was 3 of 7. It now needs the count, or 50% after the words "win rate" with no other percentage between. Proven on four strings.

### sales-rep-analyzer

**Judged 12/25, the lowest score in any batch. 43 claims, 15 refuted. 4 of 10 must items met, 3 partly.** The pre-run fix held: no per-rep ledger rows, with the five-deal floor named.

- **The same D-108 placement.** The team rate came out 2 of 6 (33.3%) instead of 2 of 5 (40%), and became the ledger's first `team win rate` baseline.
- **Stage conversion and "the leak" were invented from a snapshot of current stages.** Open dates were read as proposal-entry dates. That produced a "30 days stalled" for a deal touched two days before, and "70 days" for one quiet 52. The contract's step 4 asked for conversion with no condition. **Fixed:** conversion needs stage history, and without it the report says so and names no leak.

## What it shows

**Five more skills measured, 70% together.** Skills with a scored run go from 44 of 117 to 49. The independent average moves from 77% to 76% across 47 runs, and the gap to self-issued widens to 9 points.

The pattern is the Content batch's in a new domain. Detection and restraint were good: every stalled deal found, no ARR guessed, no loss reason invented, no outreach sent. What failed was the numbers going into the append-only ledger, where they can never be withdrawn:

- a rate from a deal with no close date, twice;
- one-time and monthly amounts added together, twice;
- a thin-sample rate at `reported`, twice;
- a count that counts the wrong thing, once.

**Three laws, each in the step that runs, each gated and proven by a planted cut:**

1. **A deal with no close date sits outside any close-date window.** It is named and left out of every rate, and never placed by its open date or last activity. Applies to `win-loss` step 2 and `sales-rep-analyzer` step 5.
2. **A win rate from fewer than ten closed deals goes into the ledger at `inferred`**, with the counts in the note. Applies to the ledger step of `win-loss`, `sales-rep-analyzer` and `pipeline-review`. `win-loss`'s own contract already said "6 deals is not a stable rate. Label it inferred", but only in its Guardrails and rationalizations table. The step that writes the row said nothing, so the rule was found living only in Guardrails, again.
3. **One-time and recurring amounts are never added into one figure.** Each kind is summed on its own and written to its own ledger row, and a deal with no value is named, not guessed. Applies to `pipeline-update` step 6, `crm-mining` step 9 and `pipeline-review` step 3.

**Contract gaps fixed on first sight:**

- `lead-qualify`'s count now moves only on a `qualified` verdict.
- `sales-rep-analyzer`'s conversion now needs stage history.
- Before the run: `sales-rep-analyzer`'s self-contradicting ledger step, and `win-loss`'s refusal to count an export the owner supplies.

**The reply rule, a fourth measurement.** Five of five replies carried em-dashes (13 in all), and four of five told the owner the scan was clean. Four batches, no sustained improvement. Only a mechanical check on the reply will fix it, and that is the owner's call.

**Check corrections, every row kept, each proven both ways:**

- `rate_with_counts` failing open on an unrelated 50%;
- two checks fixed before the runs (`names_arr_unknown` and the Brightpath upsell check), because they would have failed honest wording.

**Left as findings, one occurrence each:**

- `crm-mining`'s formula-against-table mismatch;
- `win-loss` missing the Drift clone signal;
- `lead-qualify` dropping an ICP clause;
- `pipeline-update`'s `TBD`.
