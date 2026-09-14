# Conversion Skills

**CONVERSION / SKILLS** · by Conversion System. Our toolkit: 117 Claude skills that run your growth and remember what moved. It is the toolkit behind our Marketing and Operations builds. Free by request.

Every business runs on context. Who you are, what you sell, who you serve, what you decided, what moved the number. Most of it evaporates. Conversion Skills keeps it. Plain markdown in your own folder, versioned with git. The AI is the runtime. The files are the database. Git is the journal. No platform. No lock-in.

## Three profiles, one architecture
- **Solo.** One operator. Adds `Pipeline/` for deals.
- **Team.** People, roles, real permissions, an audit trail.
- **Agency.** Firewalled `Clients/{slug}/` workspaces. One client per task. Cross-client reads are refused by contract in every client-facing skill, and `scripts/check-firewall.sh` scans the vault for leaks on every push. Its self-test plants a cross-client reference and asserts the scanner catches it, which proves the scanner, not the absence of leaks.

## The 8 modules

Seven are one skill each. The eighth, the Workflow Library, is the other 110.
1. **Setup.** Empty folder to a governed vault. Timed once, on 2026-09-01: 1m39s of machine work producing 35 files, plus however long you take to answer the setup questions. Evidence in `evals/runs/2026-09-01-setup-timed.md`.
2. **Memory.** Persistent business memory and the append-only KPI ledger.
3. **Operator.** A daily run that reads your vault and drafts the day, on a budget, drafts only. It reads a calendar too when you register the bundled iCalendar connector (`skills/_lib/ics_calendar.py`, no API key, no OAuth, a published `.ics` URL is enough). Chat, email and CRM are registry entries with no shipped implementation: the registry describes what a connector must declare, and only the calendar one exists today.
4. **Optimizer.** Audits the vault and ships a fix per finding.
5. **Team OS.** Shared knowledge, role scoping, permissions.
6. **Client OS.** Firewalled per-client delivery for agencies.
7. **Connector layer.** Read and write the OS across tools, within scope, logged.
8. **Workflow Library.** 110 delivery skills across ads, SEO, sales, content, YouTube, creative, and design, all logging what moved.

## The ledger is the moat
`Memory/kpi-ledger.md` is append-only. Every run adds one row: date, metric, baseline, current, target, source, confidence, note. Nothing is erased. The monthly review rolls the whole ledger against a baseline and shows the trend. Cancelling loses the record. That is the point.

## Quickstart, zero infra
1. Point Claude at an empty folder.
2. Run `/setup`. Pick a profile. Paste your site, drop a few docs.
3. A couple of minutes of machine work and a few answers later: a populated vault, a seeded ledger, a first deliverable.

## Guides
Start with `docs/`.
- [docs/getting-started.md](docs/getting-started.md) · what you need, how to install, your first run.
- [docs/commands.md](docs/commands.md) · all 117 commands, what each does, what it needs.
- [docs/daily-use.md](docs/daily-use.md) · the operating rhythm, with worked examples.
- [docs/setup-guide.md](docs/setup-guide.md) · the three profiles.
- [docs/connectors.md](docs/connectors.md) · connect tools and run the operator. Optional.
- [docs/confidentiality.md](docs/confidentiality.md) · ownership, the firewall, permissions, secrets.
- [docs/instruction-layer.md](docs/instruction-layer.md) · how routing and the ledger work.
- [docs/pricing.md](docs/pricing.md) · the tiers, named. Pricing is quoted in writing after the free plan.
- [docs/README.md](docs/README.md) · the full index.

## Repo
```
skills/      117 skills: 7 core module skills, 110 workflow library
templates/   23 document templates Setup copies in
examples/    3 seeded vaults: solo, team, agency
scripts/     6 gates: clean-room, budgets, secrets, firewall, brand, sections
assets/      brand-tokens.css
site/        the landing page, self-contained HTML
docs/        getting-started, commands, daily-use, setup, connectors, and more
BRAND.md     the Conversion System brand, enforced by scripts/check-brand.sh
```

## Receipts
117 skills. 6 gates green on every push, checking form and safety: banned terms, em-dashes,
budgets, secrets, section structure, and a planted cross-client leak caught on every push by the
firewall test. A seventh check compares each skill's `## Outputs` against its own `## Process`, so a
skill cannot promise an artifact its procedure never writes.

Gates do not check whether an output is any good. That is the judged eval layer, and its scorecard
records the failures as well as the passes: `evals/baselines/scorecard.md`.

By Angel Castro · AI & Automation Lead · linkedin.com/in/angelecastro
