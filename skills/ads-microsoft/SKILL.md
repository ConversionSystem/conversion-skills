---
name: ads-microsoft
description: Build or optimize Microsoft (Bing) Ads by importing from Google, structuring search campaigns, and setting audience targeting, when you say /ads-microsoft, import to Microsoft Ads, launch Bing Ads, or run Microsoft search
---

# Microsoft Ads

Draft a Microsoft Advertising build or optimization: import from Google as a starting point, then restructure search, fix the platform differences that break a straight copy, and layer audience targeting. Draft only.

## When to use
- You run Google Ads and want to extend reach onto Bing, Yahoo, AOL, and the Microsoft Search Network with minimal rework.
- You imported once, it underperformed, and you want a Microsoft-native rebuild rather than a stale mirror of Google.
- You want a search structure (campaigns, ad groups, keywords, match types, negatives) sized for lower volume and older, higher-intent audiences.
- You need audience targeting set up: in-market, LinkedIn profile targeting, remarketing, and custom audiences.

## Inputs
- `Company/profile.md`, `Company/offers.md`, `Company/icp.md` for who you sell to and what you sell.
- An existing Google Ads export or account access (campaign names, ad groups, keywords, ads, budgets) if importing. A CSV or screenshot export is enough.
- `Library/styles/brand-voice.md` for ad copy tone (agency: the active client's voice).
- Target geographies, daily budget, and conversion goals.
- `_system/connectors.md` to check whether a Microsoft Advertising connector or Google export is registered. None required; describe the manual path if absent.

## Process
1. Read `Company/profile.md`, `Company/offers.md`, and `Company/icp.md`. Note the offer, price points, and who buys. Microsoft skews older, higher household income, and more desktop and B2B than Google, so flag which offers fit that audience best. Then, before any channel is planned, read the constraints file, `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel it prohibits is refused by name with its reason, never planned around or quietly swapped for a neighbour. A restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending any channel. If another of the client's files names a different approver than the constraints file's approval gate, name both in the draft and let the owner settle it; never pick one silently.
2. Decide the path: fresh build or import. If a Google export exists, treat it as a draft, not a final. The import copies campaigns, ad groups, keywords, and ads, but it carries over assumptions that do not hold on Microsoft.
3. Map the import differences that matter, and write each as a fix:
   - Bids and budgets: Microsoft volume runs lower, so a copied budget over-allocates. Recommend starting at 30 to 50 percent of the Google daily budget and reading actuals before scaling.
   - Match types: keyword behavior differs slightly and search volume is thinner, so broad match pulls less and needs tighter negatives. Keep exact and phrase for the proven terms.
   - Audience network: Microsoft serves on a syndicated search network (third-party sites beyond Bing). Recommend a separate setting or campaign so you can read Bing-only performance against syndicated traffic and cut what wastes spend.
   - Final URLs and tracking: confirm UTM and tracking templates point to the right place and that the source reads as Microsoft, not a leftover Google value.
   - Unsupported features: some Google asset types and automated rules do not map. List what dropped in the import so nothing silently goes missing.
4. Structure search. Group ad groups by intent and offer, 1 theme per ad group, 5 to 15 keywords each. Write exact and phrase for proven terms, broad only where you have negatives to contain it. Draft a starter negative keyword list and a shared negative list to reuse across campaigns.
5. Draft ads. Write 3 responsive search ads per ad group: 12 to 15 headlines, 4 descriptions, pinned where a claim or brand name must hold position. Pull tone and claims from `Library/styles/brand-voice.md`. Add sitelink, callout, and structured snippet assets. Cite any metric used in copy.
6. Layer audiences. Set in-market and custom audiences as targeting or observation. Add remarketing lists if a tag or list exists. Note LinkedIn profile targeting (company, industry, job function) as a Microsoft-only lever worth using for B2B offers, and mark it as a setup step, not a default-on change.
7. Set geo, schedule, and device bid adjustments from the inputs. Default to observation mode on new audiences so you gather data before you restrict.
8. Write the draft to the output location below. Flag every item that needs a human to push it live in the platform. Change nothing in any live account.

Solo and Team write to `Projects/{slug}/`. Agency writes to `Clients/{slug}/work/{slug}/` for the active client only, with `confidential: true` in the front matter.
9. Append the ledger row only when a real metric reads back from the platform, for example a first cost per conversion. Use the exact columns `| date | metric | baseline | current | target | source | confidence | note |`, set confidence to `inferred` for a projection and `confirmed` only for a platform-reported number, and never edit a prior row. If nothing has been measured yet, append no row and say so.
10. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Projects/{slug}/brief.md` (Agency: `Clients/{slug}/work/{slug}/brief.md`): the plan, import-vs-build decision, and the difference fixes from step 3.
- `Projects/{slug}/final/microsoft-search-structure.md`: campaigns, ad groups, keywords with match types, negative lists.
- `Projects/{slug}/final/microsoft-ads-copy.md`: responsive search ads and assets, ready to paste into the editor.
- `Projects/{slug}/final/microsoft-audiences.md`: audience targeting plan and the LinkedIn profile setup steps.
- `Projects/{slug}/data/import-diff.md`: what the Google import carried over, changed, or dropped.
- Append 1 row to `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) only when a real metric moves (for example a first cost-per-conversion reads back from the platform). Use the exact columns: | date | metric | baseline | current | target | source | confidence | note |. Set confidence to `inferred` for projections and `confirmed` only for platform-reported numbers. Never edit a prior row.

## Guardrails
- DRAFT-ONLY. Never publish, launch, pause, change a bid or budget, or touch a live account. Every output is a draft a human reviews and pushes.
- VOICE from `Library/styles/brand-voice.md` (agency: the client's voice).
- FIREWALL (agency): the active client only. Never read a sibling client. Mark client outputs `confidential: true`.
- PROVENANCE: cite sources for any claim or metric in copy. Never invent numbers. Append a ledger row when a metric moves.
- The Microsoft Advertising connector is OPTIONAL. With no connector, default to a Google export or a described manual setup. Credentials never live in the vault.
- CONSTRAINTS FIRST. Before planning or recommending any channel, read `Company/constraints.md` (Agency: the active client's `context/constraints.md`). A channel listed there as prohibited is refused BY NAME with its reason, never planned around, substituted silently, or hedged; a restricted channel carries its condition into the plan. If the file does not exist, say so and ask before recommending paid spend.

## References
- `_system/connectors.md` for the Microsoft Advertising and Google Ads connector status.
- `Library/playbooks/` for any saved search-structure or negative-list patterns.
