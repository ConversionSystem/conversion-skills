---
name: youtube-scripting
description: Writes a full video script from an outline in the channel voice with spoken lines, on-screen notes, and b-roll cues, say "write the script" or "/youtube-scripting"
---

# YouTube Scripting

Turns an approved outline into a complete, shootable script in the channel's voice, with spoken lines, on-screen text, and b-roll cues.

## When to use
- An outline exists for a video and you want the full word-for-word script.
- A creator or client wants a draft they can read to camera or hand to an editor.
- You are extending a content piece from beat sheet to finished script before a shoot.

## Inputs
- The outline at `Content/{slug}-{date}/final/outline.md` (or a pasted outline if no file exists yet).
- The video brief at `Content/{slug}-{date}/brief.md` for goal, audience, length target, and call to action.
- Voice reference: `Library/styles/brand-voice.md` (Solo/Team). Agency: the client's voice file under `Clients/{slug}/` or the project brief.
- Optional: prior scripts in `Content/` to match cadence, recurring segments, and sign-off.

## Process
1. Read the brief and outline. Confirm the working title, the audience, the runtime target, and the one action the viewer should take at the end. If any of these are missing, note the gap at the top of the draft and proceed with a stated assumption.
2. Load the voice file. Pull 5 to 8 concrete markers: sentence length, contractions, recurring phrases, humor level, how the host opens and closes. Match these, do not invent a new voice.
3. Write a hook for the first 15 seconds. State the payoff in plain words and give the viewer a reason to stay. Keep it under 40 spoken words.
4. Expand each outline beat into spoken lines. Write the way the host talks, short sentences, one idea per line. Read it aloud in your head and cut any line that does not earn its place. Before you keep any spoken line, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read, such as an issue's structure, an email's text, or a video's length; name what is missing instead. An example you wrote yourself is introduced on camera as an example, never as the real one, and any figure the vault does not hold carries `[verify]` in the spoken line itself.
5. For every section, add an on-screen note (text, lower-third, or caption) and a b-roll cue (what the editor shows while the host speaks). Mark these clearly so they are easy to strip later.
6. Place a mid-roll retention beat near the one-third and two-third marks: an open loop, a question, or a pattern break that pulls the viewer forward.
7. Write the call to action from the brief. One ask, stated once, in the host's words. No stacking three asks at the end.
8. Add an end screen line: what to watch next and the sign-off the channel always uses.
9. Estimate runtime at roughly 130 to 150 spoken words per minute. Compare to the target and flag if the draft runs long or short.
10. Save the script to `Content/{slug}-{date}/final/script.md`. Mark it DRAFT at the top. Do not publish, upload, or schedule anything.
11. Append a ledger row only if this script ships and a tracked metric moves, for example planned video count. A DRAFT script has not shipped, so append no row and say so.
12. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Content/{slug}-{date}/final/script.md`: the full script, each section showing SPOKEN lines, an ON-SCREEN note, and a B-ROLL cue, plus hook, retention beats, call to action, and sign-off. Marked DRAFT.
- A short header block in the same file: working title, runtime target vs estimate, audience, the one viewer action, and any assumptions made.
- A ledger row in `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) only if this script ships and a tracked metric (for example, planned video count or content output) moves. Append, never edit a prior row: `| date | metric | baseline | current | target | source | confidence | note |`.

## Guardrails
- Draft only. Never publish, upload, schedule, or send. The creator records and posts.
- Voice comes from the voice file. Agency work uses the client's voice, never the house voice, and the file is written `confidential: true`.
- Cite any stat, quote, or claim the host says on camera. Never invent numbers, studies, or testimonials. If a figure is unverified, mark it `[verify]` in the script.
- Agency firewall: read only the active client's folder, never a sibling client.
- Keep on-screen notes and b-roll cues visually distinct from spoken lines so an editor or host can scan the page fast.
- **CLAIMS AT SOURCE SIZE.** No hook, title, thumbnail line, or spoken line claims more than its source holds. Step 4 checks each one before it is kept.

## References
- `Content/{slug}-{date}/final/outline.md`
- `Content/{slug}-{date}/brief.md`
- `Library/styles/brand-voice.md`
