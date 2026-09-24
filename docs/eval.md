# Eval method

Three layers check three different things, and it is worth being exact about which is which.

**The gates** (clean-room, budgets, secrets, firewall, brand, sections) prove a skill is well
formed. They assert on surface: banned terms, em-dashes, missing headers, a planted string. They
are formatting and safety, and nothing more.

**The contract check** (`scripts/check-contract.py`) compares two sections of a skill against each
other: every artifact named in `## Outputs` must be addressed by a step in `## Process`, one that
writes it or one that explicitly declines to on this run. This is not a semantic checker. It is a
cross-section consistency check, and it catches one specific failure the judges found repeatedly by
hand: a skill promising a ledger row that its own procedure never reaches, so no run ever appends
one. There is no per-skill exemption. A skill that should not write the artifact says so in a
Process step, where the model executing those steps will actually read it.

**The judge layer** is the only thing that reads. Four defect classes have been found in judged
runs and not one of them is mechanically checkable, because each requires comparing an output to
reality rather than a document to itself:

- false self-description, an output claiming its artifact contains what it does not
- attributing a claim to a file or page that does not contain it
- asserting a ranking over data that only holds values
- a three-month-old reading presented as current

No gate will ever catch these. A skill can pass every gate and the contract check and still drift:
shorter findings, fewer citations, vaguer fixes, a missing baseline. The eval harness exists to
catch that drift before a client sees it.

## Routing, measured

Choosing the right skill happens before any of the above. Every skill's description, about **8,000
tokens** in all and growing with each skill, is what a router reads to pick one, and until
2026-09-02 nothing measured whether the pick is possible. `scripts/check-routing-accuracy.py` does.

The corpus was not invented for the test: the skills declare quoted trigger phrases inside their own
descriptions, and those phrases are the cases. Each is retrieved against every description with
tf-idf; the owning skill should rank first. On 2026-09-24 that was **283 phrases from 64 skills, 95.8%
top-1**. The script prints the current figures on every run; this paragraph is a dated reading.

**Read the failures, not the score.** Every phrase is lifted from its owner's description, so the
owner has home-field advantage no real user query gives it, and the retriever is a bag of words
rather than Claude. The number is an upper bound on a proxy. A miss is strong evidence of a real
hazard; a hit proves very little. The floor is set at 90% as a regression floor, not a quality
target, and it is deliberately below the current score so the next drift trips it.

The test has already paid for itself twice. It found `social-post` and `linkedin-writer` both
advertising `"write a LinkedIn post"`, where a `NOT for` boundary line cannot help because the
router never reaches it, and that is now assertion 3 in `check-routing.py`. It also found a defect
in its own first version: scoring on set membership alone made `ads-google` and `ads-microsoft` tie
on `"google ads"`, and the tie fell to whichever slug sorted first, reported as a miss. That
artifact accounted for 17 of an apparent 32 failures. Term frequency fixed it, and genuine ties are
now reported as ties.

**12 misses remained on 2026-09-24 and are not hidden.** Some are real (`fact-checker` losing `"fact-check this"`
to `deep-research`); some are phrases too vague to own, like `daily` claiming `"wrap up"`. Run the
script to see the current list.

## How it works

Each skill under eval has a fixture in `evals/fixtures/<skill>.json`. A fixture holds one or more
cases. Each case has a fixed input, a plain-language `must` list, a set of deterministic
`auto_checks`, and a set of subjective `dimensions`. See `evals/README.md` for the schema.

There are two scoring layers.

1. Deterministic auto-checks. `scripts/eval.py score <skill> <output-file>` reads a recorded output
   and runs the case auto-checks against it: does it cite enough sources, does it have the required
   sections, is it long enough to be real work, is it free of em-dashes, banned words, and
   placeholder stubs. It prints a pass count and appends one row to `evals/baselines/scorecard.md`.
   This is fast, free, and repeatable, so it runs in CI through `scripts/eval.py validate` (which
   checks the corpus is well formed) and by hand on real outputs.

2. Judge dimensions. The subjective axes (specificity, prioritization, evidence, actionability,
   coverage, and the like) are scored 0 to 5 by a person or by the judge agent at
   `agents/judge.md`, under the four independence rules below. This is manual by default. Run it when you change a heavy skill or
   before a release, not on every commit.

## Running an eval

1. Pick a skill with a fixture, for example seo-audit.
2. Print the sheet: `scripts/eval.py checklist seo-audit`.
3. Run the skill on the case input and save its output to a file, for example `out.md`.
4. Auto-score it: `scripts/eval.py score seo-audit out.md`. Read the pass or fail per check.
5. Score the judge dimensions 0 to 5, by reading the output yourself or by handing the output and
   the dimension list to the judge agent.
6. Record the run. The auto-score row is appended for you. Note the dimension scores next to it so
   the next run has a baseline to beat.

## Independence, and why a score without it is worth less

A dimension score is only as good as the distance between the scorer and the author. On 2026-09-01 the same session wrote the fixtures, produced the outputs, wrote the judge prompts, and read the results. Re-judging three of those outputs independently moved them by roughly twenty points, so this is measured rather than theoretical:

| output | self-issued | independent | delta |
|---|---|---|---|
| churn-watch | 24/25 (96%) | 23/30 (77%) | -19 |
| pipeline-review | 22/25 (88%) | 20/30 (67%) | -21 |

A score is **independent** only when all four hold. Anything less is self-issued and must be recorded as such.

1. **A different model from the author.** Not a different session of the same model.
2. **No checklist from the author.** The judge derives what to test from the skill and the fixture. If the author writes "verify at least: A, B, C" then the author has chosen the findings, and anything outside A, B, C is invisible by construction.
3. **Blind to prior scores.** No number, no summary, no "last time this scored".
4. **Every dimension the fixture defines, counted from the fixture.** Never a fixed number.

Rule 4 exists because breaking it cost the most. Two fixtures define six dimensions; the author's prompts said "the five dimensions"; both times the dropped sixth scored 1/5 and held the worst defect in the output. `scripts/eval.py checklist <skill>` now prints the count and the maximum for this reason. Count them.

Rule 2 is the one that feels safe to break. It is not. The independent pass found a missing ledger append that the skill's Process step 11 requires, a required input silently skipped rather than declared absent, and a guardrail narrated instead of performed. None were in the author's checklist, so none were looked for.

**A judge that cannot reach the fixture cannot judge the run.** One independent pass could not find its fixture because the fixture was sitting on an unmerged branch while the run was presented as reproducible. Land the fixture before citing the run.

## Reading drift

The scorecard is append-only and oldest first. Compare a fresh run for a skill against its prior
rows. A drop in the auto-check pass rate, or a falling dimension score, is the signal: the skill
got worse even though the gates still pass. Investigate the skill prose, not the harness.

## Adding a skill

Write `evals/fixtures/<skill>.json` to the schema in `evals/README.md`, point it at a real skill,
give it at least one case with a fixed input, a `must` list, deterministic `auto_checks`, and judge
`dimensions`. Run `scripts/eval.py validate`. CI keeps the corpus honest from then on.

## What not to do

Do not chase a perfect auto-score by gaming the checks (stuffing links to clear `min_citations`).
The auto-checks are a floor, not the goal. The judge dimensions and the `must` list are what a real
output has to earn. Do not commit recorded outputs that contain client data, the scorecard records
the path and the score, not the body.
