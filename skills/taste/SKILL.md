---
name: taste
description: Critiques a UI or page against design principles, scores hierarchy spacing contrast type and rhythm, and lists the specific fixes that raise it. Triggers on /taste, "taste check", "critique this design", "score this page", "is this UI any good", "what would make this look better".
---

# Taste

Score a UI or page against five design principles, then hand back the exact changes that move each score up. Draft only, written to Projects/.

## When to use
- You have a screenshot, a live URL, or a built page in Projects/{slug}/ and want an honest read on how it looks.
- A draft from another skill (a landing page, an email, a one-pager) needs a design pass before it ships.
- You are choosing between two layouts and want a scored comparison, not a vibe.
- A page converts poorly and you suspect the look is the leak, not the copy.
- NOT for a full rebuild direction (use `/redesign`); this scores the current design and names the fixes.

## Inputs
- The artifact to critique: a screenshot path, an image, a URL, or a file in Projects/{slug}/.
- Optional: the page goal in one line (what the visitor should do next), so scoring weights the right things.
- Brand voice and visual rules from Library/styles/brand-voice.md and Company/brand.md, when they exist.
- Optional: a second variant to compare against.

## Process
1. Restate the goal of the page in one sentence. If none was given, infer it from the content and note the assumption.
2. Capture the artifact. For a file or a provided screenshot, read it directly. For a live URL, use a registered browser connector from `_system/connectors.md` to capture desktop and mobile screenshots; if none is registered, ask the user to paste a screenshot and say so. Save reference shots to Projects/{slug}/data/.
3. Score each of the five principles 0 to 10, with a one-line reason per score:
   - Hierarchy: does the eye land on the most important thing first, then move in the intended order.
   - Spacing: is whitespace used to group and separate, or is everything cramped or floating.
   - Contrast: do foreground and background, active and inactive, primary and secondary read clearly. Check text legibility against WCAG AA as a floor.
   - Type: is the typographic scale consistent, are line lengths 45 to 90 characters, is line height comfortable, are there too many fonts or weights.
   - Rhythm: do margins, gaps, and component sizes follow a repeating scale, or do values look hand-picked and uneven.
4. Compute the overall score as the mean of the five, rounded to one decimal. Flag any principle under 6 as a blocker.
5. For every score under 9, write a specific fix: the element, the current value, the proposed value, and the principle it lifts. No vague advice. "Raise the H1 to 48px and drop the subhead to 18px to restore hierarchy", not "improve the hierarchy".
6. Rank the fixes by points gained per minute of effort, so the cheapest wins come first.
7. If a second variant was given, repeat steps 3 to 5 for it and add a short verdict on which wins and why.
8. Write the critique to Projects/{slug}/final/taste-{date}.md as a draft. Append one row to Memory/kpi-ledger.md recording the overall score so re-runs chart the trend.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Projects/{slug}/final/taste-{date}.md, a draft holding: goal, the five scores with reasons, overall score, blockers, the ranked fix list, and the variant verdict if any.
- Reference screenshots in Projects/{slug}/data/.
- One appended row in Memory/kpi-ledger.md: | {date} | taste-score | {prior score, or unknown} | {overall} | 9.0 | taste skill | inferred | {slug}, {one-line note} |.

## Guardrails
- Draft only. Nothing here is published or pushed live. The fixes are recommendations, not edits to the source.
- Score against the stated goal, not personal preference. If the goal is unknown, say so rather than guess silently.
- Cite what you measured. Contrast ratios, pixel values, and character counts come from the artifact, never invented.
- Use brand rules from Library/styles/brand-voice.md when they exist. Brand consistency beats novelty.
- kpi-ledger.md is append-only. Add a row, never edit a prior one.
- Firewall: for a client artifact, read and write only inside the active Clients/{slug}/ tree.

## References
- Library/styles/brand-voice.md
- Company/brand.md
- Memory/kpi-ledger.md
- a registered browser connector from `_system/connectors.md` (optional), for capturing live pages
