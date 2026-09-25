---
name: wp-refresh
description: Refresh a decayed published post by fetching the live URL and diffing it against current company truth, newer ledger numbers, broken links, and outdated claims, then producing an updated draft and staging it as a WordPress draft revision when triggered by /wp-refresh, "refresh this post", "update an old article", "this post has gone stale", or "wp refresh"
---

# WordPress Refresh

Revive an existing published post that has decayed. Fetch the live page, diff it against current truth, and produce an updated draft of what to change plus the rewritten sections · never overwriting live automatically.

## When to use
- A published post has lost rankings, traffic, or conversions and you suspect content decay.
- Company facts, offers, pricing, or positioning have moved since the post was written.
- The post cites metrics, dates, or claims that are now stale, or links that now 404.
- Search intent for the target query has drifted and the post no longer matches it.
- You want a tracked, reviewable refresh draft before a human re-publishes.

## Inputs
- The live post URL (required). If only a slug or title is given, ask for the URL.
- `Company/profile.md`, `Company/brand.md`, `Company/offers.md`, `Company/icp.md`, `Company/strategy.md` · current truth to diff against.
- `Library/styles/brand-voice.md` + `Company/brand.md` · voice. Agency: `Clients/{slug}/context/brand.md`.
- `Memory/kpi-ledger.md` (Solo/Team) or `Clients/{slug}/goals.md` (Agency) · newer numbers that may update stale figures in the post.
- Any existing `Content/{slug}-{date}/` folder and `data/baseline.json` for this post, if one exists from a prior publish.
- `_system/connectors.md` · to learn whether a wordpress connector is enabled and configured.

## Process
1. **Resolve scope.** Confirm the live URL. Derive a kebab-case `{slug}` from the post (reuse the existing content slug if a `Content/{slug}-*/` folder already exists; otherwise create one). Set `{date}` to today (ISO). Determine profile: Solo/Team vs Agency. Agency: confirm the ACTIVE client and operate only inside `Clients/{slug}/`. Then, before anything is drafted, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A claim, term, or channel it prohibits is refused by name with its reason, never softened into something close. A restricted one carries its condition into the draft. If the file does not exist, say so and ask before drafting any public claim. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. **Fetch live.** Web-fetch the live URL. Capture the current title, headings, body, internal/external links, publish/update date, and any embedded metrics or claims. Save the captured snapshot to `Content/{slug}-{date}/data/live-fetch.md` with `source` set to the URL.
3. **Load current truth.** Read the Company context files and the ledger (or client `goals.md`). Build a short list of facts the post must now reflect: current offers, pricing, positioning, named results, product names.
4. **Diff against truth.** Produce a decay report covering: (a) outdated claims/metrics that disagree with current truth, (b) stale ledger numbers · replace only with values whose `confidence` is `confirmed` or `reported`, never `inferred`/`stale`, (c) broken or redirected links (test each external link via web fetch; flag non-200s), (d) intent drift · does the post still answer the query it targets, (e) freshness gaps · missing recent developments. Cite a source for every external fact; never invent metrics.
5. **Write the updated draft.** In the business's voice (Agency: the client's voice), write the refreshed sections · rewritten intro, updated stats with inline sources, fixed links, new/expanded sections, and a revised title/meta if intent drifted. Produce a clear change list (what to change and why) alongside the rewritten copy so a human can review the delta, not just the result. Before you keep any refreshed line, check its claim against the source it rests on. A result the source records once stays once: never every, all, most, always, or the only one. A line that says what most or many buyers do, think or need, or that compares this business with anyone else (cheaper, faster or better than an agency or a hire), is a claim too: it rests on a source in the vault or it is cut. A price the offers file states as "from" stays "from", and a figure is never rounded up into a bigger class (a $52,000 price is not six figures). A term, benefit, guarantee, timeline, service, or accounting treatment the offers file does not state is not part of the offer, and no call to action invites the reader to one: tag it `[CHECK]` for the owner or leave it out. A figure from this business's own history is stated as its own, never as a general rule. Nothing is stated about an asset you have not read; name what is missing instead.
6. **Stage the connector update (optional, human-approved).** Read `_system/connectors.md`. Only if a wordpress connector is active AND the user has explicitly approved staging THIS content, create a NEW WordPress DRAFT post holding the refreshed content · never change the published post's status or body, never edit or overwrite the live post, never push live (WordPress has no "pending revision against a live post" that leaves the published version untouched, so a separate draft is the only safe staging). If no connector is active or no approval was given, note that the refresh is file-only and a human applies it manually. Record what was staged in `_system/audit/`.
7. **Update the ledger.** If a content-performance baseline exists for this post (`Content/{slug}-{date}/data/baseline.json` or a prior ledger row), append one ledger row noting the refresh. Never edit or reorder prior rows.
8. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Content/{slug}-{date}/brief.md` · `status:draft`. The decay diagnosis and refresh scope.
- `Content/{slug}-{date}/data/live-fetch.md` · `generated:true`. Captured snapshot of the live post, `source` = live URL.
- `Content/{slug}-{date}/final/refresh.md` · `status:draft`. The change list plus the rewritten sections, in voice, with sources cited inline. Agency: written to `Clients/{slug}/...` mirror under the active client and marked `confidential:true`.
- Connector (optional, if active and human-approved): a new WordPress DRAFT post holding the refreshed content, the published post untouched; an audit note in `_system/audit/`.
- Ledger: if a content-performance baseline exists, one appended row in `Memory/kpi-ledger.md` (Solo/Team) or `Clients/{slug}/goals.md` (Agency): `| {date} | post-refresh:{slug} | {baseline} | {current} | {target} | {live URL} | {confidence} | refreshed decayed post |`.

## Guardrails
- DRAFT-ONLY: all outputs are `status:draft`. Never publish, never overwrite the live post, never change its status, never push live. A connector may create a NEW WordPress DRAFT only, and only after explicit human approval; a human then approves and publishes the refresh.
- VOICE: load `Library/styles/brand-voice.md` + `Company/brand.md` (Agency: `Clients/{slug}/context/brand.md`) before writing; match the business's voice.
- FIREWALL (Agency): operate only inside the ACTIVE client's `Clients/{slug}/` workspace; never read a sibling client; client outputs are `confidential:true`.
- PROVENANCE: cite a source for every external fact and every replaced metric. Never invent numbers. Only adopt ledger values with `confidence` of `confirmed` or `reported`.
- Every `.md` written carries the universal frontmatter: type, status, owner, date, reviewed, tags (>=2), confidential, source, generated.
- Route outputs to canonical homes; kebab-case slugs; ISO dates. Append ledger rows only · never edit prior rows.
- CONSTRAINTS FIRST. Read `Company/constraints.md` (Agency: the active client's `context/constraints.md`) before drafting. Never write a prohibited claim, carry every required disclosure into the draft, and respect the approval gate named there. If the file does not exist, say so rather than assuming the business is unconstrained.
- **CLAIMS AT SOURCE SIZE.** No line claims more than its source holds: no every from one, no "from" dropped, no term the offers file lacks, no call to action to an offer that does not exist. Step 5 checks each one before it is kept.

## References
none
