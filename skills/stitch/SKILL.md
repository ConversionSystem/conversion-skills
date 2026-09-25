---
name: stitch
description: Assemble a full page from sections and components in the right order with consistent transitions and a system that holds them together, run it when you say /stitch, stitch the page, assemble the page, or put the sections together
---

# Stitch

Take a pile of approved sections and components and assemble them into one coherent page: the order they appear, the transitions between them, and the shared system (spacing, type, color, motion) that makes them read as one thing instead of a stack of parts.

## When to use

- You have individual sections drafted (hero, proof, offer, FAQ, close) and need them combined into a single page.
- A page reads like disconnected blocks: spacing jumps, headings change size for no reason, buttons look different section to section.
- You are moving from a section library to a finished layout and want the order and rhythm decided once, on purpose.
- You want a repeatable page skeleton you can reuse across offers without redrawing every block.

## Inputs

- The sections to assemble, as files in `Projects/{slug}/data/sections/` or pasted in line.
- `Company/brand.md` for type scale, color tokens, and spacing rules.
- `Library/styles/brand-voice.md` for headline and microcopy voice.
- `Company/offers.md` for the offer this page sells, so the order serves one ask.
- Optional: an existing page in `Projects/{slug}/final/` to match or extend.

## Process

1. Read `Company/brand.md` and `Library/styles/brand-voice.md`. Pull the type scale, the spacing unit, the color tokens, and the motion rules into a short system block you will apply to every section.
2. List the sections you were given. Tag each one by job: open, prove, explain, ask, reassure, close.
3. Decide the order. One page, one ask. Lead with the open, build proof before the ask, place objection handling right before the close. Write the order as a numbered outline before you assemble anything.
4. Set the spacing rhythm. Pick one vertical spacing unit from the brand file and apply it between every section so the gaps are even. Note where a larger gap signals a new movement.
5. Normalize the shared elements. Make headings follow one type scale, buttons share one style and label voice, and links share one color. Resolve any section that fought the system.
6. Define the transitions. For each seam between sections, state how the reader moves: a connecting line of copy, a shift in background, a repeated visual marker. No hard cuts that drop the reader.
7. Assemble the full page in order, section by section, with the system applied and the transitions written in.
8. Walk the page top to bottom once as a reader. Mark any spot where the rhythm breaks, a style drifts, or the next section does not follow. Fix each, then walk it again. Before you keep any claim on the page, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read, such as an issue's structure, an email's text, or a video's length; name what is missing instead. A claim a section carries with no source is held out of the page, or marked for a source, and flagged back to the section that owns it: stitching it in as written publishes it.
9. Write the assembled page and an assembly map to `Projects/{slug}/final/`. Keep it a draft.
10. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs

- `Projects/{slug}/final/page.md` · the full assembled page, in order, marked DRAFT.
- `Projects/{slug}/final/assembly-map.md` · the section order, the job tag per section, the spacing unit, and the transition note for each seam.
- `Projects/{slug}/data/system-block.md` · the type scale, color tokens, spacing unit, and motion rules applied, so a re-run reuses the same system.

## Guardrails

- DRAFT-ONLY. The page is outbound, so it ships as a draft for a human to approve before it goes live.
- VOICE from `Library/styles/brand-voice.md`. Headlines and microcopy follow it, no exceptions added during assembly.
- One page, one ask. If the sections push two different asks, stop and flag it rather than stitching a page that splits attention.
- PROVENANCE. Every metric or claim inside a section keeps its source. Do not invent proof to fill a gap in the order.
- Do not rewrite a section's substance during assembly. Stitch adjusts order, spacing, transitions, and shared style only. Content changes go back to the section that owns them.
- Write only inside `Projects/{slug}/`. Read brand and voice files, never edit them here.
- **CLAIMS AT SOURCE SIZE.** No claim on the page is bigger than its source, and a claim with none is not stitched in as fact. Step 8 checks each one before it is kept.

## References

- `Company/brand.md`
- `Library/styles/brand-voice.md`
- `Company/offers.md`
