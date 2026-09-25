---
name: memory
description: Persistent business memory operations · append KPI ledger rows, record decisions, capture lessons, define glossary terms, and retrieve what we know about a metric or what moved; invoke when /memory, logging results or asking what do we know about X.
---

# Conversion Memory

The persistent, compounding memory layer of the vault and the read/write operations on it.

## When to use
- A workflow (or the user) reports a metric that moved and needs it logged to the KPI ledger.
- A choice was made that future work must respect · record it as a decision.
- A durable, reusable insight emerged · capture it as a lesson.
- A term needs a canonical, shared definition · define it in the glossary.
- Before stating any metric or fact, retrieve its latest known value.
- Two facts disagree and the conflict must be resolved and logged.
- The user asks "what do we know about X", "what moved", "did we already decide this", or "what's our latest number for Y".

## Inputs
- Metric name, baseline, current, target, source, confidence ({confirmed, reported, inferred, stale}), note · for ledger appends.
- Decision context, the decision itself, rationale, confidence · for decision records.
- A lesson statement and its trigger/context · for lessons.
- A term and its definition · for glossary.
- A query string (metric, topic, or "what moved") · for retrieval.
- Two or more conflicting facts with their dates/confidence · for conflict resolution.

## Process
1. **Classify the request** as one of: append-metric, record-decision, capture-lesson, define-term, retrieve, or resolve-conflict. If ambiguous, ask once; if still unclear, file a note to `Inbox/` and stop.
2. **APPEND a KPI row** (`Memory/kpi-ledger.md`): Read the file. Confirm the header columns are exactly `| date | metric | baseline | current | target | source | confidence | note |`. Require `source` and `confidence` to be present. When either is missing, do not append, and do not hand the user a form: write one ready-to-paste row with every cell filled, baseline and target carried from the prior row for that metric, the reported value in `current`, the most honest legal confidence the report supports (a hedged verbal figure is `reported`, source `user report (chat)`), and a note saying what would raise it to `confirmed`. The user's next action is a paste, not a decision. Also file one note to `Inbox/` carrying the verbatim request and the same row, so the refusal is visible in the vault and not only in the chat; a refused append that leaves no trace is a number that quietly never got logged. Reject outright only if `confidence` is not in {confirmed, reported, inferred, stale}. Append one new row to the bottom with today's ISO date. NEVER edit, reorder, or delete any prior row. If the metric is new, set baseline = current.
3. **RECORD a decision** (`Memory/decisions/YYYY-MM-DD-{slug}.md`): First scan `Memory/decisions/` for prior or contradicting decisions on the same subject. If found, link them and note whether this supersedes or conflicts. Write a new file with universal frontmatter (`source` + `confidence` REQUIRED) and sections: Context, Decision, Rationale, Confidence, Supersedes/Related. Use a kebab-case slug.
4. **CAPTURE a lesson** (`Memory/lessons.md`): Append a dated bullet · what happened, the lesson, and where it applies. Never rewrite earlier lessons.
5. **DEFINE a term** (`Memory/glossary.md`): If the term exists, surface the existing definition and ask before overwriting; otherwise append the term and definition in alphabetical position.
6. **RETRIEVE**: For a metric, scan `Memory/kpi-ledger.md` from the bottom up and return the latest row for that metric. When multiple sources exist, prefer the row with higher confidence and a named `source`. For decisions/lessons/terms, read the relevant file and return the canonical entry with its date and confidence.
7. **RESOLVE a conflict**: When two facts disagree, the one with the newer `reviewed`/`date` and higher `confidence` wins. Record the contradiction as a dated entry in `Memory/lessons.md` and append a `contradiction` row to `Memory/signals.md` so triage schedules the fix. Do not silently delete the losing fact.
8. **Stay within budget**: respect read/write caps in `_system/config.md` and stop cleanly when a cap is hit.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Appended row(s) in `Memory/kpi-ledger.md` (append-only).
- New decision file at `Memory/decisions/YYYY-MM-DD-{slug}.md` with required `source` + `confidence`.
- Appended lesson bullet(s) in `Memory/lessons.md`, including any logged contradiction.
- New or surfaced term in `Memory/glossary.md`.
- For retrieval: the latest ledger row or canonical entry returned inline (no file written).

## Guardrails
- KPI ledger is APPEND-ONLY: never edit, reorder, or delete prior rows; exact column order enforced; `source` + `confidence` required on every row.
- `source` + `confidence` REQUIRED on every decision file; universal frontmatter on all new `.md` files (type, status, owner, date, reviewed, tags (>=2), confidential, source, generated).
- Route every fact to its canonical home; one concept per file; kebab-case slugs; ISO dates.
- Ambiguous entity or subject → file to `Inbox/`, never guess.
- Conflicts are logged, not hidden · newer + higher-confidence wins, loser retained, Optimizer flagged.
- No external sends, deletes, or pricing/permission changes; this skill only reads and appends within `Memory/`, plus a single note to `Inbox/` when a request cannot be classified or an append is refused, as step 1 directs.
- Honor operator budgets in `_system/config.md`; stop cleanly at caps.

## References
none
