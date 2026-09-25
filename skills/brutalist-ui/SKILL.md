---
name: brutalist-ui
description: Draft a brutalist UI design spec with raw structure, monospace and heavy type, hard edges, high contrast, and a sample layout, triggered by /brutalist-ui, "brutalist UI", "brutalist design", "raw UI spec", or "industrial layout"
---

# Brutalist UI

Draft a brutalist interface spec: raw structure, monospace plus heavy sans type, hard 90-degree edges, high contrast, and one worked sample layout. Written to Projects/ as a draft.

## When to use
- You want a landing page, dashboard, or microsite that reads as raw, mechanical, and high-density.
- You need a design source of truth before anyone writes HTML or CSS.
- A client brief asks for an industrial, terminal, or print-blueprint look.
- You want to set tokens (type, color, grid, borders) once and reuse them across a build.

## Inputs
- Surface: page type and one-line purpose (landing, dashboard, doc index).
- Mode: pick ONE. `print` (light substrate, heavy sans) or `terminal` (dark substrate, monospace). Never mix both in one interface.
- Brand pull from `Company/brand.md` and voice from `Library/styles/brand-voice.md`.
- Optional: copy blocks, target viewport widths, any fixed content the layout must hold.

## Process
1. Read `Company/brand.md` and `Library/styles/brand-voice.md`. If either is missing, note it and proceed with defaults.
2. Confirm the mode. `print` = unbleached-stock substrate (#ECE6D8), soot-black text (#15130F), one flare-red accent (#DA2818). `terminal` = dead-glass substrate (#0B0C0B, never pure black), grey-green phosphor text (#CDD6C8), the same single flare-red accent. The red is 4.01:1 on dead-glass and 3.93:1 on stock, under the 4.5:1 WCAG AA bar for normal text, so red text appears only at large sizes (24px and up, or 19px bold and up, where the bar is 3:1). On micro data and body text, red marks the element as a rule, bracket, block, or strike-through, and the text keeps the substrate's text colour. State every text-on-substrate ratio the spec uses.
3. Set type. Macro headers use a heavy wide grotesque (Space Grotesk 700, Archivo Expanded, or the platform's heaviest sans) at fluid scale `clamp(3.25rem, 9vw, 11rem)`, tracking -0.03em, line-height 0.92, uppercase. Micro data uses a monospace (Space Mono, DM Mono, Fragment Mono) at 11-13px, tracking 0.09em, uppercase, for all metadata, nav, IDs, and units.
4. Set structure. CSS Grid only. Hairline dividers come from a 1px grid gap over a darker parent fill, so the background shows through as the rule with no border declarations. Explicit borders are 1px or 2px solid. Border-radius is exactly 0 everywhere. Full-width rules segregate zones.
5. Set markers. Frame data with ASCII brackets (`[ STATUS ]`), a consistent arrow or section glyph (`»`, `§`), registration ticks as small geometric units, and short fixed label strings (`BUILD 07`, `NODE C-12`) so the surface reads as live machinery.
6. Set texture, optional. Terminal mode may layer faint scanlines from a 2px `repeating-linear-gradient`. Either mode may add a low-alpha noise texture on the root. Keep both near-invisible. No gradients as fills, no soft shadows, no translucency.
7. Build one sample layout that uses every token: header band with oversized numeral, a 12-column grid, one dense monospace data block, one full-width rule, and a red accent on exactly one vital element.
8. Write the spec and the sample to `Projects/{slug}/` as drafts. Stamp DRAFT at the top.
9. Append one row to `Memory/kpi-ledger.md` only if a real metric exists, for example a measured load time. Use the exact columns and never edit a prior row. If the redesign has not been measured, append no row and say so.
10. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Projects/{slug}/brief.md` · mode, tokens, and rationale in plain text.
- `Projects/{slug}/final/brutalist-ui-spec.md` · the full spec: color, type, grid, components, texture rules, marked DRAFT.
- `Projects/{slug}/final/sample-layout.html` · one static reference layout that applies the tokens, marked DRAFT in a comment.
- Append one row to `Memory/kpi-ledger.md` only if a real metric exists (for example a measured load time). Columns: | date | metric | baseline | current | target | source | confidence | note |. Never edit prior rows.

## Guardrails
- DRAFT-ONLY. Nothing here ships or publishes without human review.
- Pick ONE mode and ONE substrate per surface. No mixing light and dark, no mixing print and terminal.
- Red (#DA2818) is the only accent. Use it on vital data, structural rules, or strike-throughs, nowhere else. Red text only at large sizes, because the accent fails AA at small sizes on both substrates (step 2).
- No gradients, no rounded corners, no drop shadows, no translucency. Corners stay at 90 degrees.
- Voice follows `Library/styles/brand-voice.md`. Numbers over adjectives, verbs over nouns.
- PROVENANCE: cite any metric you record. Never invent numbers for the ledger.
- Code and design files are drafts in `Projects/`. Credentials and tools stay out of the vault.

## References
- `Company/brand.md`
- `Library/styles/brand-voice.md`
- `_system/rules.md`
