---
name: youtube-outline
description: Structure a video outline from a brief with the hook, beats, retention turns, payoff, and call to action, triggered by /youtube-outline, "outline this video", or "structure my YouTube video". Draft only.
---

# YouTube Outline

Turn a video brief into a filmable outline: the hook, the beats, the retention turns, the payoff, the call to action. Draft only.

## When to use
- You have a brief (from a content brief skill or written by hand) and need a section by section plan before scripting.
- You want to lock pacing, demo placement, and on screen visuals before you write a word of script.
- You are deciding where retention turns go so viewers stay past the first 30 seconds.
- NOT for choosing the angle, hook, and audience in the first place (use `/youtube-brief`) or writing the words (use `/youtube-scripting`); this turns an existing brief into sections, beats, and retention turns.

## Inputs
- A video brief: the main outcome, the points to cover, the proof or demos available. From `Content/{slug}-{date}/brief.md` if it exists, or pasted by the user.
- `Company/icp.md` for audience context (pacing, depth, what they already know).
- `Company/strategy.md` for format preferences and the channel's typical structure.
- `Library/styles/brand-voice.md` for tone on transitions and the call to action (agency: the active client's voice file).
- Optional: a target length and a video type (tutorial, essay, list, case study, contrarian take).

## Process
1. Read the brief. Pull the one sentence outcome, the ordered points, and every piece of proof or demo named. If no brief exists, ask for one or build a 5 line version with the user before continuing.
2. Read `Company/icp.md` and `Company/strategy.md`. Set pacing and complexity to the audience. Note the channel's default structure so the outline matches what works.
3. Name the video type and a target length. Map points to a rough minute budget so the total lands near the target.
4. Draft the hook. Write 3 options in under 15 seconds each: a promise hook (what the viewer leaves with), a story open, a contrarian open. State the promise the rest of the video pays off.
5. Lay out the beats. Propose a section by section structure, each with a name, its purpose, the points it covers (mapped from the brief), and an estimated duration. Show the running total.
6. Place the retention turns. For each section boundary, write the line or move that pulls the viewer forward: an open loop, a payoff tease, a pattern break, a "but here is the catch." Mark where attention tends to drop.
7. Detail each section. For every beat, note the talking points, the demo or proof shown (cited from the brief, never invented), the transition into the next beat, and what is on screen (face cam, screen recording, diagram slide, B roll). Before you keep any hook from step 4 or talking point here, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read, such as an issue's structure, an email's text, or a video's length; name what is missing instead.
8. List the visual needs. Collect every diagram, slide, or visual aid: what it shows, where it appears, a complexity estimate. This feeds a visual or diagram skill later.
9. Mark the demo and example checklist. For each section, call out which points need a live demo, a use case, or a resource, so nothing is vague before scripting.
10. Write the payoff and the call to action. State the resolution that closes the promise from the hook. Draft one call to action in the brand voice, tied to one next step. Draft only, never publish or post.
11. Write the outline to `Content/{slug}-{date}/final/outline.md` (Solo and Team). Agency: write to `Clients/{slug}/work/{date}/final/outline.md` with `confidential: true`, and read only the active client.
12. If this outline sets or revises a target view or watch time number, append one row to `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) with the exact columns, never editing a prior row. If it sets no target, append no row and say so.
13. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Content/{slug}-{date}/final/outline.md` (Solo and Team), or `Clients/{slug}/work/{date}/final/outline.md` (Agency): hook options, beat structure with durations, retention turns, on screen plan, visual needs list, demo and example checklist, payoff, and call to action.
- A frontmatter `status: draft` on the outline file.
- If this outline sets or revises a target view or watch time number, append one row to `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) with the exact columns; never edit a prior row.

## Guardrails
- DRAFT-ONLY. Never publish, schedule, post, or contact anyone.
- VOICE from `Library/styles/brand-voice.md` (agency: the client's voice file).
- FIREWALL (agency): only the active client, never read a sibling, outputs carry `confidential: true`.
- PROVENANCE: every demo, stat, or quote in the outline traces to the brief or a cited source. Never invent metrics or proof. If a number moves, append a ledger row.
- No em-dashes in any drafted copy. Numbers over adjectives, verbs over nouns.
- **CLAIMS AT SOURCE SIZE.** No hook, title, thumbnail line, or spoken line claims more than its source holds. Step 7 checks each one before it is kept.

## References
- `Company/icp.md`, `Company/strategy.md`, `Library/styles/brand-voice.md`
- `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) (append-only)
