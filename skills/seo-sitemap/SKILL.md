---
name: seo-sitemap
description: Generate or validate an XML sitemap and robots.txt from a site's URLs with structure, priority, lastmod, and exclusions, plus a validation checklist. Triggers on /seo-sitemap, "build a sitemap", "sitemap.xml", "robots.txt", "validate my sitemap", "sitemap audit".
---

# SEO Sitemap

Build or check an XML sitemap and a matching robots.txt from the site's URL list, then write a validation checklist. Draft only, files land in the project folder for the user to upload.

## When to use
- A new site or section needs a sitemap.xml and a robots.txt before launch.
- Search Console reports sitemap errors, missing pages, or "couldn't fetch".
- A migration, redesign, or bulk publish changed the URL set and the old sitemap is stale.
- You want exclusions checked so thin, duplicate, or private pages stay out of the index.

## Inputs
- Site root URL and the canonical host (http vs https, www vs bare). Required.
- A URL list: a crawl export, a CMS page list, an existing sitemap, or a pasted set of paths. Required.
- Optional per-URL signals: lastmod date, change cadence, relative priority, noindex flag, redirect or 404 status.
- Exclusion rules: paths to keep out (admin, cart, search results, tag pages, staging, query-string duplicates).
- Existing robots.txt, if any, for diff and reconciliation.
- Voice from `Library/styles/brand-voice.md` (agency: the active client's). Applies to any human-readable notes in the checklist.

## Process
1. Read the inputs. Resolve the canonical host and confirm one scheme and one host variant. Flag any URL that does not match so it gets normalized or dropped.
2. Normalize the URL list: strip tracking query strings, collapse trailing-slash variants to one form, lowercase the host, dedupe. Record every change in the checklist so nothing is silently lost.
3. Classify each URL. Keep indexable 200-status canonical pages. Move to an exclusions list anything noindex, redirected, 404, paginated past page one, parameter duplicates, or matched by an exclusion rule. Note the reason per URL.
4. Assign metadata. Set `lastmod` from the provided date or the source export, in W3C date format (date-only is fine). Set `changefreq` and `priority` from cadence signals or sensible defaults (home and top hubs higher, deep leaf pages lower). Treat both as hints, not promises, and say so in the checklist.
5. Decide the sitemap shape. One `urlset` file under 50,000 URLs and 50 MB uncompressed. Past either limit, split into themed child sitemaps and write a `sitemapindex` that lists them. Plan filenames now.
6. Generate the sitemap XML. Use the `http://www.sitemaps.org/schemas/sitemap/0.9` namespace, one `<url>` per kept page, XML-escape every loc, and order URLs for readable diffs.
7. Generate robots.txt. State allow and disallow groups, keep crawlable content reachable, block the excluded private paths, and add a `Sitemap:` line with the absolute sitemap URL. If a robots.txt was supplied, produce a diff and call out any rule that would block a page you just included.
8. Validate. Run the checklist in Outputs against the generated files: well-formed XML, count and size within limits, no excluded URL present, no included URL blocked by robots, every loc absolute and canonical-host, lastmod parseable.
9. Write outputs to the correct location. Solo and Team: `Projects/{slug}/final/`. Agency: `Clients/{slug}/work/{slug}/final/`, with `confidential: true` on each file. Leave the files as drafts for the user to review and upload. Never publish, push, or submit to any search engine.
10. If a tracked SEO metric (indexed pages, sitemap URL count, coverage errors) has a fresh number from the source, append one row to `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`). Never edit a prior row. The sitemap this run drafted is not that source: its URL count measures a file nobody has published, so it goes in the checklist, not the ledger. A number read from Search Console, a crawl, or the live sitemap is a source, at `confirmed` only when a connector read it.
11. Before you hand anything back, scan every file you wrote and the reply itself for em-dashes, for each word on the house blocklist in `BRAND.md`, and for each word the vault's own `Company/brand.md` (Agency: the client's `context/brand.md`) tells you to avoid, and fix every hit. The house list and the vault's list are different lists; check both. A rule you were given and never checked your output against is a rule you did not apply: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check. Your reply is written after your files, so it is where a miss survives: scan its final text the same way before you send it, headings and file lists included, and never tell the owner a scan came back clean unless it ran on that text. `BRAND.md` is read here for its blocklist only: its palette, typefaces and components are Conversion System's own and, as it says, not shared, so never apply them to the vault's work, or name them in its files, unless the vault's own `Company/brand.md` sets them. Check against the lists; never copy them into a file you write or into the reply, where every word becomes a hit. On an Agency run, check too that no file written for the active client names, quotes or describes another client, not even to record that a request about one was declined: that reason goes to the owner in the reply, where it stays inside the agency. Run the bundled scanner to do this, so the check happens instead of being remembered: write your reply in full first, then pipe that exact text to `python3 <plugin>/skills/_lib/scan.py --vault <vault root> --reply - <every file you wrote>` (Agency: add `--client <slug>`). Fix every FIX line and run it again; for each REVIEW line, cite the source in the vault or cut the claim. If Python or the script is missing, make the same checks by hand and say so. Send the reply exactly as it was scanned; if you change a word after the scan, scan again. Tell the owner the scan came back clean only if its last run printed `0 to fix` on the text you send.

## Outputs
- `Projects/{slug}/final/sitemap.xml` (or `sitemap-index.xml` plus child files when split). Agency: same names under `Clients/{slug}/work/{slug}/final/`, `confidential: true`.
- `Projects/{slug}/final/robots.txt` (or the agency path), with the `Sitemap:` line and a diff block if an existing file was supplied.
- `Projects/{slug}/final/sitemap-checklist.md`: the validation results, the normalized-vs-original URL diff, the exclusions list with a reason per URL, and the metadata defaults used. Agency path mirrors the above with `confidential: true`.
- One appended row in `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) only when a sitemap or coverage metric has a confirmed or reported number. Columns exactly: | date | metric | baseline | current | target | source | confidence | note |.

## Guardrails
- DRAFT-ONLY. Write files to `final/` for the user. Never publish, push to a host, or submit a sitemap to Search Console, Bing, or any engine.
- PROVENANCE. Cite the source export for the URL list. Never invent a URL, a lastmod, or a coverage number. `priority` and `changefreq` are labeled as hints, not measured facts.
- Use the canonical host and scheme on every loc. One host variant only. A URL blocked by robots.txt must not appear in the sitemap, and a page in the sitemap must not be blocked by robots.
- VOICE from `Library/styles/brand-voice.md`; for agency work use the client's voice on any human-readable notes.
- FIREWALL (agency): the active client only. Never read a sibling client. Client outputs carry `confidential: true`.
- External crawlers, log analyzers, and Search Console exports are OPTIONAL connectors registered in `_system/connectors.md`. Default to a provided export or a described manual step. Credentials never live in the vault.

## References
- `_system/connectors.md` for any crawler or Search Console export setup.
- `Library/styles/brand-voice.md` for note voice.
- `Memory/kpi-ledger.md` (Agency: the active client's `Clients/{slug}/goals.md`) for the append-only metric log.
