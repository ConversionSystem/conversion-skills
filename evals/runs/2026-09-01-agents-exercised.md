---
type: record
status: final
owner: steve
date: 2026-09-01
reviewed: 2026-09-01
tags: [agents, exercise, evidence]
confidential: false
source: first dispatch of the seo-audit specialists, 2026-09-01
generated: true
---

# The seo-audit specialists, exercised for the first time

Nine agents ship with this product. Before this run, **one** had ever been dispatched: `judge`. The four `seo-audit` specialists had never executed once, in any session, since the day they were written.

## What was run

All four dispatched in parallel against a real site, `https://conversionsystem.com/`, from a `data/` folder populated as the parent `seo-audit` skill populates one: the live homepage (95,898 bytes, HTTP 200), `robots.txt`, a 314-URL `sitemap.xml`, plus extracted page signals, JSON-LD, and a link graph. No specialist fetched the web; each read only the folder, as its contract requires.

| agent | first run | outcome |
|---|---|---|
| `seo-audit-technical` | 2026-09-01 | 13 findings, 1 HIGH |
| `seo-audit-onpage` | 2026-09-01 | 14 findings, 2 HIGH |
| `seo-audit-architecture` | 2026-09-01 | 11 findings, 2 HIGH |
| `seo-audit-performance` | 2026-09-01 | 9 findings, 2 HIGH |

Agents exercised: **1 of 9 to 5 of 9.**

## They found real defects on a live production site

- **`robots.txt` named-crawler groups void every `Disallow` for Googlebot and Bingbot.** Per RFC 9309 a crawler obeys only its most specific matching group, so the `User-agent: Googlebot` / `Allow: /` block means Googlebot inherits none of the 17 disallows covering `/admin/`, `/dashboard/`, `/cms/`, `/api/`. Thirteen named AI-crawler groups have the same shape.
- **`LocalBusiness` schema declares a 50km service radius around Cheyenne, Wyoming** on a page headed "AI Systems Across California" that links to eight California location pages. The markup excludes every city the location pages target.
- **68 sitemap URLs across 10 sections have no homepage entry point**, and 75% of the homepage's internal links are footer-only.
- **The primary CTA fails WCAG AA contrast.** White on `#ff5a1f` is 3.12:1 against a 4.5:1 requirement at 15px/600. This one was *calculated* from hex values in the capture rather than inferred, and it applies to this repo's own site too, which is why it is fixed in the same change.

## Three of four caught defects in the parent's data-gathering

This is the fan-out architecture working, and it is the result worth keeping.

- `seo-audit-onpage`: the extractor reported `img_missing_alt: 0`, but three of five images carry `alt=""` with `aria-hidden="true"` (correctly decorative), so only one content image has descriptive alt text. Flagged so the merge would not read the signal as "all five are fine".
- `seo-audit-architecture`: the extractor's `schema.json` under-reports types because it skipped array-valued `@type` keys. `Organization`, `Corporation`, `LocalBusiness` and `ProfessionalService` are all present in the HTML. Its words: "Do not conclude Organization markup is missing." It also caught `links.json` reporting 82 total against 76 internal + 5 external, the 82nd being the skip link.
- `seo-audit-performance`: noted the site already ships `/static/web-vitals.js` for real-user monitoring, so field data very likely exists and was simply not exported into `data/`, and said to pull that before commissioning anything external.

## They refused to score what they could not measure

Every specialist marked its blind spots rather than inferring past them. `seo-audit-technical` declined to grade indexation, status codes and HTTPS from a one-page capture with no response headers, saying it would not infer a pass from the homepage. `seo-audit-performance` ran in Quick mode and stated plainly that it had not stated or estimated an LCP, INP or CLS value, separating findings it *calculated* from hex and byte counts from findings it *inferred*. `seo-audit-architecture` distinguished homepage reachability from orphan status and refused to call the second from the first.

## Still unexercised, and why

`ads-audit-google`, `ads-audit-meta` and `ads-audit-platforms` read ad-account exports from a deliverable's `data/` folder. Nobody has such exports, and fabricating a spend report to exercise an agent would be the invented-evidence failure the whole eval layer exists to catch. **They stay at zero runs until a real advertiser supplies real exports.** That is 3 of 9 agents with no path to exercise today, stated rather than papered over.
