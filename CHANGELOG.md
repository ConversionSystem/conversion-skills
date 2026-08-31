# Changelog

## 2026-08-31

Routing symmetry, one severity vocabulary, and the changelog caught up to the audit remediation.

- Boundary statements are now bidirectional. Of the six routing-collision pairs, five skills either named no sibling at all (`youtube-thumbnail-generate`, `youtube-outline`) or gestured at one without naming it (`email-personalize`, `email-sequence`, `seo-technical` said "the companion skill"). A boundary only helps when the skill the router actually loaded carries it, so all eleven skills in the six pairs now name their sibling by command. `generate-visual` and `youtube-brief` were one-directional too and now point back.
- `seo-technical` was the last skill on the retired `Critical/Warning/Info` severity scale that PR #8 unified everywhere else; it now records findings as critical/high/medium/low, the scale the orchestrators merge on.
- `check-routing.py` parses frontmatter with the YAML parser rather than a `^description:` regex. The regex looked equivalent and was not: a folded scalar (`description: >`) captured ">", the skill dropped out of collision detection, and the gate reported OK while protecting nothing. A gate that fails open is worse than no gate, so an unreadable description is now a hard error. Siblings are matched on a word boundary rather than by substring.
- The eval harness has its first recorded run. It shipped in June with a validating corpus and an empty scorecard, because no fixture input mapped to data that ships in the repo, so no case was reproducible. A new `business-review` case is bound to `examples/solo-vault/`, and the skill was run against it on the engine path and scored: 9/10, then 10/10 after a threshold fix. The failing row is kept. `min_citations` counts distinct link targets and the case asked for 4 from a vault holding exactly two citable files, so no correct output could have cleared it. The first real run found a miscalibrated check, which is what the harness is for. Judge dimensions scored 24/25 by hand, with the deduction recorded as a finding against `business-review` itself: the scorecard `direction` column collapses "behind target" and "behind pace" into one word.
- New `scripts/check-routing.py` (a verify step, not a seventh gate, so "6 gates" stays true) holds both: any two skills whose descriptions overlap past a threshold must disambiguate each other in both directions, and no skill may reintroduce the old severity scale. Both assertions were verified to fail on a planted regression before being wired into `verify.sh`.

## 2026-07-08 (audit remediation, PRs #4 to #17)

The full 112-skill audit under `audit/` closed out. Every finding class is fixed on main and held by CI.

- **brutalist-ui provenance** (#4): independent design tokens replace the copied upstream values; `NOTICE` asserts original expression.
- **Agency path canon** (#5): every `Clients/{slug}/` deliverable normalized under `work/`; `/client` now scaffolds `context/icp.md` and `context/offers.md`, unblocking the 28 consumer skills that read them. New `check-paths` verify step.
- **Routing integrity** (#6): phantom `/command` references resolved, `ads-google` triggers restored, new `check-refs` verify step.
- **Handshakes and safety** (#7): producer and consumer contracts aligned across the YouTube, operator, connect, setup, churn, and pipeline chains; `wp-refresh` gained an approval step.
- **Severity** (#8): one critical/high/medium/low scale across the orchestrators.
- **Orchestration** (#9): the `portfolio-client` agent contract matches what `portfolio-watch` actually passes it.
- **Bundled references** (#10): the 9 dangling `references/` files written; `check-refs` now fails if a cited bundle goes missing.
- **Gate hardening** (#11): stronger secret scan, budget gate, and clean-room scope; `eval.py` bugs fixed.
- **Ledger firewall** (#12): client KPI rows route to `Clients/{slug}/goals.md` across 20 skills instead of leaking into the house ledger.
- **Templates polish** (#13): team-vault routers, `exec-dashboard` tokens, ads agent tools.
- **Routing clarity** (#14, #17): run-on descriptions rewritten; boundary statements added to the collision pairs.
- **Firewall fixture** (#15): a reproducible self-test that plants a cross-client leak and asserts it is caught; example client `context/` seeded.
- **Descriptions** (#16): all 112 carry their `/command`.

Four verify steps were added across this run (`check-counts`, `check-paths`, `check-refs`, `test-firewall`), all wired into `scripts/verify.sh` and CI.

## 2026-07-08

Audit and P0 corrections. A full 112-skill audit landed under `audit/`; this pass fixes the ship-blocking findings.

- Honest counts everywhere: the manifests, docs, and site now state 112 skills and 6 gates. New `scripts/check-counts.sh` (run by `verify.sh`) fails CI if any total-skill or gate count drifts from reality again.
- The judge agent is now addressed at its real path `agents/judge.md` in the five skills, three docs, and `eval.py` that pointed at the nonexistent `_system/agents/judge.md`; `docs/portability.md` corrected to match.
- Dead `tree/v2` documentation links on the site repointed to `main`; the `site/README.md` deploy note fixed.
- CI now asserts the generated catalogs (`SKILLS.md`, `docs/commands.md`) match their committed copies, so catalog drift can no longer ship silently.
- `LICENSE` and `NOTICE` name the product Conversion Skills (were headlined "Conversion OS"); `NOTICE` reduced to provable claims pending the provenance reconciliation noted in `audit/FINDINGS.md`.

## 2026-06-18

Conversion Skills v2, built and branded.

- The vault engine: root and folder routers, the `_system/` config, the append-only KPI ledger, the agency firewall.
- 104 skills: 7 core modules, 9 operating routines, 88 delivery skills across ads, SEO, sales, content, YouTube, creative, design, and utilities. Indexed in `SKILLS.md`, documented in `docs/commands.md` (11 categories).
- 3 example vaults: solo, team, agency (two firewalled clients).
- 21 document templates, including the agency proposal and invoice.
- 6 gates, run on every push by CI: clean-room, budgets, secrets, firewall, brand, sections. Firewall test V4 caught a planted cross-client leak.
- Conversion System brand applied: `BRAND.md`, `assets/brand-tokens.css`, the `exec-dashboard` visual system, the voice across README and docs. 0 em-dashes on the shipped surface.
- Removed the upstream attribution. `NOTICE` is Conversion System only.
- User guides: getting-started, commands, daily-use, connectors. Plus LICENSE, CONTRIBUTING, GitHub templates, pricing, a sales-page spec, and a demo flow.
- Ported the business and growth skill surface to parity with the reference set, clean-room and brand-compliant. The Obsidian and Railway OS builders were replaced by this engine, not ported.
