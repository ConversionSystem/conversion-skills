---
name: business-review
description: Roll up a monthly or quarterly KPI scorecard with by-area movement, narrative, and next moves · run when someone says /business-review, business review, monthly review, quarterly review, KPI rollup, or how are we tracking against targets.
---

# Business Review

Turn the KPI ledger into a period scorecard that makes the compounding visible: every metric baseline to current to target, what moved and why, an honest narrative, and the highest-leverage moves to run next.

## When to use
- The end of a month or quarter, or any time someone asks "how are we tracking against targets" or wants a KPI rollup.
- Before a planning session, board update, or strategy refresh that needs a single honest read on progress.
- On a recurring cadence to keep `Memory/kpi-ledger.md` momentum traced and the next review's diff baseline fresh.

## Inputs
- Period to cover (month or quarter). If not supplied, confirm it before reading anything.
- `Memory/kpi-ledger.md` · the whole file, every row (append-only source of truth).
- `Company/strategy.md` · current priorities and targets to score against.
- Recent `Memory/decisions/` entries relevant to the period (what was decided and why).
- Deliverables' `data/baseline.json` snapshots under `Projects/{slug}/` and `Content/{slug}-{date}/` (what each piece of work actually moved).
- The previous review's snapshot, `Operations/reviews/{prev-date}-business-review/data/baseline.json`, if one exists (for the trend lead).

## Process

### Step 0 · GUARD (engine precondition and path)
0. Resolve the engine by its skill-relative path, `skills/business-review/scripts/rollup.py`, anchored to where this SKILL.md lives · never assume the current working directory. Prefer this skill-relative script over any prior cached or copied engine, so a stale copy never runs silently. Before running it, check the precondition: Python 3 is available and the script file exists at that anchored path. If both hold, run the engine path. If either is missing, do not fail or guess · fall back to the documented prose Process (Phase 1 onward) and build the same scorecard by hand, with the caveat under **Engine** about hand-computed ratios. Either way, state in the output which path was taken (engine or prose).

### Phase 1 · LOAD
1. Confirm the period with the user (e.g. `2026-05` for a month or `2026-Q2` for a quarter). Do not proceed until it is fixed; this date drives every output path.
2. Read the entire `Memory/kpi-ledger.md`. Note every metric, its latest `current`, `target`, `source`, and `confidence`. Never skim · the rollup must trace to real rows.
3. Read `Company/strategy.md` for the active priorities and targets each metric is judged against.
4. Read the relevant `Memory/decisions/` entries for the period · these explain why numbers moved.
5. Read each deliverable's `data/baseline.json` under `Projects/` and `Content/` to attribute movement to specific work.
6. If a prior review snapshot exists, load its `data/baseline.json` so the report can lead with the trend versus last time.

### Phase 2 · ROLL-UP
7. Build the **SCORECARD**: one table, every metric, columns `metric | baseline | current | target | delta | vs target | vs pace | source row`. Position, pace, and freshness are three different questions and get three different answers · one word for all three is how a review reports `behind` three times while one metric is ahead of pace, one on pace, and one behind it.
   - **vs target** · `hit` or `behind`. Position only, no time in it. Say how much of the baseline-to-target gap is closed alongside it (the engine returns `gap_closed`).
   - **vs pace** · `ahead`, `on-pace`, `behind`, or `n/a`. The share of the gap closed measured against the share of the goal window elapsed **at that metric's own latest row**, not at today. A metric measured three weeks ago must not be charged for the weeks nobody measured it; that is the freshness column's job, not this one. `n/a` when `Company/strategy.md` names no dated goal, because pace without a deadline is a guess, not a fact.
   - **freshness** · a metric with no row inside the staleness window is marked `stale` in its source cell and called out. Stale is not the same as behind. Never fill a stale metric's current value from the target, the trend, or memory.
   - **regressed** · a metric whose gap to target has widened since baseline. Flag it in the row and lead the NARRATIVE with it.
   Every value traces to a real ledger row · never invent a number.
8. Write **BY-AREA** across acquisition, conversion, retention, content, and pipeline: for each area, what moved and why, citing the specific deliverable(s) (path-referenced) that drove it.
9. Write the **NARRATIVE**: exactly three evidence-linked wins (each tied to a metric and a deliverable), what stalled, and an honest read · lead with what is behind, not what looks good.
10. Write **DO-NEXT**: exactly three highest-leverage moves. Each names a measurable goal (a specific metric and target) and a concrete Conversion Skills skill to run to get there.
11. If a prior snapshot exists, open the report with the trend versus last review (which metrics improved, held, or regressed since the last snapshot) before the scorecard.
12. Write the report to `Operations/reviews/{date}-business-review/{date}-business-review.md` with `generated: true` in frontmatter. Write the snapshot `data/baseline.json` beside it as the artifact the next review diffs against.
13. Append a one-line entry to today's `Daily/YYYY-MM-DD.md` noting the review was generated and the headline read.
14. Close the signals loop before you hand anything back. If a required input was missing or stale, or two sources contradicted each other, append one row to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) naming the input, what was wrong with it, and the source you proceeded on. Then say so in the output. Narrating the gap without appending the row is the failure this step exists to prevent: append first, then describe. If every input was present and fresh, append no row and say that instead. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
15. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Operations/reviews/{date}-business-review/{date}-business-review.md` · the generated review (`generated: true`); sections in order: TREND (re-run only), SCORECARD, BY-AREA, NARRATIVE, DO-NEXT.
- `Operations/reviews/{date}-business-review/data/baseline.json` · the period snapshot the next review diffs against.
- One appended line in `Daily/YYYY-MM-DD.md` · Daily Activity entry: review generated + headline.
- No rows added to `Memory/kpi-ledger.md` · the ledger is read here, never written.

## Engine
This skill ships an optional deterministic engine. When Python 3 is available, run it to compute the scorecard from the ledger instead of by hand:

`python3 <plugin>/skills/business-review/scripts/rollup.py <path-to/Memory/kpi-ledger.md> [baseline.json]`

Pass the dated goal window from `Company/strategy.md` so the engine can judge pace:

`python3 <plugin>/skills/business-review/scripts/rollup.py <ledger> [baseline.json] --window 2026-05-01:2026-09-30`

It reads the ledger (latest row per metric), takes the baseline from `baseline.json` or the first ledger row per metric, and prints a JSON scorecard per metric: `delta`, `movement` (up/down/flat), `gap_closed`, `vs_target` (hit/behind), `regressed`, `vs_pace` (ahead/on-pace/behind, null without `--window`), `elapsed`, `stale`, and `days_since`. `--as-of` defaults to the latest date in the ledger rather than today, so the same ledger always produces the same scorecard. Reads only, writes nothing, no credentials. Shared parsing lives in `skills/_lib/ledger.py`, covered by `scripts/test-ledger.py`.

If Python is not available or the script is missing, follow the Process by hand. The columns and the vocabulary are the same by hand, and so is every number that comes straight off a ledger row. What the prose path cannot match is arithmetic reproducibility: `gap_closed`, `elapsed`, and the pace verdict are ratios, and a hand-computed ratio is an estimate. Say which path produced the scorecard, and treat a hand-run pace verdict as the judgement call it is.
- A row appended to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) for each missing, stale, or contradictory input, or an explicit statement that every input was present and fresh.

## Guardrails
- Reads only, with three exceptions: its own report file, its own `data/baseline.json`, and the one-line Daily Activity entry. Touch nothing else.
- Never edit, reorder, or append to `Memory/kpi-ledger.md`. Never hand-edit any `generated: true` rollup.
- Every scorecard number must trace to a real ledger row. If it cannot be traced, mark it `stale` and surface the gap · never invent or estimate a figure.
- Lead with what is behind. The honest read is the point; do not bury regressions under wins.
- Respect the Agency firewall · read only the active vault context; never read sibling `Clients/{slug}/` data into a shared review.
- Frontmatter on the report carries the universal keys with `generated: true`; the report is regenerated on re-run, never patched by hand.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output. Never silently work around bad context.

## Red flags
- Writing a scorecard number that no `Memory/kpi-ledger.md` row supports, instead of marking the metric `stale`.
- Leading the NARRATIVE with wins while a regressed metric sits lower in the report, or quietly omitted.
- Reporting one word where the row needs two: calling a metric `behind` when it is behind target but ahead of pace, or the reverse. If every row in the SCORECARD carries the same verdict, check whether the column is doing any work.
- Marking a metric `behind` on pace when the real problem is that nobody has measured it since the window opened. That is `stale`, and the fix is a measurement, not a growth push.
- Asserting a pace verdict when `Company/strategy.md` names no dated goal. Without a deadline the answer is `n/a`.
- Attributing BY-AREA movement to a deliverable without a path-referenced `data/baseline.json` to cite.
- Producing more or fewer than three NARRATIVE wins, three DO-NEXT moves, or skipping a metric in the SCORECARD.
- A DO-NEXT move with no measurable goal (named metric + target) or no concrete Conversion Skills skill to run.
- Editing, reordering, or appending to `Memory/kpi-ledger.md`, or hand-patching a `generated: true` report on re-run.

## Verification
- [ ] Every SCORECARD row has a `source row` pointing at a real `Memory/kpi-ledger.md` entry; untraceable metrics are marked `stale`, not estimated.
- [ ] `vs target` and `vs pace` are answered separately per metric, and any metric behind target but ahead of pace (or the reverse) reads that way in the table, not just in the prose.
- [ ] Every `vs pace` verdict is measured against the window elapsed at that metric's own latest row, and is `n/a` when no dated goal exists.
- [ ] Stale metrics are marked stale rather than reported as behind, and no stale metric's current value was filled in from the target or the trend.
- [ ] Each BY-AREA claim cites the specific deliverable path (`Projects/{slug}/...` or `Content/{slug}-{date}/...`) that drove the movement.
- [ ] NARRATIVE has exactly three evidence-linked wins, names what stalled, and leads with what is behind.
- [ ] DO-NEXT has exactly three moves, each with a named metric, a target, and a concrete skill to run.
- [ ] `Memory/kpi-ledger.md` is byte-for-byte unchanged; the only writes are the report, its `data/baseline.json`, and one Daily Activity line.
- [ ] If a prior snapshot exists, the report opens with the TREND versus last review before the SCORECARD.
- [ ] Report frontmatter carries `generated: true`; nothing was published or sent, the output is a draft review file.
- [ ] Agency firewall held: no sibling `Clients/{slug}/` data was read into a shared review.

## Rationalizations
| Rationalization | Reality |
|---|---|
| "All three are under target, so all three are behind." | Under target is position. Behind is pace. A metric that closed 47% of its gap in 32% of the window is ahead and needs no intervention; saying `behind` sends someone to fix the one thing that is working. |
| "It has not moved in a month, so it is behind." | It is stale. You do not know where it is. Behind is a claim about a number you have; stale is the admission that you do not. Go measure it. |
| "The ledger row is missing but I know the number is roughly right." | Mark it `stale`. A guessed figure in a board read is a number someone will plan against and miss. |
| "Last month was rough, lead with the wins so it reads well." | Lead with what is behind. Burying the regression is how it compounds another period unnoticed. |
| "I'll just nudge this stale ledger row so the scorecard is clean." | Reads only. Touch the ledger and the next review's diff baseline is corrupted; the firewall is the whole point. |
| "Movement is obviously from that campaign, no need to cite the baseline." | Cite the `baseline.json` path. Uncited attribution is a story, and stories do not survive the next planning session. |
| "Four wins is better than three, more good news." | Exactly three. The fixed count forces a ranked, honest read instead of a padded highlight reel. |

## Orchestration
Run `agents/judge` on the scorecard claims before the review is shared; cut what it refutes. See `docs/orchestration.md`.

## References
- `Memory/kpi-ledger.md` (append-only KPI source, confidence in confirmed/reported/inferred/stale)
- `Company/strategy.md` (priorities and targets)
- `Memory/decisions/` (period rationale)
- `Projects/{slug}/data/baseline.json`, `Content/{slug}-{date}/data/baseline.json` (deliverable movement)
