---
name: social-post
description: Draft hook-first social posts in brand voice as N variants per platform from an idea, lesson, published asset, or metric win, written as drafts you ship yourself when you say /social-post, draft a social post, post this across platforms, turn this into posts, or make social variants
---

# Social Post

Turn a single source into hook-first social post variants in the business's voice, saved as drafts a human reviews and posts. Every batch ties to a top-of-funnel metric and records how that metric is measured.

## When to use
- You have a raw idea, angle, or hot take and want it shaped into posts.
- You want to amplify a lesson from `Memory/lessons.md` into social-ready language.
- You published an asset (blog post, case study, newsletter, landing page) and want top-of-funnel posts that drive back to it.
- A metric moved (a win, a milestone, a result) and you want to talk about it without inventing numbers.
- You need several angles to A/B or to schedule across a week, per platform.
- NOT for one polished LinkedIn post (use `/linkedin-writer`) or fanning a single asset across many channels (use `/repurpose`); this batches short posts, usually multi-platform.

## Inputs
- Source (one of): a plain idea/angle from the user; a lesson reference like `Memory/lessons.md#some-lesson`; a published asset path (e.g. `Content/{slug}-{date}/final/...`, `Operations/case-studies/...`, `Projects/{slug}/final/...`); or a metric win (point at the ledger row).
- Platforms requested (e.g. LinkedIn, X, Threads, Instagram caption). Default to LinkedIn + X if unspecified.
- N = variants per platform. Default N=3.
- Voice files: `Library/styles/brand-voice.md` + `Company/brand.md` (Solo/Team) OR `Clients/{slug}/context/brand.md` (Agency).
- Optional: target audience from `Company/icp.md` (or `Clients/{slug}/context/icp.md`), the CTA/destination URL, and any existing `Content/{slug}-{date}/brief.md`.
- Optional connectors registered in `_system/connectors.md` (e.g. analytics for follow-through rate). Never required.

## Process
1. Confirm scope: which source, which platforms, and N variants per platform. If the user only gave a vague idea, restate it as a one-line angle and proceed. Then, before anything is drafted, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A claim, term, or channel it prohibits is refused by name with its reason, never softened into something close. A restricted one carries its condition into the draft. If the file does not exist, say so and ask before drafting any public claim. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. Load voice FIRST. Solo/Team: read `Library/styles/brand-voice.md` then `Company/brand.md`. Agency: read `Clients/{slug}/context/brand.md` for the ACTIVE client only and write in the CLIENT's voice. Pull audience cues from the relevant `icp.md` if present.
3. Resolve the source into raw material:
   - Idea: use the angle as-is; do not embellish with facts.
   - Lesson: read the referenced block in `Memory/lessons.md` and carry its claim and any cited source.
   - Published asset: read the asset, extract 3-5 quotable points, and note its canonical URL/path as the CTA destination.
   - Metric win: read the exact ledger row (`Memory/kpi-ledger.md` Solo/Team, or `Clients/{slug}/goals.md` Agency). Use ONLY the numbers in that row, with its `source` and `confidence`. Never round up, never invent a metric.
4. Pick the destination folder. Reuse the source's `Content/{slug}-{date}/` if it came from one; otherwise create `Content/{slug}-{date}/` with a kebab-case slug and ISO date. Agency: create it under the active client's `Clients/{slug}/work/{slug}-{date}/`, never the firm's `Content/`, and mark every file `confidential: true`.
5. Choose the top-of-funnel metric this batch targets (e.g. impressions, profile clicks, reach, link clicks/click-through to the asset, follows, saves/shares). State how it is measured and where (native platform analytics, UTM on the CTA link, or a connector in `_system/connectors.md`).
6. Draft N variants per platform, each hook-first: Before you keep any line of a variant, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A price the offers file states as "from" stays "from", and a figure is never rounded up into a bigger class (a $52,000 price is not six figures). A term, benefit, guarantee, timeline, service, or accounting treatment the offers file does not state is not part of the offer, and no call to action invites the reader to one: tag it `[CHECK]` for the owner or leave it out. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read; name what is missing instead.
   - Line 1 is a scroll-stopping hook (no throat-clearing, no "I'm excited to share").
   - Body delivers one idea with a concrete proof point or specific detail; respect platform length and format norms.
   - End with one clear CTA tied to the chosen metric (read, reply, follow, click) and the destination URL when applicable.
   - Vary the angle across variants (contrarian, story, listicle, direct-claim) rather than rewording the same hook.
   - Keep all external facts and any metric strictly to what step 3 surfaced; mark anything assumed with a `[CHECK]` tag.
7. Write the output file(s) with full frontmatter and `status:draft`. Group variants per platform under clear headings; label each variant with its angle and the hook.
8. If a metric win seeded the batch, confirm the ledger already holds that row; do not duplicate it. Append a ledger row ONLY when this skill establishes or moves a baseline (e.g. you set the top-of-funnel target for this campaign and it was not recorded before).
9. Append a one-line entry to `_system/audit/` noting source, platforms, variant count, and destination path.
10. Hand back the path and a short summary. Stop. A human edits and posts.
11. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Content/{slug}-{date}/final/social-posts.md` (Solo/Team) OR `Clients/{slug}/work/{slug}-{date}/final/social-posts.md` for the active client (Agency) · all variants, grouped by platform, each `status:draft`, with full universal frontmatter (`type:social-post`, `status:draft`, `owner`, `date`, `reviewed`, `tags` (>=2), `confidential` (true for Agency client work), `source` (the resolved source path/ref), `generated:true`).
- `Content/{slug}-{date}/brief.md` if none existed: records the source, chosen platforms, N, the top-of-funnel metric, and how it is measured.
- Ledger row (only if a baseline/target is newly set), appended to `Memory/kpi-ledger.md` (Solo/Team) or `Clients/{slug}/goals.md` (Agency), exact columns: `| date | metric | baseline | current | target | source | confidence | note |`. Append-only; never edit prior rows.
- Audit line appended under `_system/audit/`.

## Guardrails
- DRAFT-ONLY: every variant is `status:draft`. Never post, publish, schedule, or send to any platform or connector. A human ships it.
- VOICE: load voice files before writing; Solo/Team uses the business voice, Agency uses the CLIENT's voice from `Clients/{slug}/context/brand.md`.
- FIREWALL (Agency): write only into the ACTIVE client's workspace; never read a sibling client; client outputs are `confidential:true`.
- PROVENANCE: cite the source for any external fact; never invent metrics. Use only the numbers in the referenced ledger row, at its stated confidence. Tag unverified claims `[CHECK]`.
- LEDGER: append-only with the exact columns; never edit or reorder prior rows. Only append when a baseline or target is genuinely set or moved.
- Route to canonical homes; kebab-case slugs; ISO dates.
- CONSTRAINTS FIRST. Read `Company/constraints.md` (Agency: the active client's `context/constraints.md`) before drafting. Never write a prohibited claim, carry every required disclosure into the draft, and respect the approval gate named there. If the file does not exist, say so rather than assuming the business is unconstrained.
- **CLAIMS AT SOURCE SIZE.** No line claims more than its source holds: no every from one, no "from" dropped, no term the offers file lacks, no call to action to an offer that does not exist. Step 6 checks each one before it is kept.

## References
- `Library/styles/brand-voice.md`, `Company/brand.md`, `Clients/{slug}/context/brand.md`
- `Memory/lessons.md`, `Memory/kpi-ledger.md`, `Clients/{slug}/goals.md`
- `Company/icp.md` (or `Clients/{slug}/context/icp.md`), `_system/connectors.md`, `_system/audit/`
