---
name: youtube-thumbnail-generate
description: Draft a YouTube thumbnail concept (composition, text, faces, contrast) and either generate the image via a registered image connector or write a precise designer brief, triggered by /youtube-thumbnail-generate, "youtube thumbnail", "thumbnail concept", or "make a thumbnail"
---

# YouTube Thumbnail

Turn a video topic into a click-worthy thumbnail concept, then produce the image (if an image connector is wired) or a tight brief a designer can build from. Draft only.

## When to use
- A video, talk, or short needs a thumbnail and you want a concept before anyone opens a design tool.
- You have a title or hook and need matching art direction (layout, headline text, face, color).
- You want a designer brief precise enough to hand off without a meeting.
- NOT for a general image, hero graphic, or illustration (use `/generate-visual`); this designs a YouTube thumbnail sized and contrasted for the feed.

## Inputs
- Video topic, working title, or hook (required). Pull from the relevant `Content/{slug}-{date}/brief.md` or `Projects/{slug}/brief.md` if it exists.
- Audience and the one promise the thumbnail must telegraph.
- Brand color and type cues from `Company/brand.md` and `Library/styles/brand-voice.md`.
- Optional: a face photo path, a product shot path, or reference thumbnails.
- Connector check: read `_system/connectors.md` to see if an image connector row exists with `status: active`.

## Process
1. Read `Company/brand.md` for color, type, and visual rules. Read the source `brief.md` for the topic, audience, and promise.
2. Read `_system/connectors.md`. Note whether an active image connector is registered. If none, you will output a brief, not an image.
3. Define the single idea the thumbnail sells in 5 words or fewer. One idea, not three.
4. Draft the concept:
   - Composition: subject placement, left/right text zone, focal point, depth.
   - Text: 2 to 4 words, large, readable at 120px wide. Give the exact words.
   - Face: expression and crop (if a face is used), or state "no face".
   - Contrast: foreground vs background separation, color pairing, and the one element the eye lands on first.
   - Safe zones: keep text clear of the bottom-right timestamp overlay.
5. Write 3 concept variants (A, B, C) so there is a choice, each one line of rationale. Before you keep any variant's text, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read, such as an issue's structure, an email's text, or a video's length; name what is missing instead.
6. Produce the deliverable:
   - If an active image connector exists, send the chosen concept (composition, exact text, color, face crop, 1280x720) to it and save the returned image to the project `final/` folder. Log the external call to `_system/audit/`.
   - If no connector exists, write a precise designer brief: dimensions (1280x720, 16:9), exact text, font weight, hex colors, subject and crop, layered z-order, and 2 reference links if available.
7. For Solo and Team, write under the relevant `Content/{slug}-{date}/` or `Projects/{slug}/`. For Agency, write only inside the active `Clients/{slug}/` context, mark outputs `confidential: true`, and use the client's voice from `Clients/{slug}/context/brand.md`.
8. Append no `kpi-ledger.md` row at draft stage. State that the row belongs to a later run, once a published thumbnail's click rate can be measured against a baseline, and name the metric to measure.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Content/{slug}-{date}/data/thumbnail-concept.md` (Solo/Team) or `Clients/{slug}/work/{slug}/data/thumbnail-concept.md` (Agency): the 3 variants, chosen concept, and either the designer brief or the generated image path.
- If generated: the image file in the matching `final/` folder (for example `final/thumbnail-a.png`), plus an audit line in `_system/audit/` for the connector call.
- No `kpi-ledger.md` row at draft stage. Append a row to `Memory/kpi-ledger.md` only later, when a published thumbnail's click rate is measured against a baseline.

## Guardrails
- Draft only. Never publish, upload, or set the thumbnail on any platform.
- Never invent a metric, quote, or claim for the thumbnail text. If the text states a number, cite its source in the concept file.
- Use only the brand color and type from `Company/brand.md` (Agency: the client's). No stock faces of real people without a provided, cleared photo path.
- Credentials for any image connector live in a secret manager, never in the vault. If no connector is active, output a brief and say so plainly.
- Agency firewall: read only the active client, never a sibling.
- **CLAIMS AT SOURCE SIZE.** No hook, title, thumbnail line, or spoken line claims more than its source holds. Step 5 checks each one before it is kept.

## References
- `Company/brand.md`, `Library/styles/brand-voice.md`
- `_system/connectors.md`, `_system/audit/`
