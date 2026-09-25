---
name: sop-create
description: Turn a described or observed process into a reusable runnable SOP saved under Operations/sops/ when you say /sop-create, create an SOP, document this process, write a standard operating procedure, or turn this workflow into an SOP
---

# SOP Create

Capture a process once and turn it into a clear, runnable SOP that someone new can follow without you in the room.

## When to use
- You just did something repeatable (onboarding a client, publishing a post, sending a report) and want it written down once.
- A teammate keeps asking how to do the same task and you want a single canonical answer.
- You are observing or describing a process out loud and want it captured as a procedure, not buried in chat.
- You want to surface which steps are ripe for automation before you scale the process.

## Inputs
- A described or observed process: paste a transcript, a chat log, a recording summary, or just talk through the steps.
- Optional source material: an existing checklist, email thread, a `Daily/YYYY-MM-DD.md` entry where the process happened, or a captured process at `Operations/processes/{slug}.md` (the handoff from process-interviewer).
- The owner of the process (a person, or a `Team/{person}/` if Team or Agency).
- The trigger that should start this SOP (an event, a schedule, or a request).
- The folder this SOP belongs to (which department or workflow it serves).

## Process
1. Gather the raw process. If a transcript, chat log, or file path is provided, read it. Otherwise interview the user: ask for the trigger, the step-by-step actions in order, the tools or files touched, the decision points, and the final output plus where it gets filed. Stop and ask when a step is vague rather than guessing.
2. Pick a slug. Derive a short kebab-case name from the process (for example `client-kickoff`, `weekly-report-send`, `blog-post-publish`). Confirm it does not collide with an existing file in `Operations/sops/`.
3. Normalize the steps. Rewrite the raw process into discrete, ordered, imperative steps. Each step is one concrete action. Name exact file paths (canonical homes like `Pipeline/deals.md`, `Clients/{slug}/`, `Content/{slug}-{date}/final/`) and exact tools or connectors. Remove ambiguity; a new hire should be able to follow it cold.
4. Mark automation candidates. For each step, judge whether it is a good fit for an Operator routine (repetitive, rule-based, runs on a schedule) or a connector (touches an external system). Flag those steps inline with `automation: operator` or `automation: connector` and a one-line reason. Do not build the automation here; just flag it.
5. Identify the output and its filed home. State exactly what the SOP produces and the canonical path it is written to. If the SOP produces a metric, note that it should be logged to `Memory/kpi-ledger.md` via the ledger's append-only flow.
6. Write the SOP file to `Operations/sops/{slug}.md` using the template in Outputs. Apply universal frontmatter. Set `generated: false` (a human owns and maintains this SOP).
7. Cross-link it. Add a one-line link to the new SOP from the most relevant folder router (the owning department's `CLAUDE.md` or `README.md`, or `Operations/CLAUDE.md`). If no router exists, note the gap in `Inbox/` rather than guessing.
8. Review for runnability. Re-read the SOP as if you were new. Confirm every step has an actor, an action, and a destination. Fix gaps or escalate open questions to the contact in `_system/config.md`.
9. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Operations/sops/{slug}.md` · the SOP, with frontmatter and this body structure:
  - `# {SOP display name}`
  - `**Trigger:**` one line · the event, schedule, or request that starts it.
  - `**Owner:**` the responsible person or `Team/{person}/`.
  - `## Inputs` · files, data, and tools needed before starting.
  - `## Steps` · numbered, imperative, each with exact paths and tools; automation candidates flagged inline.
  - `## Output` · what it produces and the exact canonical path it is filed to.
  - Frontmatter keys: `type: sop` · `status` · `owner` · `date` · `reviewed` · `tags` (>=2) · `confidential` · `source` · `generated: false`.
- A one-line cross-link added to the owning folder's `CLAUDE.md` or `README.md` pointing at the new SOP.
- If the SOP emits a metric: a note in its `## Output` that the metric is appended to `Memory/kpi-ledger.md` (append-only; never edit prior rows).
- If no suitable router exists for the cross-link: a short note dropped in `Inbox/` flagging the missing link.

## Guardrails
- Never autonomously execute the process you are documenting · this skill writes the SOP, it does not run it.
- Steps that send, publish, delete, contact clients, change pricing, or edit permissions must be written with a human-approval gate; outbound artifacts are drafted at `status: draft` and escalated to the contact in `_system/config.md`.
- Agency firewall: when documenting a client process, never read sibling `Clients/{slug}/` folders; keep the SOP inside the owning client's scope or in `Operations/sops/` with no cross-client detail.
- Route facts to canonical homes; do not duplicate company or client facts into the SOP · link to them.
- Use kebab-case slugs and ISO dates. Keep the SOP under the 150-line context budget.
- Flag automation candidates only; do not create Operator routines or connectors from this skill.

## References
- `Library/templates/` for an existing SOP template, if present.
- `_system/config.md` for the escalation contact and approval gates.
- `Memory/kpi-ledger.md` for the append-only metric logging flow.
