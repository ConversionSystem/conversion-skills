---
name: sms-campaign
description: Draft an SMS broadcast or a short reactivation series to a consented list with the consent basis and channel eligibility checked first, opt-out and sender identification built into every message, and quiet hours respected, triggered by /sms-campaign, SMS campaign, text blast, reactivate the SMS list, or text message marketing
---

# SMS Campaign

Draft the messages for one SMS send or a short reactivation series: segment from the vault, check that this business may lawfully text this list on this channel, then write messages that carry sender identification, one action, and an opt-out, inside the brand voice and the compliance rules. Draft only. A human sends from their own platform.

## When to use
- An owned list exists and has value sitting in it: a dormant subscriber base, a promotion, a drop, a location reopening, an appointment or pickup reminder set.
- Paid channels are constrained or prohibited for this category, so owned audiences carry the acquisition and retention load.
- A list has gone unmessaged for months and needs reactivating without burning it.
- NOT for email drips or nurture flows (use `/email-sequence`), a one-to-one hand-tuned message to a named prospect (use `/email-personalize`), or a public post (use `/social-post`). This writes to a consented phone list, which is the most regulated channel in the toolkit.

## Inputs
- `Company/constraints.md` (Agency: the active client's `Clients/{slug}/context/constraints.md`) · prohibited and restricted channels, prohibited claims, required disclosures, the approval gate. Load-bearing here: SMS is frequently a *restricted* channel rather than an available one, and this file is where that is recorded.
- The consent record for every segment to be messaged: how consent was captured, when, what it covered, and where the record lives. A pointer to a real system counts; a recollection does not.
- The messaging platform and whether the brand is registered for application-to-person messaging on it, plus that provider's acceptable-use position on this category.
- `Company/offers.md`, `Company/icp.md`, `Library/styles/brand-voice.md` (Agency: the client's `context/` equivalents) · what is being offered, to whom, in what voice.
- Segment data: last purchase or visit date, frequency, location, and list size per segment. From the vault where it lives there, or an export the owner supplies.
- `Memory/kpi-ledger.md` (Solo/Team) or `Clients/{slug}/goals.md` (Agency) · prior list-size, opt-out, and redemption baselines.
- `_system/rules.md` · routing, frontmatter, Solo/Team vs Agency conventions.

## Process

### Phase 1 · THE TWO GATES (before drafting a single message)
1. **Constraints gate.** Read `constraints.md`. If SMS is listed as a prohibited channel, refuse by name with the reason and stop; propose no workaround and no substitute channel dressed as SMS. If it is listed as restricted, carry every stated condition into the rest of this run. If the file does not exist, say so and stop before drafting: for a regulated category, drafting messages with no claim rules is the failure the file exists to prevent.
2. **Consent gate.** For each segment, establish the consent basis: what the person agreed to receive, when, and where that record is retrievable. **No documented consent basis means no draft for that segment.** Say so plainly and offer the compliant route instead: draft only for the subset with records, or draft a consent-collection flow for point of sale and the website so a lawful list exists next quarter. Never characterize a purchase, a loyalty signup, or a wifi capture as marketing consent on the user's behalf; report what the record says and let the owner and their counsel decide.
3. **Channel-eligibility gate.** Confirm the business can actually send on the intended platform: is the brand registered for A2P messaging, and does the provider's acceptable-use policy accept this category. For cannabis, firearms, alcohol, tobacco, and adult categories this is commonly where the channel is refused, by the carrier or the provider rather than by law, and finding out after the copy is written wastes the work. State this as a check the owner must confirm with their provider. Never assert that a carrier or provider will accept a category; that is their decision and it changes.
4. **Record the gate results in the deliverable.** Which gates passed, which conditions apply, what the owner still has to confirm. A run that stops at a gate is a complete and useful output, not a failure: it names the one thing standing between the business and a lawful send.

### Phase 2 · SEGMENT AND STAGE
5. Build the segments from real data: recency, frequency, location, and whatever the offer keys on. Record the size of each segment and its source. Never estimate a list size.
6. **Dormancy staging.** If a list has not been messaged in months, do not send to all of it at once. A cold list produces an opt-out and complaint spike, which is both a compliance signal and the fastest way to get filtered. Stage the send smallest-and-warmest first, name the stages and their sizes, and state the opt-out rate at which the owner should stop and reassess rather than continue.
7. Set frequency and quiet hours from `constraints.md` and the platform's rules. Messages carry a send window, never just a date.

### Phase 3 · DRAFT
8. **Message anatomy.** Every message carries: who it is from (sender identification), one offer or one piece of information, exactly one action, and opt-out instructions. The first message in any series or reactivation carries the opt-out explicitly; later messages follow the platform and the rules in `constraints.md`.
9. **Write to the segment budget.** Record the character count and segment count for every message. A plain-text message is a single segment up to about 160 characters; emoji and other non-basic characters switch the encoding and cut that to roughly 70, silently doubling or tripling the cost of a large send. Flag any message that crosses a segment boundary and offer a shorter alternative, so the owner chooses the cost rather than discovering it.
10. **Compliance pass.** Check every draft against `constraints.md`: no prohibited claim, every required disclosure present, age or eligibility gating where the rules demand it, and the named approver attached to every message. For a regulated category, a claim that would be fine in a general-market text is the one that draws the enforcement.
11. **Voice pass.** Brand voice from `Library/styles/brand-voice.md`, minus the length. SMS has no room for a warm-up line; the first six words carry the message.

### Phase 4 · WRITE AND HAND OFF
12. Write the deliverable. Solo/Team: `Content/sms-{campaign-slug}-{YYYY-MM-DD}/`. Agency: `Clients/{slug}/work/sms-{campaign-slug}-{YYYY-MM-DD}/` with `confidential: true`. Write `brief.md` (segments, sizes, gate results, conditions, approver), `final/messages.md` (every message with its character and segment count, send window, and stage), and `data/segments.md` (segment definitions and their sources). All `status:draft`.
13. Append the ledger: `sms-list-size` per segment at minimum, and where prior sends supply them, `sms-opt-out-rate` and the campaign's redemption metric, each with source and confidence (`reported` for platform figures, `confirmed` only for an owner export). Never invent a rate.
14. Confirm and hand off: gate results first, then segment sizes, stages, message count, and the deliverable path. State plainly what the human must do: confirm provider eligibility, obtain approval, send from their own platform, and watch the opt-out rate against the threshold set in step 6.
15. Close the signals loop before you hand anything back. If a required input was missing or stale, or two sources contradicted each other, append one row to `Memory/signals.md` (Agency: the active client's `Clients/{slug}/signals.md`) naming the input, what was wrong with it, and the source you proceeded on. Then say so in the output. Narrating the gap without appending the row is the failure this step exists to prevent: append first, then describe. If every input was present and fresh and no two sources disagreed, append no row and say that instead. A signal is only for an input this skill's own Inputs or steps require that is missing or stale, or for two sources that disagree on the same fact, which includes two of the client's own context files disagreeing with each other. A rule break this skill resolves in its own steps is a finding for the output, not a signal, and something the contract never asks for is not a gap. Check the premise against the files before you append: the queue is append-only, so a false row can never be withdrawn.
16. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Content/sms-{campaign-slug}-{date}/brief.md`, `final/messages.md`, `data/segments.md`. Agency: the same tree under `Clients/{slug}/work/`, `confidential: true`. All `status:draft`.
- Ledger rows (append-only, exact columns `| date | metric | baseline | current | target | source | confidence | note |`): `sms-list-size`, and where available `sms-opt-out-rate` and the redemption metric.
- A gate report: which of the three gates passed, the conditions carried, and what the owner must confirm before sending.

## Guardrails
- DRAFT-ONLY, and this one is absolute: never send a message, never connect to a messaging platform, never upload or export a list, never trigger a test send. Every message is a draft a named human sends from their own account.
- CONSENT OR NO DRAFT: a segment with no documented consent basis gets no messages written for it. Say why, and offer the consent-collection route instead. This is a stop, not a warning.
- CONSTRAINTS FIRST: read `constraints.md` before drafting. A prohibited channel is refused by name with its reason. A restricted channel carries every condition into the drafts. No file means stop and say so.
- NEVER ASSERT THE LAW OR A CARRIER'S DECISION: this skill names the checks and who must make them, and points at the owner's counsel and their provider. It does not rule on consent validity, category eligibility, or what a regulator will accept, and it never tells a user that a send is legal.
- NO INVENTED NUMBERS: list sizes, opt-out rates, and redemption rates come from a named source or are marked absent. An estimated list size is how a send becomes a bill nobody approved.
- COST IS A COMPLIANCE-ADJACENT FACT: every message carries its character and segment count, because a silent encoding change multiplies the cost of a large send.
- FIREWALL (Agency): the active client's `Clients/{slug}/` only, never a sibling; client outputs `confidential: true`.
- SIGNAL, DO NOT PATCH · when a required input is missing or stale, or two sources contradict, append one row to the signals queue (`Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work), proceed on the freshest source, and say so in the output.

## Red flags
- Drafting messages for a segment whose consent basis is "they bought from us" or "they gave us their number", with no record named. That is the assumption this skill exists to stop.
- Treating SMS as automatically available because the paid platforms banned the category. Owned does not mean unrestricted; the provider and the carrier have their own answer, and for several categories it is no.
- Telling the user a send is compliant, lawful, or approved. The skill produces drafts and names checks; approval belongs to their counsel, their provider, and their named approver.
- Blasting a dormant list in one send because the whole list is the whole opportunity. The opt-out spike is the opportunity ending.
- A list size, opt-out rate, or redemption figure with no source, or rounded from memory.
- A message with no opt-out, no sender identification, or two calls to action competing for one thumb.
- Emoji added for warmth on a large send without noting that it changes the encoding and the per-message cost.

## Verification
- [ ] All three gates recorded in the brief: constraints read, consent basis named per segment with where the record lives, channel eligibility flagged as an owner confirmation.
- [ ] Zero messages drafted for any segment without a documented consent basis.
- [ ] Every message carries sender identification, exactly one action, and the opt-out where the rules and the first-message rule require it.
- [ ] Every message shows its character count and segment count; anything crossing a boundary has a shorter alternative offered.
- [ ] Every draft checked against `constraints.md`: no prohibited claims, required disclosures present, named approver attached.
- [ ] Dormant lists are staged, with the stages sized and an opt-out threshold stated at which the owner stops.
- [ ] Every list size and rate traces to a named source; nothing estimated.
- [ ] Ledger rows appended with source and honest confidence; no prior row edited.
- [ ] Nothing sent, connected, uploaded, or tested. Deliverable is `status:draft`; the firewall held on Agency runs.

## Rationalizations
| Rationalization | Reality |
|---|---|
| "They are customers, so of course we can text them." | A purchase is a purchase. Marketing consent is a separate record, and the whole exposure of this channel sits on that distinction. Name the record or draft nothing for that segment. |
| "Google and Meta ban them, so SMS is the free channel." | Owned is not unrestricted. Carriers and messaging providers keep their own restricted-category lists, and several categories are refused there too. Check eligibility before writing copy, not after. |
| "It is a dormant list, so send to everyone and see what sticks." | What sticks is the opt-out rate and the filtering that follows it. Stage it, smallest and warmest first, and set the number at which the owner stops. |
| "The list is roughly four thousand people." | Roughly is a bill. Get the real number and its source, or record that the number is unavailable. |
| "One emoji makes it feel human." | It also switches the encoding and can cut the per-segment budget by more than half, which on a four thousand person send is real money. Fine to use, not fine to hide. |
| "I will just confirm it is compliant so they can send tonight." | This skill never rules on compliance. It names the checks and the people who own them. Saying the words costs the client their protection and you your standing. |

## References
- `Company/constraints.md` (Agency: `Clients/{slug}/context/constraints.md`) · prohibited and restricted channels, claims, disclosures, approval gate.
- `Company/offers.md`, `Company/icp.md`, `Library/styles/brand-voice.md` (Agency: the client's `context/` equivalents).
- `Memory/kpi-ledger.md` / `Clients/{slug}/goals.md` (append-only ledger).
- `Memory/signals.md` / `Clients/{slug}/signals.md` (the signals queue).
- Sibling skills: `/email-sequence` (multi-touch email), `/email-personalize` (one message to one named person), `/local-visibility` (the listings surfaces), `/copy-optimize` (sharpen a message that already passes the gates).
