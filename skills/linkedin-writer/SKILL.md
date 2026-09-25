---
name: linkedin-writer
description: Draft LinkedIn posts in brand voice from an idea, lesson, result, or offer, with a hook-first main post and two variants, triggered by /linkedin-writer, "write a LinkedIn post", "draft a LinkedIn post", or "turn this into a LinkedIn post"
---

# LinkedIn Writer

Turn one source (an idea, a lesson, a result, or an offer) into a hook-first LinkedIn post in brand voice, plus two variants, written as drafts only.

## When to use
- You have a single idea worth one post and want it shaped for LinkedIn.
- A lesson in Memory/lessons.md is worth sharing publicly.
- A result or KPI move from Memory/kpi-ledger.md is post-worthy.
- You want to announce or re-angle an offer from Company/offers.md.
- You want a main post plus two variants to pick from or A/B over time.
- NOT for a multi-platform batch of posts (use `/social-post`); this writes one LinkedIn post plus two variants.

## Inputs
- The source: an idea string, a lesson line, a result, or an offer name.
- Voice rules: Library/styles/brand-voice.md (agency profile: the active client's voice).
- Supporting facts (optional): Memory/kpi-ledger.md for any metric, Company/offers.md for offer terms, Company/icp.md for who reads this.
- A slug for the topic and today's date for the output folder.

## Process
1. Read Library/styles/brand-voice.md and load the voice rules. In the Agency profile, read the active client's voice from Clients/{slug}/ and write in that voice, never the agency's. Then, before anything is drafted, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A claim, term, or channel it prohibits is refused by name with its reason, never softened into something close. A restricted one carries its condition into the draft. If the file does not exist, say so and ask before drafting any public claim. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. Resolve the source. If it points at a lesson, read the line in Memory/lessons.md. If it cites a result or metric, read the matching row in Memory/kpi-ledger.md (Agency: the active client's Clients/{slug}/goals.md) and use the exact numbers and source. If it names an offer, read Company/offers.md (Agency: the client's Clients/{slug}/context/offers.md). Never invent a metric, a quote, or a claim.
3. Read Company/icp.md (Agency: the active client's Clients/{slug}/context/icp.md) to fix the reader: who they are, what they want, what they already tried.
4. Pick one idea. One post carries one idea and one call to action. Cut everything that is not that idea.
5. Write the hook as the first line. Make line one earn line two: a number, a sharp claim, a named mistake, or a question the reader is already asking. No throat-clearing.
6. Write the body: 4 to 10 short lines, one thought per line, white space between beats. Lead with the specific, back it with the number or the example, then the takeaway. Before you keep any line of the post, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A price the offers file states as "from" stays "from", and a figure is never rounded up into a bigger class (a $52,000 price is not six figures). A term, benefit, guarantee, timeline, service, or accounting treatment the offers file does not state is not part of the offer, and no call to action invites the reader to one: tag it `[CHECK]` for the owner or leave it out. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read; name what is missing instead.
7. Write one call to action: comment a word, reply for the file, book a slot, read the case study. Pick one and only one.
8. Write two variants of the full post that keep the same idea and call to action but change the angle: variant A leads with the hard number or result, variant B leads with the story or the mistake. Each variant gets its own hook.
9. Pass each post through the voice rules: numbers over adjectives, verbs over nouns, terse lines, no banned words, no em-dashes. Rewrite any line that fails.
10. Mark the file confidential:true in the front matter for the Agency profile (a client deliverable). Solo and Team leave it standard.
11. If you cited a metric that has moved since its last ledger row, append a new row to Memory/kpi-ledger.md (Agency: the active client's Clients/{slug}/goals.md, never the firm ledger, which every session loads). Never edit a prior row.
12. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Content/{slug}-{date}/final/linkedin-post.md (Agency: Clients/{slug}/work/{slug}-{date}/final/linkedin-post.md): the main hook-first post plus variant A and variant B, each labeled, each ready to copy. Front matter records the source, the voice used, and (Agency) confidential:true.
- Content/{slug}-{date}/brief.md (Agency: Clients/{slug}/work/{slug}-{date}/brief.md): one block recording the source, the reader, the single idea, and the call to action, so the post is traceable.
- Memory/kpi-ledger.md (Agency: Clients/{slug}/goals.md): one appended row only when a cited metric has moved since its last row (columns: date, metric, baseline, current, target, source, confidence, note).

## Guardrails
- Draft only. Never post, publish, schedule, or send. The human posts.
- One idea, one call to action per post. If it needs two, it is two posts.
- Voice comes from Library/styles/brand-voice.md (Agency: the client's voice). Never the model's default voice.
- Provenance: cite the source for every number and every quote. Never invent a metric, a result, or a testimonial.
- Agency firewall: read only the active client. Never read a sibling client. Client outputs carry confidential:true.
- No em-dashes, no banned words. Numbers, not adjectives.
- CONSTRAINTS FIRST. Read `Company/constraints.md` (Agency: the active client's `context/constraints.md`) before drafting. Never write a prohibited claim, carry every required disclosure into the draft, and respect the approval gate named there. If the file does not exist, say so rather than assuming the business is unconstrained.
- **CLAIMS AT SOURCE SIZE.** No line claims more than its source holds: no every from one, no "from" dropped, no term the offers file lacks, no call to action to an offer that does not exist. Step 6 checks each one before it is kept.

## References
- Library/styles/brand-voice.md
- Memory/lessons.md
- Memory/kpi-ledger.md
- Company/offers.md
- Company/icp.md
