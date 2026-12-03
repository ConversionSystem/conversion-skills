---
name: title-generation
description: Generate click-optimized title variants for a video, page, or headline with the angle each takes and the one to test first, triggered by /title-generation, "write titles", "headline options", or "what should I call this"
---

# Title Generation

Draft a set of titles for a video, post, or page, optimized for the click against a named target audience, with the angle each variant takes and a clear pick to test first.

## When to use
- A piece of content (video, blog post, landing page, email subject) needs a title and you want options, not one guess.
- A published piece is under-performing on click rate and you want fresh angles to test.
- You have a working title but want to pressure-test it against alternatives before locking it.
- NOT for the full package of one chosen video (title, thumbnail, and description together); use `/youtube-packaging`. This generates title options for any surface.

## Inputs
- The content itself or a tight summary: topic, the promise, the payoff a reader gets.
- Target audience. Pull from `Company/icp.md`. For an agency client, pull from `Clients/{slug}/context/icp.md` instead.
- Surface and format: YouTube title, blog H1, landing-page hero, email subject line. Each has a different length budget and click logic.
- Voice rules from `Library/styles/brand-voice.md`. For an agency client, the client's voice from `Clients/{slug}/context/brand.md`.
- Optional: a working title, past winners, or a list of words the brand avoids.

## Process
1. Read the inputs. Confirm surface, format, and length budget (YouTube around 60 characters before truncation, email subject around 40, blog H1 flexible). If the audience is thin, read `Company/icp.md` (or `Clients/{slug}/context/icp.md` for an agency client) and name the one reader you are writing to.
2. Name the core promise in one sentence: what the reader gets and why they should care now. Everything keys off this.
3. List 5 to 7 angles to attack the click from. Cover a spread, for example: the specific outcome, the named pain, the number or proof, the contrarian take, the curiosity gap, the "how to" direct, the status or identity hook. Note which angles fit the audience and which feel forced.
4. Draft 10 to 14 title variants across those angles. Keep each inside the length budget. Use numbers over adjectives, verbs over nouns. Honor the brand voice and the avoid-words list. No clickbait the content cannot pay off.
5. Tag every variant with its angle and a one-line read on who it pulls and what it risks.
6. Score each on a 1 to 5 click pull and a 1 to 5 honesty-to-content. Drop anything that scores high on pull but low on honesty. Before you keep any variant, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read, such as an issue's structure, an email's text, or a video's length; name what is missing instead. Score honesty against that source, not against the pull.
7. Pick one to test first. Say why it wins for this audience on this surface, and name the runner-up to test against it.
8. Write the file. For Solo or Team, write to `Content/{slug}-{date}/final/titles.md` when the piece lives in `Content/`, or to `Projects/{slug}/final/titles.md` when it lives in `Projects/`. For an agency client, write to `Clients/{slug}/work/{project}/final/titles.md` with `confidential: true` in the frontmatter.
9. If this title replaces a live one and you have a click-rate baseline, append one row to `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) recording the metric, baseline, and target. Never edit a prior row.
10. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- A titles file at `Content/{slug}-{date}/final/titles.md` or `Projects/{slug}/final/titles.md` (Solo or Team), or `Clients/{slug}/work/{project}/final/titles.md` with `confidential: true` (Agency). It contains: the core promise, the angle list, the scored variants with their tags, the pick to test first with the runner-up, and the source of the audience read.
- One appended row in `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) only when a live title is being replaced and a click-rate baseline exists, using the exact columns: | date | metric | baseline | current | target | source | confidence | note |.

## Guardrails
- Draft only. Never publish, schedule, or push a title live. Hand the file to the user.
- Every variant must be payable by the actual content. If the title promises a number, a result, or a claim, the content has to deliver it. No invented metrics or quotes.
- Voice comes from `Library/styles/brand-voice.md` (the client's voice for an agency client). Honor the avoid-words list.
- Agency firewall: read only the active client. Never read a sibling client's folder. Client outputs carry `confidential: true`.
- Provenance: cite where the audience read came from. When a metric moves because a title changed, append a ledger row, never overwrite one.
- **CLAIMS AT SOURCE SIZE.** No hook, title, thumbnail line, or spoken line claims more than its source holds. Step 6 checks each one before it is kept.

## References
- `Company/icp.md` and `Library/styles/brand-voice.md` (Solo or Team)
- `Clients/{slug}/context/icp.md` and `Clients/{slug}/context/brand.md` (Agency)
- `Memory/kpi-ledger.md`
