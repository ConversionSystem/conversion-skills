---
name: prompt-master
description: Write or sharpen a reusable prompt for any task with role, context, constraints, output shape, and a test case, saved to your library. Use when you say /prompt-master, write me a prompt, improve this prompt, or make a reusable prompt.
---

# Prompt Master
Turn a fuzzy ask into a tight, reusable prompt: role, context, constraints, output shape, and a worked test case. Saves to Library/prompts/ so you run it again instead of rewriting it.

## When to use
- You keep retyping the same request and want one prompt you trust.
- A prompt you have is vague, drifts, or returns the wrong shape.
- You are handing a repeatable task to a teammate or to a scheduled run.

## Inputs
- The task in one sentence (what good output looks like).
- Optional: a draft prompt to improve.
- Optional: 1 or 2 real examples of the input and the ideal output.
- Voice reference: Library/styles/brand-voice.md.
- Context, if the prompt should know your business: Company/profile.md, Company/offers.md, Company/icp.md.

## Process
1. Read Library/styles/brand-voice.md so the prompt and its outputs match house voice.
2. Restate the task in one sentence. If the goal is unclear, ask one question, then proceed.
3. If improving an existing prompt, read it and name 3 concrete weaknesses (vague role, missing context, no output shape, no failure handling).
4. Draft the prompt in five blocks, in this order:
   - Role: who the model is and the bar it holds.
   - Context: the facts it needs, plus which vault files to pull from at run time.
   - Task: the exact job, as a numbered set of steps when order matters.
   - Constraints: length, voice, what to avoid, what to never invent, when to ask before guessing.
   - Output shape: the literal format (headings, fields, table columns, or a fenced example block).
5. Write one test case: a sample input and the exact ideal output it should produce. This is the prompt's spec.
6. Add a one-line "fails if" note: the single mistake that means the prompt is wrong (wrong format, invented numbers, off voice).
7. Slugify the task name. Save to Library/prompts/{slug}.md with the prompt, the test case, and a short "how to run" line.
8. If a near-identical slug exists, read it, fold in the improvement, and keep one file rather than two.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Library/prompts/{slug}.md, holding: the five-block prompt, one test case (input plus ideal output), a "fails if" line, and a one-line run note.
- If you revised an existing prompt, the same path, updated in place, with a dated one-line changelog at the bottom.

## Guardrails
- DRAFT-ONLY. This writes a prompt to your library, it does not send or publish anything.
- VOICE comes from Library/styles/brand-voice.md. No em-dashes, no filler.
- PROVENANCE. Prompts that touch metrics must instruct the model to cite the source and never invent a number.
- The prompt names the vault files to read at run time rather than baking in stale facts.
- Keep one prompt per task. Merge duplicates, do not fork them.

## References
- Library/styles/brand-voice.md
- Company/profile.md, Company/offers.md, Company/icp.md
