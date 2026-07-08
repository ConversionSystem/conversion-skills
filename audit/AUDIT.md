# Full Audit — ConversionSystem/conversion-skills

**Repo:** `ConversionSystem/conversion-skills` @ `bbff6df` (local worktree byte-identical to `origin/main`) · **Audited:** 2026-07-08
**Coverage:** all 112 `skills/*/SKILL.md` read in full (zero sampling) · all 9 `agents/*.md` · all 15 `docs/*` · both `.claude-plugin/` manifests · all 10 `scripts/*` + `skills/_lib/ledger.py` + `business-review/scripts/rollup.py` + CI workflow · all 21+2 templates · every file in the 3 example vaults · `site/index.html` · README/CHANGELOG/CONTRIBUTING/BRAND/GLOSSARY/LICENSE/NOTICE · plus a side-by-side comparison against the installed third-party packs the skill names collide with.
**Companion files:** [FINDINGS.md](FINDINGS.md) (full register: 346 findings — 21 Critical, 83 High, 143 Medium, 55 Low, 41 Strengths) · [SKILL-SCORECARDS.md](SKILL-SCORECARDS.md) (all 112 skills scored) · [PLAYBOOK.md](PLAYBOOK.md) (the process to author, test, and improve skills so this class of defect stops shipping).

---

## The one-sentence brutal take

You built a product whose entire pitch is *discipline, receipts, and gates* — and the discipline is real everywhere a script enforces it and broken almost everywhere it doesn't, which a buyer discovers in minute three when the plugin manifest says 99 skills, the landing page says 104 five times under a band titled "Numbers we prove in the repo," the pricing page sells 44, and the repo contains 112.

## Verdict

The core engineering is genuinely above market: the vault architecture, the append-only ledger discipline, the firewall design, the Guardrails/Red-flags/Verification/Rationalizations pattern, six real CI gates, and a handful of skills (`optimizer`, `business-review`, `hiring-signals`, `case-study`, `youtube-brief`) that encode real practitioner method a two-line prompt does not reproduce. That is the good news, and it is not faint praise — the median skill here is better than the median skill in the public packs it competes with.

The bad news splits into three failure classes, all fixable, all currently shipping:

1. **The wiring between skills is broken.** Skills read files no skill writes, write files no skill reads, and address shared resources at paths that don't exist. Agency mode — the paid profile — is systemically unwired.
2. **The storefront refutes itself.** Four different skill counts coexist on buyer-facing surfaces, the docs CTAs 404, there is no way to pay, and the receipts band fails its own three-part receipt rule.
3. **The provenance story is false in one place and fragile everywhere.** NOTICE claims "authored from scratch"; one skill demonstrably carries another author's design tokens and invented example strings verbatim, and the clean-room script bans that author's *name*.

## Grades

| Category | Grade | One-line justification |
|---|---|---|
| Per-skill quality | **B** | 44 A / 55 B / 13 C, no D/F; house style is real; the C tail shares one root cause (agency-mode conventions) |
| Cross-skill consistency | **D** | 4 client-folder shapes, 3 reviews spellings, 5+ severity vocabularies, 6 trigger grammars, 2 judge paths |
| Docs & claims truthfulness | **F** | Four coexisting skill counts, wrong gate count, unverifiable "test V4" receipt, dead links — on the sales path |
| Engineering / CI / eval rigor | **C** | Real gates that run and mostly work; but CI can't catch catalog drift, the secrets gate misses modern key formats, and the eval harness has never scored a single run |
| Security posture | **B** | No secrets in repo; uniform prompt-injection defenses in all 9 agents; weakest link is `wp-refresh`'s ungated live-CMS write and the thin secret scanner |
| Product & positioning | **D** | A-grade positioning copy and offer design wrapped around self-refuting numbers, dead CTAs, no purchase mechanism, and tiers the free install makes contentless |
| Licensing hygiene | **F** | Text-level copying from an unlicensed upstream + an affirmative "authored from scratch" NOTICE + a script that scrubs the upstream author's name |

## Methodology (why you can trust the brutality)

Fifteen specialist auditors ran in parallel: nine batch reviewers scoring every one of the 112 skills on a 10-dimension rubric (each also extracting every vault path, trigger phrase, ledger target, and cross-reference into structured data), plus six cross-cutting auditors (docs claims, orchestration contracts, scripts/CI/security, templates/vaults, product positioning, licensing). A synthesis pass cross-joined the extractions. **Every Critical and High finding class was then re-derived independently of the reporting agent** — by command (the missing-reference census, the count greps, the judge-path split, the folder-variant counts, the CI diff-hole, an empirical reproduction of the `ledger.py` row-drop bug) or by two independent auditors quoting both sides of a contract verbatim (portfolio-watch/portfolio-client, churn-watch/portfolio-watch, the severity scales). The brutalist-ui comparison was verified by reading both files side by side. Three seeded suspicions were **refuted** and are recorded as such in the register (landing-page vs ads-landing "bare phrase" collision; linkedin-post-engagers trigger collision; `_system/rules` being one skill's typo — it's actually an 8-vs-14 split plus one skill treating it as a directory). Verification commands are reproduced in [FINDINGS.md → Verification protocol](FINDINGS.md).

---

## The ten most damaging findings

1. **Four skill counts coexist on buyer surfaces** — repo has 112 (`SKILLS.md`, README); the live landing page says **104 five times** (site/index.html:7,112,122,158,168) including under "Numbers we prove in the repo"; the install manifests say **99** (plugin.json:4, marketplace.json:8,15, getting-started.md:3, sales-page.md:10, BRAND.md:83); the money page sells **44** (pricing.md:7, sales-page.md:16,30). The site also claims **5 gates**; there are 6. [X1-001..006, X5-001..004]
2. **brutalist-ui is text-copied from an unlicensed upstream while NOTICE denies it.** The skill carries the upstream's exact hex palette with the same semantic labels (`#F4F4F0` matte paper, `#E61919` only-accent, `#0A0A0A` avoid-pure-black, `#EAEAEA` phosphor), the same font pairs, near-identical `clamp()` values, the same *invented example strings* (`REV 2.6`, `UNIT D-01` — a classic derivation fingerprint), and the same `display:grid;gap:1px` razor-line technique clause. NOTICE:4 claims "authored from scratch… no third-party attribution is owed"; CHANGELOG:13 records "Removed the upstream attribution"; git records "Port the Ben skill surface to v2: 44 to 99 skills"; and `lint-cleanroom.sh` bans the upstream author's name. The installed upstream pack carries no license file, while the project's own build records describe the source as MIT-licensed `benai-skills` — and either reading fails: MIT permits copying only if the copyright/license notice is preserved (the CHANGELOG records removing exactly that), and an unlicensed source grants no permission at all. The cure is one of: restore the MIT attribution (if operative), rewrite the copied tokens, or obtain permission — the one combination that doesn't work is the current one (copied expression + removed attribution + a NOTICE denying provenance). [X6-001/002/003, X1-015, X5-014]
3. **Agency mode is systemically unwired.** 17 skills read `Clients/{slug}/context/icp.md` and 11 read `context/offers.md`; `/client` scaffolds only `context/{brand,stack,people}.md`, no router maps the paths, and no example vault contains a `context/` dir at all — the client interview *collects* the ICP and then discards it. Client deliverables scatter across four folder shapes (`work/` 22 skills, `Projects/` 13, `final/` 6, `Content/` 3); the reviews folder is spelled three ways; ≥8 ads skills plus meeting-capture, sales-rep-analyzer and trend-scan append client KPIs to the shared house ledger instead of the client's `goals.md`. The agency example vault is missing `Operations/`, `Pipeline/`, `Content/`, and `Projects/` entirely. [X4-001/002, B1-005/006, B6-001/003/005, B7-005/006]
4. **The References mechanism is mostly fiction: 9 dangling bundled files across 7 skills.** Census result: only 4 bundled files exist in the whole plugin; `ads-landing`, `landing-page`, `newsletter`, `seo-images`, `wp-publish`, `operator` (its *required input*), and `team` (its entire References section, ×4) all instruct reading files that do not ship at either path resolution. [B1-001/002, B4-001, B2-001, B3-001, B9-001, B7-001]
5. **The judge schism.** 5 skills (a11y-audit, copy-optimize, doubt-check, hiring-signals, monitor — for two of them it's a *mandatory* process step), 3 docs, and `eval.py`'s docstring invoke the judge at `_system/agents/judge.md`; nothing ever creates that path — `setup`'s `_system/` scaffold has no `agents/`, no example vault has one, and the agent ships at `agents/judge.md`, the form 6 other skills correctly use. `docs/portability.md:23` *canonizes the dead path*, guaranteeing recurrence. [X2-003/004]
6. **The portfolio-watch fan-out cannot run as written.** Its agent's only input is a per-client `data/` folder (engagement log, pipeline rows, billing) that the skill never gathers, is guardrail-forbidden from writing ("Touch nothing under any `Clients/{slug}/`"), and that nothing in the product ever creates; the agent returns `{churn_risk, dormant_pipeline_value, renewal_in_90d, margin}`, fields that appear nowhere in the skill's board schema; the agent emits a 4-level scale the 3-level board can't hold. Two auditors independently confirmed both sides. [X2-001/002/008, B7-004]
7. **The advertised 10-minute first run hits four potholes.** `setup` never seeds `Library/styles/brand-voice.md` — which **79 of 112 skills** load first (the template exists; all three example vaults have the file; only the installer skips it). `setup`'s own "exact columns" ledger header contains a double space that `memory`'s exact-header check rejects. `operator` pulls connectors "marked enabled" while `connect` — the schema owner — defines `{active, paused, draft, unavailable, revoked}` and the seeded example row says `disabled`. And `operator`'s only bundled reference is missing (item 4). [B9-001/003/004/006]
8. **The landing page can't sell.** Both docs CTAs point at the deleted `v2` branch (404 on "Read the docs"); there is no checkout, booking, or contact anywhere; and `getting-started.md` hands everyone the full ungated install — so the $497 tier and $1,000/mo Agency tier deliver nothing the free path lacks, and `pricing.md:3` still contains the internal note "Numbers are a starting point, set the final ones before launch." [X5-005/006/007/010]
9. **CI theater at the edges.** `verify.sh` *regenerates* `SKILLS.md`/`docs/commands.md` instead of asserting the committed copies match (no `git diff --exit-code` anywhere), so catalog drift ships silently; `scan-secrets.sh` misses `UPPERCASE=` .env style, quoted values, `sk-proj-`/`sk_live_`/`github_pat_`/JWTs; `check-budgets.sh`'s context-doc budget is warn-only; the eval harness (`evals/`) has **zero recorded runs**; and `ledger.py` silently drops any row missing one cell — empirically reproduced: a 7-cell row with the newest MRR vanished and the rollup reported the stale value, in an append-only ledger where prior rows can never be corrected. [X3-001/003/009 + reproduction]
10. **Router chaos.** ~15 verified trigger collisions with no boundary statement on either side — "write a LinkedIn post" appears verbatim in two skills, "analyze the pipeline" in two, "technical SEO" in two, "plan our content" in two, "rank … for {keyword}" in three — plus phantom references: `decision-toolkit` advertises `/decision` (doesn't exist), two SEO skills hand off to `/seo-page` (doesn't exist), and `taste` depends on "the browse skill" (ships in the *author's* environment, not in this plugin — a leaked dev-machine dependency). [B4-002, B6-004, B2-006/008, B9-009, B2-002/003, B8-001]

---

## What is genuinely good (same evidence bar)

- **`optimizer` is the best skill in the repo** and would be the best skill in most repos: nine named audit frameworks, "no path, no finding," grep-before-delete, never-auto-edit-CLAUDE.md, blast-radius-ordered fixes. `grill`, `business-review` (its bundled `rollup.py` runs clean on the example ledger), `hiring-signals` (source tiering, baseline-relative signals, SIGNAL/READ wall), `case-study` (no ledger row → STOP; judge pass on every number), `lead-enrich` (the model sibling-boundary statement), `youtube-brief`/`youtube-ideation` (20/20, fully canonical), `monitor` ("silence is valid," snapshot-chain protection), and `web-vitals` (evidence-graded confidence) are the reference implementations the rest should be normalized to.
- **All nine agents share a uniform guardrail block** — draft-only, cite-or-it-doesn't-exist, agency firewall hard-stop, and fetched-text-is-data prompt-injection defense. The security layer of the orchestration is consistent even where the data contracts aren't. [X2-019]
- **The em-dash receipt is true and machine-enforced** across the entire shipped surface — proof the team knows exactly how to make a claim honest: point a gate at it. [X5-023]
- **The generated surfaces have zero drift**: `SKILLS.md` and `docs/commands.md` match the 112 skills exactly, descriptions byte-identical. Every hand-written count is wrong; every generated one is right. That asymmetry *is* the roadmap.
- **Shell quality:** every script survives this spaces-in-path checkout; `sync-skills.sh`'s frontmatter validation (single-line, colon-free descriptions) holds 112/112. [X3]
- **The offer design** (fixed price, named tiers, 14-day deliverable-conditioned refund, keep-your-files) and the positioning line ("Your tools forget. Conversion Skills don't.") are genuinely strong sales assets. [X5-024/025]
- **Templates' ledger contract is exact** (header matches, all 13 seeded rows valid), and there are zero broken wikilinks and zero em-dashes in the seeded vaults. [X4-022]

---

## Critical findings, by class

### C1 · False numbers on every hand-written sales surface
`plugin.json`/`marketplace.json` "99 Claude skills" · `docs/getting-started.md:3` "99" · `docs/sales-page.md:10` "99" and :16/:30 "44" · `docs/pricing.md:7` "44 skills" for $497 · `site/index.html` "104" ×5 and "5 gates" · `BRAND.md:83` "99-skill toolkit" · `CHANGELOG.md` stops at 104 with a misdated entry · README:12 "The 8 modules" vs :44 "7 modules" · README "9 workflows, 96 delivery" vs the actual 10/95 category split. Actual: **112 skills, 6 gates**. On a product whose brand rule is "Receipts over promises. Every claim has a name, a number, a date range" (BRAND.md:49), each of these is a self-refutation, not a typo. The "0 cross-client leaks… test V4" receipt traces to nothing but its own commit message — no fixture, no artifact. [X1, X5]

### C2 · Nine dangling bundled references across seven skills
Machine census (both path resolutions tested): missing — `ads-landing/references/match-checklist.md`, `landing-page/references/structure.md`, `newsletter/references/structure.md`, `operator/references/connectors.md` (a **required input**, cited twice; `docs/connectors.md` is clearly the intended content), `seo-images/references/image-targets.md` (process step 6 says "Per `references/image-targets.md`"), `team/references/{sync-options,seats,checklists,confidentiality}.md` (the skill's entire References section), `wp-publish/references/wp-mapping.md`. Existing bundled files in the whole plugin: **4** (`a11y-audit`'s WCAG checklist — excellent; `output-enforcement`'s definition-of-done — never actually loaded by any process step; `business-review/scripts/rollup.py`; `_lib/ledger.py`). The differentiating assets buyers were told ship with the product are, in 9 of 13 cases, vapor; Claude silently improvises where the method was supposed to be.

### C3 · The judge schism (5 skills + 3 docs + eval.py on a dead path)
Detailed above (finding 5). The special damage: `copy-optimize` step 5 ("No unproven number ships") and `doubt-check` step 4 — the two skills whose *differentiator is the refutation pass* — gate their happy path on a file that exists in no vault and no checkout, while `docs/portability.md` instructs future authors to keep doing it.

### C4 · portfolio-watch ↔ portfolio-client: an impossible contract
Detailed above (finding 6). This is the flagship agency roll-up. As shipped, every spawned agent returns four "missing" axes, and even a repaired data flow has no schema mapping into the skill's board. Adjacent: `churn-watch` writes `Operations/reviews/{date}-churn-watch.md` with no agency path while `portfolio-watch` reads `Clients/{slug}/Operations/reviews/…` — a folder no skill writes and no vault contains. [B7-003]

### C5 · Agency mode: the paid profile is the broken profile
Detailed above (finding 3). Root-cause pattern, verified across batches: **Solo/Team conventions are near-perfect; every High-severity path defect traces to Agency mode.** The product's most expensive tier ($1,000/mo) exercises exactly the code paths that were never integration-tested — because nothing in the product (or its example vaults) ever runs them end-to-end.

### C6 · Provenance: one proven copy + a false NOTICE + a scrubbing script
Detailed above (finding 2). Pair-comparison verdicts across the 10 highest-risk name collisions: 1 TEXT-COPIED (brutalist-ui), 2 STRUCTURE-COPIED (decision-toolkit, process-interviewer — gray zone: ideas aren't copyrightable, expression is), 5 CONCEPT-ONLY, 2 INDEPENDENT (taste, stitch — same names, different jobs, which is its own routing/reputation problem). The NOTICE's blanket claim is falsified by the first pair and unevidenced for the rest (no clean-room process doc exists). Separately, LICENSE still headlines and licenses "**Conversion OS**" — per BRAND.md:82-83 a *different product* — and its "not licensed for redistribution" prose sits awkwardly under a public GitHub marketplace install that copies the source to every machine. [X6, X1-013/014]

### C7 · The first-run experience contradicts the 10-minute pitch
Detailed above (finding 7). Compounding it: `setup`'s "Always create" list, read literally, scaffolds junk `{slug}` placeholder directories its own guardrail forbids; names a "content brief" template that doesn't exist; and the three example vaults contradict the scaffold (team-vault ships all nine folder routers with corrupted `---#` glued frontmatter delimiters; agency-vault lacks four top-level dirs; 100% of templates and seeded files violate the 9-key universal-frontmatter contract the skills enforce on users). [B9-007/008/020, X4-003/004]

---

## Systemic patterns (the matrices)

**The synthesis rollup** (cross-joining all nine reviewers' structured extractions — full tables in [FINDINGS.md → Section SYNTH](FINDINGS.md)): of the 80 client-capable skills, **39 write agency deliverables into folders that exist in no shipped vault or are left undefined** — `work/` is the only client folder any example vault actually contains. 47 skills route ledger rows to the house ledger only (9 of them explicit firewall leaks), 42 correctly split house/client. Roughly 30 distinct severity vocabularies exist across the suite; 44 skills define none. The cross-batch pass also surfaced **11 new trigger collisions** no single reviewer could see (sharpest: `deep-research`'s bare "research this" swallows `lead-research`'s "research this lead"; `setup`/`client`/`customer-onboarding` all claim "onboard me"; `daily`'s "log this" swallows `pipeline-update` and `memory`), one new writer→reader break (`client` scaffolds a `decisions.md` *file*; `decision-toolkit` writes a `decisions/` *directory*), and one save (`n8n-prd-generator` genuinely consumes `process-interviewer`'s output — the handshake exists, just not with the consumer the skill names). Mean skill score: 16.8/20. The bimodal conclusion: trigger routing and ledger discipline are near-canon; **the agency layer is fictional end-to-end — the flagship firewall has never had a surface to run on.** Because the same defect repeats with different spellings, a canon table + one path linter fixes ~40 skills at once (see [PLAYBOOK.md](PLAYBOOK.md) §1.4 and §2.3).

**Client-folder shapes** (writes under `Clients/{slug}/`): `work/` 22 skills (canonical — matches `/client` scaffold and the example vault) · `Projects/` 13 · `final/` 6 · `Content/` 3 · plus five skills using the ambiguous double-token `Clients/{slug}/Projects/{slug}/` and three with an undefined/ellipsis agency path. Reviews home: `Operations/reviews/` vs `operations/reviews/` vs bare `reviews/` vs the scaffold's actual `reports/`. Sales pipeline home: `prospects/` vs `pipeline/prospects/` vs `Pipeline/` vs `pipeline/` — four spellings in one batch, none scaffolded.

**Ledger routing:** 49 skills correctly split house-vs-client (`Memory/kpi-ledger.md` vs `Clients/{slug}/goals.md`); ~12 append client metrics to the house ledger unconditionally; outliers invent phantom targets (`Clients/{slug}/Memory/kpi-ledger.md` — youtube-packaging; a 4-field dash-row `goals.md` format — seo-images). Three skills write confidence values outside the `{confirmed, reported, inferred, stale}` enum (website-launch-kit "medium", taste "{high or medium}", mcp-builder "high", n8n "low").

**Severity vocabularies:** high/medium/low (ads-audit) · P0–P3 (ads-audit-google) · critical/high/medium/low (7 agents + seo-technical skill) · Critical/Warning/Info (seo-audit) · pass/watch/fail, pass/gap/unknown, Fix-now/Fix-this-week/Watch (platform skills) — with **no mapping rule anywhere**, and site-audit's GO/NO-GO keyed to a capitalized "Critical" its specialists never emit.

**Description grammar:** six trigger-phrasing styles across 112 skills; only ~24 descriptions include their `/command`; two descriptions are unpunctuated run-ons (optimizer — the best skill wearing the worst description — and pipeline-update); one advertises a command that doesn't exist.

**The `_system/rules` split:** 14 skills say `_system/rules.md`, 8 say bare `_system/rules`, one (file-organizer — the skill that *teaches canonical paths*) treats it as a directory.

**Writer→reader breaks:** youtube-outline writes `final/outline.md`, youtube-scripting reads `data/outline.md` · churn-watch/portfolio-watch (above) · weekly-review claims to feed business-review, which never reads it · win-loss and sales-rep-analyzer require deal fields (competitor, segment, open/close dates) that pipeline-update — the only skill that writes deals — never captures · process-interviewer hands off to sop-create at a path sop-create never mentions · stitch inputs `Projects/{slug}/data/sections/` which nothing produces.

---

## Product & positioning (the buyer's 30 minutes)

Minute 0–3: strong hero, clean brand; click "Read the docs" → **404** (dead `v2` branch). Minute 3–8: README 112, site 104 ×5, manifest 99, pricing 44. Minute 8–15: run the install from getting-started — everything works, free, ungated; there is nothing left for $497 to buy and no way to pay it. Minute 15–25: run `/setup` — *this is where the product redeems itself*; the vault, routers, ledger, report card and gates are real and better than most paid packs. Minute 25–30: check the receipts — "5 gates" false, "test V4" unverifiable, zero named clients against a brand file that says "Names or it did not happen," NOTICE vs CHANGELOG provenance contradiction. **Verdict: keeps the free install, steals the vault architecture, does not pay, does not resell.**

The moat copy also argues against itself: "Cancelling loses the record. That is the point" (README:23) two paragraphs after "No platform. No lock-in" — and the honest retention story (the skills keep writing rows worth keeping; the ledger compounds *because you stay*) is never made. Tier mechanics are unoperationalized: Pro's "priority fixes" and "monthly business review, run for you" name no channel, SLA, or access; DFY says "you run it" in pricing.md and "we run it" on the site; the Agency tier lists deliverables every free installer already has. The offer bones (fixed/named/refundable/keep-your-files) are excellent — they deserve claims that survive a diff.

## Licensing risk (assessment, not legal advice)

Highest exposure: **brutalist-ui**. Three cures, pick one: restore the upstream attribution + license notice (if the upstream's MIT license is operative, as the internal build records state — this is the cheapest cure), rewrite the copied tokens/example strings, or obtain permission. What is not a cure is the shipped combination: copied expression, an attribution the CHANGELOG records removing, and a NOTICE affirmatively denying third-party origin. Then: correct NOTICE to claims you can prove (the narrow "no third-party *source code*" sentence may be true; "every skill authored from scratch" is not); fix LICENSE's product name and reconcile "no redistribution" with the public-marketplace distribution model; decide the rename/keep question for the 30+ name collisions (recommended: rename `prompt-master`, `n8n-prd-generator`, `humanizer`, `taste`, `stitch` — identical distinctive names invite side-by-side comparison and copycat threads regardless of legal cleanliness); and either write the clean-room provenance doc the process implies or stop claiming clean-room. The awkward fact a dispute would surface: `lint-cleanroom.sh` bans the upstream author's name — awareness plus scrubbing reads worse than attribution ever would.

---

## Prioritized fix list

**P0 — before any buyer sees it (≈1 day of work):**
1. One number, everywhere: fix 44/99/104 → 112 and 5 → 6 in plugin.json, marketplace.json, getting-started.md, sales-page.md, pricing.md, BRAND.md, site/index.html; then **extend the gate machinery to enforce counts** the way it enforces em-dashes (sync-skills.sh already knows the true count). [S]
2. Repoint the two `tree/v2` hrefs in site/index.html to `main`; fix site/README.md's Pages instruction. [S]
3. Pick `agents/judge` as canonical; fix the 5 skills, 3 docs, and eval.py docstring; correct portability.md. [S]
4. Ship or delete the 9 dangling references (operator's → docs/connectors.md content; team's confidentiality → docs/confidentiality.md; write the other seven or cut the References lines). [M]
5. brutalist-ui: rewrite tokens/example strings (or get permission); rewrite NOTICE to provable claims; fix LICENSE's product name. [M]
6. CI: add `git diff --exit-code -- SKILLS.md docs/commands.md` after regeneration. [S]

**P1 — this week (the wiring):**
7. Agency canon, one pass: `/client` scaffolds `context/{icp,offers}.md` (it already interviews for them) + `reviews/` + `pipeline/`; normalize the 22 non-`work/` writers; add the `Clients/{slug}/goals.md` agency branch to the ~12 house-ledger leakers; one reviews spelling. [L]
8. One severity scale (critical/high/medium/low) across all orchestrator skills and agents; map site-audit's GO/NO-GO to it. [M]
9. Repair the named handshakes: youtube outline→scripting path; churn-watch agency path; portfolio-watch↔portfolio-client contract (add the gather-into-`data/` step + schema mapping, or cut the fan-out and ship the working inline path); pipeline-update captures the fields win-loss/sales-rep-analyzer consume; process-interviewer↔sop-create; operator/connect status enum; setup seeds brand-voice.md and fixes its header whitespace. [L]
10. wp-refresh: require pre-write human approval like wp-publish; replace the impossible "pending revision" instruction with a safe staging recipe. [S]
11. Harden the weak gates: secrets patterns (UPPERCASE=, quoted, sk-proj/sk_live/github_pat/JWT), make the budgets warn-branch fail, extend lint-cleanroom + check-brand to site/ and evals/. [M]
12. Fix eval.py ([company placeholder false-positive, citation double-count, appends_ledger target) and **record the first scorecard baselines** — the harness exists; use it. [M]

**P2 — backlog (the polish that compounds):**
13. Boundary statements ("NOT for X — use /y") for the ~15 collision pairs; merge or differentiate seo-compare/seo-competitor-pages and social-post/linkedin-writer; fix ads-google's empty triggers; remove phantom `/decision`, `/seo-page`, `browse` references. [M]
14. One description grammar + `/command` in every description; fix the two run-ons. [M]
15. Universal frontmatter on templates and seeded vault files; fix team-vault's `---#` routers; scaffold-vs-example-vault parity; wire or delete the 16 orphan templates. [M]
16. Commit the V4 planted-leak fixture so the firewall receipt is reproducible; time a real setup run before shipping "10 min"; add one named-client receipt or drop the framing. [M]
17. exec-dashboard tokens ← assets/brand-tokens.css (currently contradicts its own source of truth); pin agent `model:` where cost/quality matters; give the ads agents the WebFetch their contract assumes. [S]

---

*Full evidence for every claim above, including verbatim quotes and the commands that reproduce each count: [FINDINGS.md](FINDINGS.md). Per-skill grades: [SKILL-SCORECARDS.md](SKILL-SCORECARDS.md). The forward-looking process that prevents each defect class: [PLAYBOOK.md](PLAYBOOK.md).*
