---
name: ads-youtube
description: Plan YouTube video ad campaigns with in-stream, in-feed, and Shorts formats, targeting, a five-second hook, and an ad sequence, draft only. Triggers on /ads-youtube, "YouTube ads", "video ad plan", "in-stream ads", "Shorts ads".
---

# YouTube Ads

Plan a YouTube video ad campaign before a single dollar is spent. Pick formats, set targeting, write the five-second hook, and lay out an ad sequence. Draft only, nothing is published.

## When to use
- You want to launch video ads on YouTube and need a campaign plan you can hand to a media buyer.
- You have a product, an offer, and a budget range, and you need format choices and targeting mapped to a goal.
- You are scripting video creative and need a hook that survives the first five seconds.
- You want a sequence that walks a cold viewer from a teaser to a direct-response ask across several exposures.

## Inputs
- Company/offers and Company/icp for the product, the price, and who you are selling to.
- Company/strategy and Memory/kpi-ledger.md for the campaign goal and the current cost-per-acquisition baseline.
- Library/styles/brand-voice.md for ad copy voice (agency: the client's voice file under Clients/{slug}/).
- A stated budget range, a flight window, and a primary goal (awareness, consideration, action).
- Optional: existing video assets, a landing page URL, and any export from a prior campaign.
- Optional connectors registered in _system/connectors.md (an ad platform export, an analytics export). Default to a provided export or a described manual setup. No credentials in the vault.

## Process
1. Read the inputs above. If offer, ICP, goal, or budget is missing, ask once, then proceed with stated assumptions and label them. Then, before any channel is planned, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel it prohibits is refused by name with its reason, never planned around or quietly swapped for a neighbour. A restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending any channel. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. Set the goal and the metric. Map the primary goal to one measured outcome (view rate, cost per view, leads, cost per acquisition) and record the baseline from Memory/kpi-ledger.md. Note the target.
3. Choose campaign types. Pick from the three and say why each fits the goal:
   - In-stream (skippable): plays before or during other videos, viewer can skip after five seconds, you pay on a watched view or an action. Best for reach plus direct response.
   - In-feed (discovery): shows as a thumbnail and headline in search results, the watch feed, and the home feed, the click starts the watch. Best for high intent and consideration.
   - Shorts: vertical, sound-on, fast, served between Shorts. Best for cheap reach and a young mobile audience.
4. Set targeting. For each campaign type list audience signals (life events, in-market, custom segments built from search terms and visited sites), demographics, placements or topics, and exclusions (kids content, sensitive categories, brand-unsafe channels). Keep cold and warm audiences in separate campaigns so you can read the numbers.
5. Write the five-second hook. Draft three openers that name the viewer, the problem, or the payoff inside the first five seconds, before the skip button matters. Each hook states what the viewer gets if they stay. Pull voice from the brand-voice file. No invented claims, no metrics you cannot cite.
6. Build the sequence. Order the ads as a sequence a single viewer sees across exposures:
   - Ad 1, teaser: name the problem, earn the next view.
   - Ad 2, proof: show the product working, cite one real result or a customer quote.
   - Ad 3, ask: a direct-response close with one call to action and the landing page.
   Set the rule that moves a viewer to the next ad (watched, skipped, clicked) and a frequency cap.
7. Draft the call to action and the landing destination. One ask per ad, matched to the page it points to. Note any tracking the media buyer must set up as a described step, not a credential.
8. Write the budget split and flight. Divide the budget across campaign types, set a daily pace, name the flight window, and define a read date to judge results.
9. Assemble the plan file. Solo or Team: write to Projects/{slug}/. Agency: write to Clients/{slug}/work/{slug}/ with confidential:true and only the active client in context.
10. If a target metric is named, append one row to Memory/kpi-ledger.md (Agency: the active client's Clients/{slug}/goals.md) with confidence inferred. Never edit a prior row.
11. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- Solo or Team: Projects/{slug}/brief.md, the campaign plan (formats, targeting, three hooks, the sequence, budget split, flight, read date).
- Agency: Clients/{slug}/work/{slug}/brief.md with confidential:true, scoped to the active client only.
- A new appended row in Memory/kpi-ledger.md (Agency: the active client's Clients/{slug}/goals.md) when a target metric is set, columns | date | metric | baseline | current | target | source | confidence | note |, confidence inferred.
- Draft ad scripts and hooks live under Projects/{slug}/data/ as named drafts. Nothing is published.

## Guardrails
- DRAFT-ONLY. Never publish, launch, fund, or change a bid or a budget on any platform. Never contact a client.
- VOICE from Library/styles/brand-voice.md (agency: the client's voice file).
- FIREWALL (agency): only the active client, never read a sibling client, all client outputs confidential:true.
- PROVENANCE: cite every source, never invent a metric or a result, append a ledger row when a metric moves.
- External ad platforms, crawlers, and analytics are OPTIONAL connectors in _system/connectors.md. Default to a provided export or a described setup. Credentials never live in the vault.
- CONSTRAINTS FIRST. Before planning or recommending any channel, read `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel listed there as prohibited is refused BY NAME with its reason, never planned around, substituted silently, or hedged; a restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending paid spend.

## References
- Company/offers, Company/icp, Company/strategy
- Memory/kpi-ledger.md
- Library/styles/brand-voice.md
- _system/connectors.md
