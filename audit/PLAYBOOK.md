# Skill Development Playbook — author, test, improve

The process that prevents every defect class found in the 2026-07-08 audit ([AUDIT.md](AUDIT.md), [FINDINGS.md](FINDINGS.md)) from shipping again. Written to be followed by Claude or a human verbatim: every rule is a command, a file to write, or a checklist to score — and every rule cites the finding class it exists to prevent. Run all commands from the repo root.

---

## Part 1 — AUTHOR: the standard for a new skill

### 1.1 Before writing anything: the collision check
```bash
# For each trigger phrase you plan to claim:
grep -in "your phrase" SKILLS.md docs/commands.md
```
Any hit in another skill's row means you either pick a different phrase or add a boundary statement to **both** skills (see 1.3). *Prevents: the ~15 unbounded trigger collisions — "write a LinkedIn post" ×2, "analyze the pipeline" ×2, "technical SEO" ×2, "rank … for {keyword}" ×3 [B4-002, B6-004, B2-006/008].*

### 1.2 Frontmatter contract
- `name:` equals the directory name exactly.
- `description:` is ONE line, no colon (the validator in `scripts/sync-skills.sh:15` enforces this), ≤400 chars, in the **house grammar**:

  `<What it does and the deliverable it writes> · triggers on /<command>, "<phrase 1>", "<phrase 2>", "<phrase 3>"`

  The `/command` is mandatory and must be the real command (it will exist in `docs/commands.md` after sync — verify, don't invent). Quoted phrases, comma-separated, no run-ons.
  *Prevents: six coexisting trigger grammars, only 24/112 descriptions carrying their command, two unpunctuated run-on descriptions, and the phantom `/decision` alias [B1-013, B3-017, B9-009/018, B6-012].*

### 1.3 Body: the section order and the boundary rule
`## When to use` → `## Inputs` → `## Process` → `## Outputs` → `## Guardrails` → `## References`.

- **When to use MUST contain a boundary statement** naming the nearest sibling(s): `NOT for <X> — use the <y> skill.` The reference implementations: `lead-enrich:15`, `repurpose:15`, `ads-landing:16`. Name the actual skill — "the single-message companion skill" is not followable [B6-013, B4-009].
- **Every Input names its source path AND its missing-input behavior** (ask / fallback / STOP). *Prevents the stall class [B1-012, B6-007/008].*
- **Every Output is an exact path** from the canon table (1.4). No ellipses, no "per your taxonomy" [B4-005].
- Skills that audit, score, mutate shared state, or touch client data also carry `## Red flags`, `## Verification`, `## Rationalizations` — and the slug goes into BOTH `CONTRIBUTING.md`'s tagged list and `scripts/check-sections.sh`'s `HEAVY` list, which must stay identical [B9-014/015].

### 1.4 THE PATH CANON (copy from this table, never improvise)
| Artifact | Solo/Team | Agency |
|---|---|---|
| Deliverable home | `Projects/{skill}-{slug}-{YYYY-MM-DD}/` — `brief.md` at root, `data/`, `final/` | `Clients/{slug}/work/{skill}-{deliverable-slug}-{date}/` + `confidential: true` |
| Content piece | `Content/{slug}-{date}/` (brief at root, deliverables in `final/`) — reuse an existing folder from content-plan; don't mint a parallel one [B4-011] | `Clients/{slug}/work/…` (same rule) |
| KPI ledger | `Memory/kpi-ledger.md` | `Clients/{slug}/goals.md` — never the house ledger [B1-005, B6-010, B7-006] |
| Ledger header | `\| date \| metric \| baseline \| current \| target \| source \| confidence \| note \|` — single-spaced (setup's double-space variant fails memory's exact check [B9-006]); confidence ∈ {confirmed, reported, inferred, stale}, nothing else [B3-009, B8-010] |  |
| Reviews | `Operations/reviews/{date}-{skill}.md` | `Clients/{slug}/reports/{date}-{skill}.md` (the folder `/client` actually scaffolds) [B6-005, B7-003] |
| Meetings | `Operations/meetings/` | `Clients/{slug}/meetings/YYYY-MM-DD-{topic}.md` [B5-007] |
| Client context reads | — | `Clients/{slug}/profile.md`, `goals.md`, `context/{icp,offers,brand,stack,people}.md` — and `/client` MUST scaffold every file this row lists [X4-001, B6-001] |
| System files | `_system/config.md`, `_system/rules.md` (always with `.md` [B8 census]), `_system/connectors.md` (status ∈ {active, paused, draft, unavailable, revoked} — the connect enum; never "enabled"/"disabled" [B9-004]), `_system/audit/{date}-{skill}.md` (dated file, never a bare directory [B4-017]) |  |
| Decisions | `Memory/decisions/YYYY-MM-DD-{slug}.md` — date-prefixed, always [B9-010] |  |
| Agents | `agents/<name>` — the plugin path. `_system/agents/…` does not exist and never will [X2-003/004] |  |
| Severity scale | `critical / high / medium / low` — skills AND agents, no exceptions [X2-006/007, B1-021] |  |

### 1.5 References may contain exactly three things
1. A bundled file that **ships**, at the skill-relative path `skills/<slug>/references/…` — verify before commit:
```bash
grep -o '\(references\|assets\|scripts\)/[A-Za-z0-9_.-]*\.[a-z]*' skills/<slug>/SKILL.md | \
  while read r; do [ -f "skills/<slug>/$r" ] || [ -f "$r" ] || echo "MISSING: $r"; done
```
2. A vault path from the canon table.
3. A `/command` that exists in `docs/commands.md`.

Anything else is fiction. *Prevents: the 9 dangling references across 7 skills — the audit's C2 class — and the phantom `/seo-page` and `browse` handoffs [B1-001/002, B4-001, B2-001/002, B9-001, B7-001, B8-001].* If a bundled reference ships, a Process step must actually load it [B8, output-enforcement].

### 1.6 The agency-mode checklist (every client-capable skill carries all six)
1. Resolve the active client; scope mismatch = hard stop.
2. Reads: only the canon context paths (1.4), only the active client.
3. Writes: `Clients/{slug}/work/…` — nothing outside it.
4. Ledger: `Clients/{slug}/goals.md`, exact header.
5. Frontmatter: universal keys + `confidential: true`.
6. Firewall clause: never read a sibling `Clients/{slug}/`.
*Prevents: the entire C5 class — the audit's single biggest root cause ("Solo/Team near-perfect; every High traces to Agency mode" [B6 verdict]).*

### 1.7 Orchestration contracts (skills that spawn agents)
Write the handshake as a pair-table that appears **in both files**:
| item | skill side | agent side |
|---|---|---|
| gather step | skill Process step N writes `data/<layout>` | agent Inputs name the same layout |
| return schema | skill merge step consumes fields {a, b, c} | agent Outputs return exactly {a, b, c} |
| severity | critical/high/medium/low | same |
| tools | — | agent frontmatter grants every tool its contract uses (an agent told to "fetch URLs" gets WebFetch [X2-012]) |
*Prevents: the impossible portfolio-watch↔portfolio-client contract, the seo/ads severity Babel, and the starved architecture lens [X2-001/002/006/007/013].*

### 1.8 Write scope and external actions
Outputs listed = files touched, nothing more. DRAFT-ONLY on anything live. Any connector write to an external system requires explicit human approval **before** the write, wp-publish-style ("No approval, no push"), not after staging [B3-003, wp-refresh lesson].

---

## Part 2 — TEST: definition-of-done before a skill ships

Run all eight. A skill that fails any of them does not merge.

1. **Gates green:** `./scripts/sync-skills.sh` (frontmatter validation + the 6 gates, regenerates catalogs).
2. **Reference integrity:** the 1.5 one-liner returns nothing.
3. **Path-canon lint:** no forbidden variants in the new skill:
```bash
grep -nE 'Clients/\{slug\}/(Projects|Content|final|reviews|operations)|_system/agents|_system/rules([^.]|$)|Clients/\{slug\}/(icp|brand-voice|brand)\.md|Memory/kpi-ledger\.md.*Agency|confidence.*(high|low|medium)[^,]' skills/<slug>/SKILL.md
```
(Adopt this as gate #7, `scripts/check-paths.sh`, run by sync-skills.sh — the audit found 22 skills would fail it today; that is the point.)
4. **Collision check:** every quoted trigger grep'd against `SKILLS.md`; hits require boundary statements both sides (1.1/1.3).
5. **Phantom-command check:** every `/token` in the body exists in `docs/commands.md`.
6. **The dry-run stall test:** copy `examples/solo-vault` to a temp dir, invoke the skill against it with one realistic request, and record the FIRST stall point (missing scaffold file, undefined connector, unobtainable data, undefined threshold). A stall on a missing scaffold file fails the test — either `setup`/`client` scaffolds it or the skill defines the fallback. *This single test, run once per skill, would have caught brand-voice.md (79 consumers, never seeded), context/icp.md (17 consumers, never created), and the outline→scripting break [B9-003, X4-001, B5-001].*
7. **Eval fixture ships with the skill:** `evals/fixtures/<skill>.json`, ≥1 case, `python3 scripts/eval.py validate` green. Template with the harness's sharp edges avoided:
```json
{
  "skill": "example-skill",
  "cases": [
    {
      "id": "core-run",
      "input": "One realistic user request, verbatim.",
      "must": ["names the deliverable path", "cites a source per number"],
      "auto_checks": [
        { "id": "sections", "type": "requires_sections", "sections": ["Findings", "Next actions"] },
        { "id": "depth", "type": "min_words", "min": 400 },
        { "id": "no_dash", "type": "no_em_dash" },
        { "id": "clean", "type": "no_placeholders" }
      ]
    }
  ]
}
```
   Sharp edges until the harness is repaired (Part 3.4): only use `appends_ledger` when the scored file itself contains the ledger row [B4-008]; don't use `no_placeholders` on skills whose guardrails mandate `[CHECK]`-style markers — eval.py's ban list includes `[check]` and `[company`, which also false-positives on legitimate `[Company strategy](…)` citations [B4-018, X3-007].
8. **Baseline recorded:** run the skill once for real, `python3 scripts/eval.py score <skill> <output-file>` — `evals/baselines/scorecard.md` must gain a row. The harness has existed since June with **zero recorded runs** [X3]; a harness that never runs is documentation cosplay.

**Judge layer:** subjective axes (specificity, evidence, actionability) are scored 0–5 by a human or by a *scoring* agent. Do not assign this to `agents/judge` — its contract is binary real/refuted and explicitly refuses scoring [X2-010]. If you want it automated, add `agents/eval-scorer` with a scoring contract.

---

## Part 3 — IMPROVE: the loop over time

### 3.1 One number, one source (release discipline)
Every skill add/remove: `sync-skills.sh` → CHANGELOG entry → version bump. Then make the counts self-enforcing — `scripts/check-counts.sh` (gate #8):
```bash
N=$(find skills -name SKILL.md | wc -l | tr -d ' ')
G=6  # gates
for f in .claude-plugin/plugin.json .claude-plugin/marketplace.json docs/getting-started.md \
         docs/sales-page.md docs/pricing.md BRAND.md site/index.html README.md; do
  grep -oE '[0-9]+ (Claude )?skills' "$f" | grep -v "^$N " && echo "STALE COUNT in $f" && exit 1
done
grep -rn "[0-9] gates" README.md docs/ site/ | grep -v "$G gates" && exit 1
exit 0
```
*Prevents C1 forever — the em-dash gate already proves the pattern works; this points the same machinery at the claims that sell [X5-023 → X5-001..004].*

### 3.2 CI that can actually fail on drift
- After regeneration in `verify.sh`: `git diff --exit-code -- SKILLS.md docs/commands.md` [X3-001].
- **The handshake test** (integration smoke, catches the whole C5/C7 class): scaffold a temp vault exactly per `setup`'s "Always create" list, then assert every path any skill reads exists or has a defined producer:
```bash
grep -rhoE "(Library/styles/[a-z-]+\.md|context/[a-z-]+\.md|_system/[a-z]+\.md)" skills/*/SKILL.md \
  | sort | uniq -c | sort -rn | while read n p; do
    [ -e "$TMPVAULT/$p" ] || echo "read by $n skills, scaffolded by nothing: $p"
  done
```
- Harden the gates the audit found soft: secrets patterns (`[A-Z_]+=`, quoted values, `sk-proj-`, `sk_live_`, `github_pat_`, `AIza`, JWT shape), make check-budgets' warn-only branch fail, extend lint-cleanroom/check-brand to `site/` and `evals/` [X3-003, X3 per-script verdicts].

### 3.3 Monthly re-eval
Run every fixture, `eval.py score`, diff against `evals/baselines/scorecard.md`. Any regression: fix the skill or revert the change — the same append-only trend discipline the product sells for KPIs, applied to itself. Review the trend in the monthly business-review.

### 3.4 Repair the measuring instruments first
Before trusting scores: fix eval.py's `[company` placeholder false-positive and citation double-count; give `appends_ledger` a target-file parameter; make `ledger.py` **error on malformed rows instead of silently dropping them** (empirically: a 7-cell row vanishes and the rollup reports a stale value in a ledger that forbids corrections [X3-009 + reproduction]).

### 3.5 Collision-matrix maintenance
Regenerate the trigger table on every merge (the synthesis script from this audit, or: extract quoted phrases from all descriptions, report any phrase in 2+ skills). A new skill may not add an unbounded collision — bounded (both sides state the boundary) is fine.

### 3.6 Feedback capture → fixtures
Every real-run failure gets one line in `evals/feedback.md`: `| date | skill | first stall | root cause | fix |`. Monthly: convert each recurring stall into a deterministic auto_check or a scaffold fix. Field failures are free eval cases; today they evaporate.

### 3.7 Deprecation / merge process
When two skills overlap: pick the owner; the other gets a boundary statement or `status: deprecated` in frontmatter + a CHANGELOG line + removal from marketing counts on the next release. Current candidates from the audit: seo-compare ↔ seo-competitor-pages (near-duplicates, both scored Delete-or-merge-adjacent), social-post ↔ linkedin-writer, title-generation ↔ youtube-packaging, audio-transcriber ↔ meeting-capture (transcript path), taste ↔ redesign.

### 3.8 Provenance rule going forward
A new skill inspired by third-party work is written **from a spec by someone who has not read the upstream text**, and `docs/provenance.md` records: skill, inspiration source, spec author, writer, date. NOTICE then claims only what provenance.md can prove. Never ship a scrubbing rule (banning an author's name in `lint-cleanroom.sh`) in place of a provenance record — in any dispute, awareness-plus-scrubbing reads worse than attribution ever would [X6-001/002/003].

---

## The five-line version

1. Copy paths from the canon table; never improvise a folder.
2. Every trigger phrase is grep'd before it's claimed; every boundary is stated in both files.
3. Every referenced file exists; every referenced command exists; every agent contract matches its skill.
4. A skill ships with a fixture, a recorded baseline, and a passed stall test on a scaffolded vault.
5. Counts, paths, and handshakes are gates, not intentions — if a claim matters, a script checks it.
