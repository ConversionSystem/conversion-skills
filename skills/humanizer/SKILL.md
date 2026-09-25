---
name: humanizer
description: Rewrite machine-sounding text into the business's own voice from Library/styles/brand-voice.md, cut the AI tells, keep every fact, and return a draft. Run /humanizer.
---

# Humanizer

Take text that reads like a machine wrote it and rewrite it in the business's voice. Cut the tells, keep the facts, ship a draft.

## When to use
- A draft sounds generic, padded, or stiff and you want it to sound like the business.
- You pasted output from another tool and need it to match the house voice.
- Copy is heading outbound or to publish and must pass the brand rules first.
- Triggers: "humanize this", "make this sound like us", "rewrite in our voice", "de-AI this copy", "cut the AI tells".

## Inputs
- The text to rewrite (pasted in, or a path to a file under Inbox/, Content/, or Projects/).
- Library/styles/brand-voice.md, the voice source. If it is missing, say so and rewrite to the brand rules in CLAUDE.md only.
- Optional: the audience and the channel (email, page, post), so word choice and length fit.

## Process
1. Read Library/styles/brand-voice.md. Note the voice rules, the words the business uses, the words it bans, sentence length, and reading level.
2. Read CLAUDE.md and _system/rules for the hard brand rules, no em-dashes, no blocklist words, numbers not adjectives, verbs not nouns.
3. Read the input text. Mark the facts, the numbers, the claims, and the calls to action. These stay.
4. Mark the tells: padding, hedging, throat-clearing intros, stock transitions, repeated sentence shapes, vague adjectives, passive voice, words on the blocklist, em-dashes.
5. Rewrite. Keep every fact and number from step 3. Cut every tell from step 4. Match the voice from step 1. Replace each banned word with a plain one. Replace em-dashes with commas, periods, parentheses, or the middot. Then check each claim in the rewrite against the source it rests on, the draft. A claim keeps its size: "many" stays "many", and one client stays one client. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A sentence you add to fix the voice carries no claim the draft did not make, and nothing is stated about an asset you have not read. If the voice needs a claim changed, flag it instead.
6. Check sources. If the original cited a metric, keep the citation. Never invent a number to fill a gap.
7. Self-check the rewrite against the brand rules: scan for em-dashes, scan for each blocklist word, confirm the facts survived. Fix any miss before you return it.
8. Return the rewrite as a draft. Do not send it and do not publish it. If the input came from a file, write the rewrite next to it as a new draft and leave the original alone.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- The rewritten text, returned in chat as a draft.
- If the input was a file, a sibling draft written to the same folder, named `{original}-humanized.md` (for example Content/launch-2026-06-18/post-humanized.md). The original file is untouched.
- A short change list under the rewrite: tells cut, words swapped, facts kept.
- No ledger row. This skill does not touch Memory/kpi-ledger.md.

## Guardrails
- DRAFT-ONLY. Outbound and published copy stays a draft until a person approves it.
- VOICE comes from Library/styles/brand-voice.md, not from invention.
- PROVENANCE: keep every cited source, never add a metric that was not in the input.
- Zero em-dashes. Zero blocklist words. Run the self-check in step 7 every time.
- **CLAIMS AT SOURCE SIZE.** No claim in the rewrite is bigger than the draft's, and a sentence added for voice adds no claim. Step 5 checks each one before it is kept.
- Keep the facts. If a rewrite would change a claim or a number, stop and flag it instead.
- FIREWALL: if the text belongs to a client, work only inside that client's folder and only when it is the active client.

## References
- Library/styles/brand-voice.md
- CLAUDE.md
- _system/rules
