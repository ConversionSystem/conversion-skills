---
name: email-sequence
description: Draft a 3-6 email outbound or nurture sequence from offers, ICP, and brand voice when asked to /email-sequence, write an email sequence, cold outreach drip, or nurture flow
---

# Email Sequence

Draft a 3-6 email outbound or nurture sequence in the business's voice, each email with a goal, subject-line options, body, and a single CTA, saved as drafts a human sends from their own tool.

## When to use
- The user asks to "write an email sequence", "build a cold outreach drip", "create a nurture flow", "draft outbound emails", or "warm up these leads".
- A new offer in Company/offers.md needs a multi-touch sequence to a defined ICP segment.
- A list of prospects or signups exists and needs a structured, multi-email follow-up.
- NOT for hand-tuning one message to one named prospect (use `/email-personalize`) or texting a phone list (use `/sms-campaign`, which gates on consent first); this drafts 3-6 connected touches to an ICP segment.

## Inputs
- Company/offers.md (the offer, promise, proof, price posture, primary CTA).
- Company/icp.md (target segment, pains, triggers, objections, language).
- Library/styles/brand-voice.md and Company/brand.md (tone, banned phrases, reading level). Agency: Clients/{slug}/context/brand.md.
- Optional: a named segment, sequence type (cold outbound vs warm nurture), email count (default 4), and a list of prospects or accounts from Pipeline/.
- Optional: any prior baseline reply rate or booked-call rate (from Memory/kpi-ledger.md or Clients/{slug}/goals.md).

## Process
1. Confirm scope: ask the user for sequence type (outbound or nurture), email count (3-6, default 4), and the target segment if more than one ICP exists. Do not block · infer sensible defaults and state them. Then, before anything is drafted, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A claim, term, or channel it prohibits is refused by name with its reason, never softened into something close. A restricted one carries its condition into the draft. If the file does not exist, say so and ask before drafting any public claim. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. Load voice first: read Library/styles/brand-voice.md + Company/brand.md (Agency: Clients/{slug}/context/brand.md). Capture tone rules and banned phrases. Every email is written in this voice.
3. Load substance: read Company/offers.md and Company/icp.md. Extract the offer promise, proof points, the single primary CTA, the segment's top 2-3 pains, buying triggers, and likely objections.
4. Design the arc across the chosen count. Each email advances one job: e.g. (1) relevance + hook, (2) problem/pain agitation, (3) proof/social proof, (4) objection handling, (5) direct ask, (6) breakup. Trim to the chosen count; never pad. One CTA per email, all pointing to the same conversion action (e.g. book a call).
5. Draft each email with: goal (one line), 2-3 subject-line options, a short plain-text body in brand voice, and exactly one CTA. Keep bodies skimmable; cold emails short. Cite any external fact and never invent metrics or case-study numbers · pull proof only from offers.md or approved sources. Before you keep any line of an email, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A price the offers file states as "from" stays "from", and a figure is never rounded up into a bigger class (a $52,000 price is not six figures). A term, benefit, guarantee, timeline, service, or accounting treatment the offers file does not state is not part of the offer, and no call to action invites the reader to one: tag it `[CHECK]` for the owner or leave it out. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read; name what is missing instead.
6. Resolve the slug: kebab-case from sequence purpose (e.g. "cold-outbound-cfos"). Resolve the date as today in ISO (YYYY-MM-DD).
7. Choose the output home. Solo/Team: Content/{slug}-{date}/. Agency: the active client's Clients/{slug}/ workspace only (confidential:true) · never read or write a sibling client.
8. Write final/email-sequence.md with universal frontmatter and status:draft, containing all emails plus a measurement note (where this is tracked: reply rate and/or booked calls) and a suggested send cadence (e.g. day 0, 3, 6, 10).
9. Write final/brief.md (the sequence's goal, segment, arc, and the human send/measurement plan).
10. Ledger: if a prior baseline reply rate or booked-call rate exists, append one row per relevant metric to the ledger (set baseline, current = baseline, target from the user or a stated assumption, confidence per the source). If no baseline exists, do not invent one · note in the brief that the first send establishes the baseline.
11. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Solo/Team: `Content/{slug}-{date}/final/email-sequence.md` (status:draft, all emails + measurement note + cadence).
- Solo/Team: `Content/{slug}-{date}/final/brief.md` (goal, segment, arc, send + measurement plan).
- Agency: the same two files under `Clients/{slug}/` per that client's content path, confidential:true.
- Ledger row(s), only if a baseline exists · append-only, exact columns, never edit prior rows:
  - Solo/Team: `Memory/kpi-ledger.md`
  - Agency: `Clients/{slug}/goals.md`
  - Example: `| 2026-06-18 | email reply rate | 4% | 4% | 8% | prior campaign export | reported | baseline for cold-outbound-cfos sequence |`

## Guardrails
- DRAFT-ONLY: status:draft on every file. Never send, schedule, or connect to an email tool to dispatch. A human sends from their own platform.
- VOICE: brand-voice.md + brand.md loaded before writing; honor banned phrases and tone. Agency uses the client's voice.
- FIREWALL (Agency): write only into the active client's Clients/{slug}/ workspace; never read a sibling client; outputs confidential:true.
- PROVENANCE: cite sources for any external fact; never invent metrics, names, or results. Proof comes only from offers.md or cited sources.
- LEDGER: append-only with exact columns and confidence in {confirmed,reported,inferred,stale}; never edit or reorder prior rows; only add a row when a real baseline exists.
- Route to canonical homes; kebab-case slugs; ISO dates; universal frontmatter on every .md.
- CONSTRAINTS FIRST. Read `Company/constraints.md` (Agency: the active client's `context/constraints.md`) before drafting. Never write a prohibited claim, carry every required disclosure into the draft, and respect the approval gate named there. If the file does not exist, say so rather than assuming the business is unconstrained.
- **CLAIMS AT SOURCE SIZE.** No line claims more than its source holds: no every from one, no "from" dropped, no term the offers file lacks, no call to action to an offer that does not exist. Step 5 checks each one before it is kept.

## References
- Company/offers.md, Company/icp.md
- Library/styles/brand-voice.md, Company/brand.md (Agency: Clients/{slug}/context/brand.md)
- Memory/kpi-ledger.md (Agency: Clients/{slug}/goals.md)
