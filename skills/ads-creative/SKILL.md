---
name: ads-creative
description: Drafts ad creative, draft ads, in brand voice with hooks, primary text, headlines, and variants per platform and format, triggered by /ads-creative, "write ad copy", "ad creative", or "draft ads"
---

# Ad Creative

Drafts ad creative in the brand voice across platforms and formats, with hooks, primary text, headlines, descriptions, and tested variants. Draft only, written to file, never posted.

## When to use
- You need ad copy for a launch, an offer, a campaign, or a single placement.
- You want several angles to test, not one safe version.
- You are briefing a designer or a media buyer and need the words first.
- You ran /ads-plan or /ads-audit and now need the creative those flagged.

## Inputs
- The offer and the audience: Company/offers.md, Company/icp.md, Company/profile.md.
- The voice: Library/styles/brand-voice.md (Agency: the active client's voice file under Clients/{slug}/).
- Target platform and format (Meta, Google, LinkedIn, TikTok, YouTube, Microsoft), supplied by you or read from the campaign brief.
- Any proof to cite: case studies in Operations/case-studies/, metrics in Memory/kpi-ledger.md, testimonials in Operations/.
- Optional connectors registered in _system/connectors.md (a competitor ad export, an analytics export). Default to a provided export or run without them.

## Process
1. Read the voice file first. If Library/styles/brand-voice.md is missing, stop and say so. Copy never ships without a voice to match. Agency: read the active client's voice file, never a sibling client's. Then, before any channel is planned, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel it prohibits is refused by name with its reason, never planned around or quietly swapped for a neighbour. A restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending any channel. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. Read the offer, the ICP, and the profile so the copy names the buyer, the pain, and the promise in concrete terms. Pull any proof you can cite. Never invent a metric; if a number appears, it must trace to Memory/kpi-ledger.md or a named source.
3. Confirm the platform and format. For each, note the character ceilings and the count of assets a campaign expects (for example, Meta primary text plus headline plus description; Google responsive search with 15 headlines and 4 descriptions; LinkedIn intro plus headline). Write to the limits, not over them.
4. Draft 3 to 5 distinct angles, not 5 rewrites of one. Cover at minimum: a pain-led hook, a proof-led hook, an offer-led hook, and a curiosity or pattern-break hook. State the angle above each block so the buyer knows what is being tested.
5. For each angle and format, write the full asset set: hook or primary text, headline variants, description variants, and the call to action. Keep verbs first, numbers over adjectives, one idea per line. Run the brand check: no em-dashes, no blocklist words.
6. Add a short test note per angle: what it tests, what a win looks like, which metric in Memory/kpi-ledger.md it should move. Do not predict results.
7. Write the file. Solo/Team: Content/{slug}-{date}/final/ad-creative.md. Agency: Clients/{slug}/work/{slug}-{date}/final/ad-creative.md with confidential:true in the frontmatter. Save the brief and any inputs alongside in the same folder under brief.md and data/.
8. If a tracked metric moves because this creative shipped later, that is logged by the skill that confirms the result, not here. This skill drafts only.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Content/{slug}-{date}/final/ad-creative.md (Agency: Clients/{slug}/work/{slug}-{date}/final/ad-creative.md, confidential:true): angles, full asset sets per platform and format, character counts, call to action, and per-angle test notes.
- Content/{slug}-{date}/brief.md: the offer, audience, platform, and format the draft was built from.
- No ledger row. This skill writes copy, it does not move a metric. A row is appended later by the skill that confirms a live result.

## Guardrails
- DRAFT-ONLY: write copy to file. Never publish, post, schedule, boost, or change a budget or a bid.
- VOICE: match Library/styles/brand-voice.md (Agency: the active client's voice). No copy without a voice file present.
- FIREWALL (Agency): the active client only. Never read a sibling client. Client outputs carry confidential:true.
- PROVENANCE: cite every claim. Never invent a metric, a result, or a quote. A number must trace to Memory/kpi-ledger.md or a named source.
- BRAND: no em-dashes anywhere. No blocklist words. Numbers over adjectives, verbs over nouns, terse.
- CONSTRAINTS FIRST. Before planning or recommending any channel, read `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel listed there as prohibited is refused BY NAME with its reason, never planned around, substituted silently, or hedged; a restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending paid spend.

## References
- Library/styles/brand-voice.md
- _system/connectors.md
- Memory/kpi-ledger.md
