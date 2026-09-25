---
name: youtube-packaging
description: Package a video for the click with title options, a thumbnail concept, and a description, tied to a click-through metric, when you say /youtube-packaging, package this video, write a YouTube title, or design a thumbnail concept
---

# YouTube Packaging

Turn a finished or planned video into a package built for the click. Title options, one thumbnail concept, and a description, all pointed at a click-through metric. Draft only.

## When to use
- A video is scripted, edited, or planned and needs a title, thumbnail, and description before publish.
- An older video underperforms on click-through rate and you want a repackage to test.
- You are batching packaging for several videos and want each one tied to a measurable click target.
- NOT for a large set of title-only options to A/B (use `/title-generation`); this packages one chosen video end to end.

## Inputs
- Topic, working title, and the core promise of the video (the one thing a viewer gets).
- Target viewer, from `Company/icp.md`.
- Brand voice, from `Library/styles/brand-voice.md` (agency: the active client's voice).
- The channel's recent click-through rate, if known, for a baseline. Solo/Team: `Memory/kpi-ledger.md`. Agency: `Clients/{slug}/goals.md` or the client brief.
- Optional: thumbnail face or product shot as a provided file, plus any series naming rules.

## Process
1. Read the inputs above. If the channel has a recent click-through rate, record it as the baseline. If not, mark the baseline `unknown` and proceed.
2. Name the promise in one sentence. Every title and the thumbnail must point at this one promise, not three.
3. Draft 6 to 10 title options across distinct angles (curiosity gap, number or result, contrarian take, question, plain how-to). Keep each under 60 characters so it survives truncation. No clickbait the video cannot pay off.
4. Score each title 1 to 5 on promise match, specificity, and scroll-stopping pull. Mark the top pick and one backup for an A/B test. Before you keep any title, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read, such as an issue's structure, an email's text, or a video's length; name what is missing instead. Score promise match against that source, not against the working title.
5. Write one thumbnail concept as a brief: focal subject, 3 to 5 words of overlay text, foreground and background split, color contrast, facial expression or product framing, and what to cut so it reads at phone size. Note that title and thumbnail must not repeat the same words. The overlay text passes the same source check as the titles in step 4.
6. Write the description: first 2 lines carry the hook and the promise (visible before the fold), then a 2 to 4 sentence summary, then chapters or key points, then 1 call to action, then links. Fold in target search terms naturally, no keyword stuffing. The call to action names an offer from `Company/offers.md` (Agency: the client's offers) by its real name, or the brief's own call to action; never an offer, price, lead magnet, or freebie the vault does not hold. A link you do not have is named as missing in the reply, not left as a bracketed slot in the draft.
7. Set the click target. State the current click-through rate as the baseline and the target lift you expect (for example, 4.0% to 5.0%). If the baseline is `unknown`, set a target range to confirm after launch.
8. Write the deliverable to the draft path below. Append one ledger row recording the click-through baseline and target. Do not publish, upload, or schedule anything.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Solo/Team: `Content/{slug}-{date}/final/youtube-package.md` with title options and scores, the thumbnail brief, the description, and the click target. Working notes in `Content/{slug}-{date}/data/`.
- Agency: `Clients/{slug}/work/{project-slug}/final/youtube-package.md`, set `confidential: true` in frontmatter.
- Ledger row appended to `Memory/kpi-ledger.md` (agency: `Clients/{slug}/goals.md`):
  `| {date} | youtube-ctr | {baseline or unknown} | {baseline or unknown} | {target} | {channel or video id} | inferred | packaging draft, pre-launch |`

## Guardrails
- Draft only. Never publish, upload, schedule, or send.
- Voice comes from `Library/styles/brand-voice.md` (agency: the active client's voice).
- Agency firewall: read and write the active client only, never a sibling client. Client outputs carry `confidential: true`.
- Provenance: cite the source for any baseline rate. Never invent metrics or view counts. When a metric moves post-launch, append a new ledger row, never edit a prior one.
- A thumbnail face, product shot, or rendering tool is an optional connector registered in `_system/connectors.md`. Default to a provided file or a precise written brief. Credentials never live in the vault.
- **CLAIMS AT SOURCE SIZE.** No hook, title, thumbnail line, or spoken line claims more than its source holds. Step 4 checks each one before it is kept.

## References
- `Company/icp.md`, `Library/styles/brand-voice.md`, `Memory/kpi-ledger.md`, `_system/connectors.md`
