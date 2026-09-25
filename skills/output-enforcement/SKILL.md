---
name: output-enforcement
description: Check a design or content output against a written standard and pass or fail each rule with the exact fix, triggers on /output-enforcement, "enforce the brand", "QA this output", "check against spec", "does this pass"
---

# Output Enforcement

Hold a produced output to a written standard, brand, spec, or accessibility bar, and return pass or fail per rule with the exact fix for every miss.

## When to use
- A draft (page, post, email, design, copy) is done and you want it checked before it ships.
- You have a written standard to check against: a brand guide, a spec, an accessibility bar, a house style.
- You want a repeatable QA gate, not a vibe read. Every rule gets a verdict and, on a fail, the precise change.
- Someone says "enforce the brand", "QA this output", "check this against the spec", or "does this pass".

## Inputs
- The output to check. A file path under `Projects/`, `Content/`, or `Operations/`, or pasted text or markup.
- The standard to check against. One or more of:
  - `Company/brand.md` and `Library/styles/brand-voice.md` for voice and brand rules.
  - A spec file in the relevant `Projects/{slug}/brief.md` or a named standard.
  - An accessibility bar (state which: contrast, alt text, heading order, focus, labels).
- Optional: the rule set to apply, if narrower than the full standard.

## Process
1. Resolve the output. Read the target file, or take the pasted content. Note its path and type (copy, page, email, design markup).
2. Resolve the standard. Read `Company/brand.md`, `Library/styles/brand-voice.md`, and any named spec or `Projects/{slug}/brief.md`. List every checkable rule as a flat checklist. If a rule is vague, write down how you will test it before you test it.
3. Load the hard brand rules from `_system/rules`: no em-dashes, no blocklist words, voice from `Library/styles/brand-voice.md`, draft-only on outbound work, cite sources and never invent metrics.
4. Check each rule against the output. For every rule, record:
   - rule id and one-line statement,
   - verdict: PASS or FAIL,
   - on a fail: the exact location (line, selector, or quoted phrase), what is wrong, and the exact fix to apply.
5. Run the mechanical scans every time: em-dash characters, each blocklist word, banned phrases, voice misses (adjectives doing a number's job, nouns doing a verb's job).
6. For accessibility checks, test each named bar concretely: color contrast ratios with the numbers, alt text presence and quality, heading order, link and button labels, focus order. Quote the offending element.
7. Score the result. Count rules, passes, fails. Mark the output BLOCKED if any hard brand rule or any stated must-pass rule fails. Otherwise mark it CLEAR or CLEAR WITH FIXES.
8. Write the report. Put it next to the work it judges:
   - work produced for a project goes to `Projects/{slug}/final/enforcement-{date}.md`,
   - standalone or recurring QA goes to `Operations/reviews/enforcement-{slug}-{date}.md`.
9. Do not edit the output. This skill reports and prescribes. Hand the fixes back so the author or the relevant build skill applies them.
10. Append no ledger row by default; this skill reports, it does not move a number. Append one row to `Memory/kpi-ledger.md` only when the run is tracking a recurring quality metric, using the exact columns.
11. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- A report at `Projects/{slug}/final/enforcement-{date}.md` or `Operations/reviews/enforcement-{slug}-{date}.md` containing:
  - header: output path, standard checked, date, verdict (BLOCKED, CLEAR, or CLEAR WITH FIXES), score (passes of total),
  - a table with columns: rule, verdict, location, fix,
  - a fix list: every failing rule restated as a one-line instruction the author can act on.
- No change to the checked output. No ledger row by default. If this run is tracking a recurring quality metric, append one row to `Memory/kpi-ledger.md` with the exact columns: | date | metric | baseline | current | target | source | confidence | note |.

## Guardrails
- Report only. Never edit the output under review. Prescribe the fix, do not apply it.
- Every fail needs a location and a concrete fix. No "tighten this up" without the replacement text or the exact change.
- Cite the rule. Each verdict points to the line in the standard it came from. Never invent a rule the standard does not state.
- One miss on a hard brand rule blocks the output. Em-dashes and blocklist words are automatic fails.
- Provenance: if the output claims a metric, check it has a source. An unsourced metric is a fail.
- The ledger is append-only. Never edit a prior row.

## Output laws
Apply these to every deliverable this skill checks, and to its own report. Each law names the failure it prevents.
1. Cite as a link. Every citation is an inline `[name](url)` link. Prevents the bare or trailing raw URL dumped at the end with no context.
2. Show the result, not the plumbing. Never narrate the tooling. Do not write "I searched" or "I ran the script". Prevents the reader paying attention to your process instead of your answer.
3. Quote the source. When synthesizing research or voice, weave in at least two verbatim attributed quotes. Prevents unsupported paraphrase that no one can check.
4. Integrate the evidence. No trailing raw evidence dump. Fold every fact into the sentence it supports. Prevents a wall of links or notes pasted under the real output.
5. Degrade loud. When a required input or connector is missing, emit a visible status note that says what is missing and that the output is partial. Prevents silently shipping thin output that looks complete.

## References
- `Company/brand.md`, `Library/styles/brand-voice.md`
- `_system/rules`
- `Projects/{slug}/brief.md` for project-specific specs
- `references/definition-of-done.md` for the standing checklist every deliverable clears before it is called done
