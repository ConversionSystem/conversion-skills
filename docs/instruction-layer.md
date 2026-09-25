# The Instruction Layer

Conversion Skills uses a router pattern, so the AI always knows where to read and where to write.

## Root `CLAUDE.md`, the brain (150 lines or fewer)
Read in full at the start of every session. It holds:
- a startup read-routine (what to load, in order),
- a routing map (the one home for every kind of information),
- memory, writing, update, naming, source-of-truth, and conflict rules,
- size budgets, security and confidentiality rules, human-approval rules, voice rules, anti-patterns.

## Folder `CLAUDE.md`, one per top folder (60 lines or fewer)
A local router shaped Purpose, Read, Write, Never, Hand-off. When a task touches a folder, the AI loads that folder's rules and nothing else.

## The compounding ledger
`Memory/kpi-ledger.md` is append-only. Every run that moves a metric adds one row:

`date | metric | baseline | current | target | source | confidence | note`

`confidence` is one of confirmed, reported, inferred, stale. Prior rows are never edited or reordered, so progress is cumulative and auditable. `/business-review` rolls the whole ledger against a baseline and shows the trend.

## Conventions
- Universal frontmatter on every file: type, status, owner, date, reviewed, tags, confidential, source, generated.
- kebab-case slugs, ISO dates, one concept per file.
- Generated rollups carry `generated: true` and are never hand-edited.
- The Optimizer keeps this honest. Dead links, stale context, budget overruns, frontmatter errors, and firewall breaches each come with a fix.

## The final scan
Every skill ends by running `skills/_lib/scan.py` on the files it wrote and on its reply's draft. It prints one line per hit and exits 1 while any FIX line remains.

- **FIX:** em-dashes, the house blocklist in `BRAND.md`, the vault's own avoid list, a price the offers file states with "from" written without it, a credential value, and on Agency another client named in the active client's files.
- **REVIEW:** a claim about what most or many buyers do, and a comparison with anyone else. The run cites the source in the vault or cuts the line.

The reply is scanned as sent: a run writes its reply in full, scans that exact text, and sends it unchanged, rescanning after any edit. It tells the owner the scan came back clean only if the scanner's last run printed `0 to fix` on that text. The scan is a script because, across eight measured batches, runs told to check their own prose did not, and then reported that they had.

By Angel Castro · AI & Automation Lead · linkedin.com/in/angelecastro
