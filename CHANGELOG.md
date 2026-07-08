# Changelog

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
