# Roadmap

Where this product is going, and what it cannot yet prove. Updated 2026-09-02.

The posture is the same one the eval harness enforces: state what is measured, state what is not, and never let the second look like the first.

## Where it stands

117 skills, 23 of them carrying the discipline sections (Red flags, Verification, Rationalizations) that CI enforces. 9 agents, 23 templates, 3 example vaults. Six gates and a set of further verify steps run on every push. The gates check form: clean-room, budgets, secrets, the agency firewall with a planted-leak self-test, the brand and the claims it has retired, sections. The verify steps check the repo against itself: catalog no-drift, count consistency across every file the site publishes and the version against its tag, path canon, reference resolution, template coverage, routing symmetry and trigger exclusivity, the Outputs-to-Process contract, routing accuracy against the skills' own declared triggers, constraints-first ordering, the firewall self-test, agent validation, the calendar connector, the ledger engine, the bundled-engine smoke test, the scorecard summary, and the eval corpus. None of them reads an output for truth; that is the judge layer.

The output-quality harness has 21 judged runs across 14 skills as of 2026-09-02. Four of those runs are independent, meaning a different model, no author checklist, blind to prior scores, every dimension counted from the fixture; the other 17 were judged by the session that wrote the fixture and the output, and are recorded as self-issued upper bounds. Self-issued scores average 85%, independent scores average 74%, an 11-point gap. That gap is the most important number in the repo. The live figures are derived from the scorecard rows by `scripts/scorecard-summary.py` and printed at the top of `evals/baselines/scorecard.md`; this paragraph is a dated snapshot of them, and the derived block wins whenever the two disagree. Yesterday the gap was 19 points on 3 runs; one more honest run moved it, which is the point of deriving it. It is why the site no longer calls the evals receipts.

## What we have learned to do

Four skills have been hardened by a failure their own eval measured, rather than by foresight. The loop is: run the skill for real, have a judge test every claim against its cited evidence, then write the refuted failure into the skill as law and into the eval case as a bar the next judge tests by name.

- **deep-research** cited four numbers to pages that did not contain them, because it wrote from search summaries rather than fetched pages. It now carries `FETCHED OR IT IS NOT A SOURCE`, and a URL that will not fetch supports nothing.
- **business-review** reported three metrics as identically behind when one was ahead of pace, one on pace, and one behind. Position, pace, and freshness are now three separate answers, and the engine that computes them gained a clock and eleven test groups.
- **trend-scan** omitted a platform from its coverage disclosure twice, with a different platform each time. Its scope section must now enumerate every platform its process names.
- **check-routing**, a gate, was found failing open by the review that preceded its own merge: a folded YAML description made it report success while protecting nothing.

The pattern generalizes and is the plan: **coverage of the eval harness is the roadmap.**

## How you get it, and why that is a roadmap item

The toolkit is free and distributed by request rather than as a public download. You email steve@conversionsystem.com with your business, your site, your GitHub handle, and what you are trying to fix, and you get reader access, usually the same day. No card, no call, no trial clock. See `getting-started.md` for the install that follows and `pricing.md` for what the paid tiers add.

It belongs in a roadmap rather than only in the pricing page because the reason is a commitment about how this product is maintained, not a sales mechanic. These skills write to a business's real files and read its real numbers. When one of them changes in a way that alters what it writes, the people running it should hear that from us rather than discover it. Publishing a diff into a void does not discharge that obligation; knowing who is running what does.

That has a cost we accept: fewer installs than an anonymous download would produce, and a person in the loop granting access. It also has a consequence we intend, which is that every change to a skill's behaviour has an audience that can be told.

## Near term

- **Eval breadth, and independence before breadth.** The scorecard's derived summary says how many skills have judged runs and how many runs are independent; this line no longer restates it, because a restated count is the thing that drifts. More independent runs on the skills already covered matter more than new skills judged by their own author. The next increment targets the skills most often used client-facing, and prioritizes fixtures whose input data ships in the repo, because a case nobody can reproduce is not a case.
- **Fixtures that need real engagements.** `local-visibility` and `sms-campaign` ship deliberately without eval fixtures. Each would require inventing the exact evidence its gates exist to demand, a listing capture and a consent record, and fabricating either is the failure those skills prevent. They wait for sanitized artifacts from real use.
- **Release tags, kept up.** `v2.0.0-alpha.5` was the first tag, cut 2026-09-02 after 15 PRs had shipped at one version number; more have followed since. The current version is the one in `.claude-plugin/plugin.json` and in `site/facts.json`, never a number restated here. The next tag is due when the next judged round lands, not on a calendar.
- **Connector coverage** for the sources that public fetching cannot reach, gated as connectors always are: optional, never required, and the zero-infrastructure path always completes without them.

## Medium term

- **Discipline sections beyond the heavy set.** Most skills carry no Verification checklist; only the heavy set does. Extending that is content work, not a gate change, and it should follow eval evidence about which skills actually drift rather than alphabetical order.
- **Regulated-category depth.** The 28 skills that plan a channel or write a public claim read the constraints file in their first or second step, before anything is planned or drafted, and every advertising skill refuses a prohibited channel by name. The categories this serves, cannabis, firearms, alcohol, healthcare and finance, each have channel realities that differ, and the current implementation is one convention rather than per-category knowledge.
- **Portability.** The product runs on Claude Code, by a documented decision recorded in `portability.md`: every host added is a permanent surface to keep in sync. That decision has a cost, and the cost becomes visible the first time a buyer works somewhere else. It will be reopened on evidence, not on a single request.

## What this roadmap will not claim

No dates. No feature counts as a target. Nothing here is a commitment about a quarter, because the honest driver is what the next judged run refutes, and that is not schedulable.

By Angel Castro · AI & Automation Lead · linkedin.com/in/angelecastro
