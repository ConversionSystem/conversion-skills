---
name: trend-scan
description: Research what people are actually saying about a topic, competitor, or market over the last N days across public communities and rank it by engagement, triggers "trend scan", "what are people saying about X", "scan the market", "X vs Y sentiment", "what's the buzz on", "community research". Run /trend-scan.
---

# Trend Scan

## When to use
- You want to know what real people are saying about a topic, competitor, or market right now, not what editorial pages claim.
- You need primary community signal (Reddit, Hacker News, YouTube, X, GitHub, prediction markets) before writing content, planning SEO, researching leads, or sizing an ad competitor.
- You want a head-to-head read on two entities (X vs Y) backed by what each one's community is actually posting.
- You need a dated, cited record of community sentiment to compare against a later scan.

## Inputs
- Topic, competitor, or market to scan (one entity, or two for comparison mode).
- Window in days: 7, 30 (default), or 90.
- Mode: single (default) or comparison (X vs Y).
- Optional focus angle (pricing, reliability, hiring, a specific feature).
- Active client slug if running under the agency firewall (writes to that client only).
- Optional connectors registered in `_system/connectors.md` for deeper or higher-volume sources. Absent connectors, the scan runs zero-infra on WebSearch and WebFetch.

## Process
1. Resolve scope. Read `Company/profile.md`, `Company/competitors.md`, and `Company/strategy.md` for context. If a client slug is set, read `Clients/{slug}/` for the active client only and never a sibling. Confirm the entity, the window (default 30 days), and the mode (single or comparison).
2. In comparison mode, resolve each entity separately first (canonical name, handles, subreddits, GitHub org, ticker or market where relevant), then run steps 3 to 7 once per entity before merging.
3. The deliverable's Scope section enumerates EVERY platform this Process names (Reddit, Hacker News, YouTube, X, GitHub, prediction markets), each as scanned, scanned-but-empty, or unreachable with saved evidence. A platform silently missing from that list is the measured failure mode of this skill: two judged runs were docked for it, first GitHub, then YouTube, so the list is exhaustive or the run is wrong.
4. Check `_system/connectors.md`. If a community connector is registered (for example a higher-volume search or social API), use it. If not, run the zero-infra default: WebSearch and WebFetch scoped to each platform.
5. Gather per platform, filtered to the window:
   - Reddit: WebSearch `site:reddit.com {entity} {window terms}`, fetch top threads, capture subreddit, upvotes, comment counts, top comments.
   - Hacker News: WebSearch `site:news.ycombinator.com {entity}`, fetch threads, capture points and comment volume.
   - YouTube: WebSearch for recent videos, capture title, channel, view and comment signals from the visible page.
   - X: WebSearch and WebFetch public posts, capture reposts, likes, replies where shown.
   - GitHub: WebSearch issues, discussions, and repos, capture stars, issue volume, recency.
   - Prediction markets: WebSearch Polymarket, Kalshi, Manifold for any market tied to the entity, capture current odds and volume.
6. Rank by engagement. Score each item on its platform's native signal (upvotes, points, reposts, likes, stars, view and comment signals, market volume). Normalize within platform, then surface the highest-signal items overall. Record the source URL and the metric for every item; never invent a number. A table headed "ranked by engagement" is ordered by exactly that: within one platform, strictly by the metric; thematic ordering lives in the Themes section, never in the ranked table. Quotes are verbatim or carry an ellipsis where trimmed.
7. Weight prediction markets as a distinct evidence class. When a topic has a live market (Polymarket, Kalshi, Manifold), treat the market odds and the traded volume as money-backed signal, a higher-weight evidence class than opinion, not just one more community item. Weight each market by its liquidity and volume: a thin, low-volume market is weak evidence and a deep, high-volume one is strong. For an ambiguous single-word or single-token topic, disambiguate by keyword before pulling markets so you do not match the wrong market. When you cite a market, state the odds, the traded volume, and the date, and never present a market price as a settled fact; it is a probability, mark it inferred.
8. Cluster the same story across platforms. Group items that describe the same event, complaint, launch, or claim into one theme even when they sit on different platforms. Name each cluster in plain language and note which platforms carried it and how loud each was.
9. Synthesize. For each major theme, write what people are saying, weave in 2 or more verbatim community quotes with attribution (handle or username, platform, date, link), then state the pattern and the implication for the business. In comparison mode, merge the per-entity themes into a head-to-head with a short verdict per dimension.
10. Write the deliverable. Create `Projects/trend-scan-{slug}-{date}/` (under the active client if a slug is set) and write `findings.md` with the sections below. Append one ledger row to `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`).
11. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Projects/trend-scan-{slug}-{date}/findings.md` containing:
  - Scope: entity or entities, window, mode, date, platforms scanned, connectors used or "zero-infra".
  - Top signals: the highest-engagement items, each with platform, metric, and link.
  - Themes: clustered stories, each with what people are saying, 2 or more attributed verbatim quotes, the pattern, and the implication.
  - Comparison table (comparison mode only): head-to-head per dimension with a per-dimension verdict.
  - Implications for the business: 3 to 5 concrete reads, each tied to its sources.
  - Feeds: a short note on which skills to hand this to next (content-plan, seo-content, lead-research, ads-competitor).
  - Sources: every URL cited, grouped by platform.
- `Projects/trend-scan-{slug}-{date}/sources.md` listing all fetched URLs with their captured metric and fetch date.
- Ledger row appended to `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`):
  `| {date} | trend-scan-items-{slug} | {prior count or 0} | {items ranked} | {target or n/a} | Projects/trend-scan-{slug}-{date}/findings.md | reported | window {N}d, {platforms} |`

## Guardrails
- Draft only. Never send, publish, post, or contact anyone. The deliverable is research for the user to act on.
- Agency firewall: when a client slug is set, read and write that active client only, never a sibling client.
- Cite every claim with a source URL. Never invent a quote, a username, a metric, or an engagement number. If a metric is not visible, mark it "not shown" rather than guessing.
- Quotes must be verbatim and attributed (handle, platform, date, link). Do not paraphrase a quote and present it as a quote.
- Mark each item's confidence as confirmed, reported, inferred, or stale in line with what the source supports. Community engagement counts are reported, not confirmed.
- A prediction market price is a probability, not a settled fact. Always cite the odds, the traded volume, and the date, weight the market by its liquidity and volume, and mark it inferred. Disambiguate an ambiguous single-word or single-token topic by keyword before pulling markets.
- Respect the window. Drop items outside the requested N days, or label them clearly as older context.
- Connectors are optional. If none are registered, run the zero-infra default and say so. Never block on a missing connector.

## References
- `_system/connectors.md` for optional source connectors and their scope.
- `Company/profile.md`, `Company/competitors.md`, `Company/strategy.md` for entity and market context.
- `Clients/{slug}/` for active-client context under the agency firewall.
- `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) for the append-only metric ledger.
- `Library/styles/brand-voice.md` for the synthesis voice.
- Feeds content-plan, seo-content, lead-research, and ads-competitor.
