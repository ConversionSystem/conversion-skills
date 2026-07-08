# Skill Scorecards — all 112 skills

Scored 0-2 on ten dimensions (description/trigger quality, structure, actionability, reference integrity, convention compliance, sibling overlap, dry-run survival, guardrails, signal density, value-over-baseline) by nine batch reviewers, each reading every skill in full. Grade: A>=18, B>=15, C>=12, D>=9, F<9. Verdict: Ship = usable as-is · Fix = works but carries defects listed in FINDINGS.md · Delete-or-merge = redundant with a sibling.

**Distribution:** A: 44 · B: 55 · C: 13  |  **Verdicts:** Fix: 65 · Ship: 45 · Delete-or-merge: 2

| # | skill | score /20 | grade | verdict | batch | worst defect |
|---|---|---|---|---|---|---|
| 1 | case-study | 20 | A | Ship | Content | Uses agents/judge while six other call sites use _system/agents/judge.md — repo has two judge address forms |
| 2 | youtube-brief | 20 | A | Ship | YouTube/Media | Nothing material; ledger-row prose is dense. |
| 3 | youtube-ideation | 20 | A | Ship | YouTube/Media | 9-step process runs long; angle frames are the payload. |
| 4 | business-review | 19 | A | Ship | Client-Ops | The scorecard is the same either way' is false — engine and prose use different direction vocabularies and the |
| 5 | content-plan | 19 | A | Ship | Content | No Agency read/write variant despite its own firewall guardrail; scaffolded final/ is never filled by blog-pos |
| 6 | course-creator | 19 | A | Ship | Content | Client courses routed to Projects/{slug}/ instead of Clients/{slug}/work/, with no per-client ledger variant |
| 7 | grill | 19 | A | Ship | Meta-OS | Nothing material; D10 is the ceiling (facilitation pattern a strong prompt could approximate) |
| 8 | hiring-signals | 19 | A | Ship | Sales/Leads | References _system/agents/judge.md, a vault path setup never creates (B6-002) |
| 9 | humanizer | 19 | A | Ship | Content | Description carries no trigger phrases (they live in the body), weakening router matching; _system/rules missi |
| 10 | lead-enrich | 19 | A | Ship | Sales/Leads | Agency target file location is 'the active client's equivalent' — undefined given client skill scaffolds no pi |
| 11 | linkedin-post-engagers | 19 | A | Ship | Sales/Leads | Agency pipeline home Clients/{slug}/pipeline/prospects/ unscaffolded and conflicts with lead-research's spelli |
| 12 | n8n-prd-generator | 19 | A | Ship | Design+Builders | never names the n8n skill as the next step despite writing its exact input file |
| 13 | optimizer | 19 | A | Ship | Meta-OS | Description is a 43-word run-on with zero punctuation (line 3) |
| 14 | pipeline-review | 19 | A | Ship | Sales/Leads | Agency path Clients/{slug}/operations/reviews/ (lowercase) — third spelling of the reviews folder in one batch |
| 15 | prompt-master | 19 | A | Ship | Design+Builders | method is textbook five-block prompting; the buyer delta is only the deduped Library/prompts/ home (which clie |
| 16 | repurpose | 19 | A | Ship | Content | Audit line appended to a directory with no filename; house-style repetition could shed lines |
| 17 | seo-hreflang | 19 | A | Ship | SEO | Agency output to unscaffolded bare Clients/{slug}/final/; reads context/profile.md + context/icp.md the client |
| 18 | seo-programmatic | 19 | A | Ship | SEO | Frontmatter assigns sample pages type 'seo-page' — a token from a skill that no longer exists (:42) |
| 19 | seo-schema | 19 | A | Ship | SEO | Bare Clients/{slug}/final/ agency home + two unscaffolded context reads |
| 20 | testimonial | 19 | A | Ship | Content | Agency proof gets two alternative homes in one sentence; Library/swipe/ and Operations/testimonial-requests/ a |
| 21 | trend-scan | 19 | A | Ship | Content | Agency-mode ledger row leaks to the global Memory/kpi-ledger.md; eval fixture's appends_ledger check tests the |
| 22 | video | 19 | A | Fix | YouTube/Media | Agency mode resolves the client and firewall but every write path is the house Content/ tree — client cut has  |
| 23 | a11y-audit | 18 | A | Ship | Web/Site-QA | Judge at phantom _system/agents/judge.md; WCAG 2.2/AAA criteria (2.5.8, 2.3.3) flattened into the 2.1-AA banne |
| 24 | ads-audit | 18 | A | Ship | Ads | Inputs (line 17) forbid the TikTok/Microsoft platforms its own shipped subagent scores, and the merge step has |
| 25 | ads-competitor | 18 | A | Ship | Ads | The name-only lookup path has no fetch mechanism or paste-fallback; ad libraries are JS apps |
| 26 | ads-plan | 18 | A | Ship | Ads | Agency home is Clients/{slug}/Projects/ (not work/) and target rows for clients land in the shared Memory ledg |
| 27 | brutalist-ui | 18 | A | Ship | Design+Builders | bare `_system/rules` ref (line 50) and no boundary note vs the other two style skills |
| 28 | connect | 18 | A | Ship | Meta-OS | No discipline sections despite owning secrets handling and external write access; registry column 'tos/rate' v |
| 29 | crm-mining | 18 | A | Ship | Sales/Leads | Agency output routed to unscaffolded bare Clients/{slug}/reviews/ and outreach/ (B6-005) |
| 30 | email-personalize | 18 | A | Ship | Sales/Leads | Boundary sentence points at an unnamed 'multi-touch companion skill'; agency 'content path' undefined |
| 31 | geo-optimize | 18 | A | Ship | SEO | Agency output home is literally 'Clients/{slug}/...' — subfolder never defined |
| 32 | gif-creator | 18 | A | Fix | YouTube/Media | Draft-event ledger row pollutes metric truth; agency storyboard path uses unscaffolded Clients/{slug}/Projects |
| 33 | handoff | 18 | A | Ship | Client-Ops | Description is a comma-spliced run-on; trigger phrases present but unquoted. |
| 34 | lead-research | 18 | A | Ship | Sales/Leads | Agency writes to bare Clients/{slug}/prospects·accounts/ — conflicts with linkedin-post-engagers' Clients/{slu |
| 35 | mcp-builder | 18 | A | Ship | Design+Builders | no MCP SDK specifics (package/API never named); ledger confidence 'high' outside enum |
| 36 | minimalist-ui | 18 | A | Ship | Design+Builders | know-how is concrete but near-vanilla minimalism; ledger policy differs from sibling brutalist-ui |
| 37 | monitor | 18 | A | Ship | Meta-OS | Judge reference points at _system/agents/judge.md, a vault path setup never creates |
| 38 | n8n | 18 | A | Ship | Design+Builders | connectors.md append ignores connect's 5-col one-row-per-connector registry contract; ledger trigger self-cont |
| 39 | output-enforcement | 18 | A | Ship | Design+Builders | bare `_system/rules` twice; definition-of-done.md never loaded by any Process step |
| 40 | project-update | 18 | A | Ship | Client-Ops | Description first clause is mangled ('Refreshes a project's brief status acceptance and baseline' — missing pu |
| 41 | skill-author | 18 | A | Ship | Meta-OS | Points authors to 'the tagged list in CONTRIBUTING.md' but check-sections.sh enforces a superset (adds monitor |
| 42 | soft-ui | 18 | A | Ship | Design+Builders | soften the UI' reads as modify-existing but the skill drafts a fresh spec; no boundary vs redesign |
| 43 | sop-create | 18 | A | Ship | Client-Ops | No boundary with customer-onboarding's SOP output in the same folder. |
| 44 | win-loss | 18 | A | Ship | Sales/Leads | Input contract expects deals.md segment/competitor columns no producer writes (B6-007); agency bare reviews/ f |
| 45 | ads-landing | 17 | B | Fix | Ads | Its single bundled reference references/match-checklist.md does not exist at either resolution |
| 46 | ads-microsoft | 17 | B | Fix | Ads | Double-{slug} agency path; only confidential:true specified (no universal frontmatter) |
| 47 | audio-transcriber | 17 | B | Fix | YouTube/Media | Agency meeting notes filed to Clients/{slug}/operations/meetings/ — a 1-of-112 path meeting-capture, the clien |
| 48 | client | 17 | B | Fix | Client-Ops | Scaffold omits context/icp.md, context/offers.md, pipeline/, tasks — the files 17+11 sibling skills read (B7-0 |
| 49 | daily | 17 | B | Fix | Client-Ops | Run-on description with no delimited triggers on the OS's most-invoked skill (B7-013); TRIAGE deletes files ye |
| 50 | decision-map | 17 | B | Ship | Meta-OS | Primary output home is ambiguous for internal maps ('Memory/decisions/', no filename rule) and a stateful, rep |
| 51 | deep-research | 17 | B | Fix | Meta-OS | Trigger collision with fact-checker on the exact phrase family 'fact-check this'; {slug} derivation for Projec |
| 52 | email-sequence | 17 | B | Fix | Content | brief.md written inside final/ against house canon, and the single-email companion skill is never named |
| 53 | exec-dashboard | 17 | B | Fix | Client-Ops | Inline tokens contradict the CSS declared as source of truth ('six colors' vs 8 listed vs 10 defined; Mute #8a |
| 54 | file-organizer | 17 | B | Fix | Design+Builders | the routing authority misnames canonical paths: `_system/rules/` dir (x4) and `Company/brand/` dir vs scaffold |
| 55 | find-skill | 17 | B | Ship | Meta-OS | The only source of truth' is two regenerated repo-root files referenced with no path anchor from a user-vault  |
| 56 | free-audit | 17 | B | Fix | Web/Site-QA | Garbled run-on trigger text in description; claims the audit surface with no boundary vs seo-audit/site-audit |
| 57 | frontend-slides | 17 | B | Fix | YouTube/Media | Agency deck lands at unscaffolded Clients/{slug}/final/ (canon: work/); description claims 'Conversion System  |
| 58 | memory | 17 | B | Ship | Meta-OS | Abstract opener + thin trigger phrasing ('invoke when logging results') vs sibling style; seed 'abstract descr |
| 59 | portfolio-watch | 17 | B | Fix | Client-Ops | Consumes a churn-watch path no producer writes (B7-003) and its fan-out agent needs a Clients/{slug}/data/ fol |
| 60 | seo-audit | 17 | B | Fix | SEO | Orchestration merges specialists' 4-level severities into a 3-level report with no mapping; desc claims seo-te |
| 61 | seo-technical | 17 | B | Fix | SEO | seo-audit's description still claims this skill's trigger; missing Red flags/Verification sections its equally |
| 62 | web-vitals | 17 | B | Fix | Web/Site-QA | Agency output/ledger path unspecified; severity scale undefined; scope duplicates the seo-audit-performance ag |
| 63 | weekly-review | 17 | B | Fix | Client-Ops | Claims to feed /business-review a week-by-week trail that business-review's Inputs never consume; review artif |
| 64 | wp-publish | 17 | B | Fix | Web/Site-QA | Its only bundled reference (references/wp-mapping.md) does not exist at either resolution |
| 65 | youtube-outline | 17 | B | Fix | YouTube/Media | Agency path Clients/{slug}/Content/{date}/ is unscaffolded, slug-less (same-day collision), and its output is  |
| 66 | youtube-scripting | 17 | B | Fix | YouTube/Media | Reads the outline from data/ while its producer writes final/; agency mode has client voice + firewall but zer |
| 67 | ads-creative | 16 | B | Fix | Ads | Agency home is Clients/{slug}/Content/ (4th folder variant in the suite) and it reads Company/offers/ as a dir |
| 68 | ads-meta | 16 | B | Fix | Ads | Double-{slug} agency path and client metrics into the shared Memory ledger; reads Company/offers/ dir setup ne |
| 69 | ads-tiktok | 16 | B | Fix | Ads | Weighted health score has no math from pass/watch/fail marks to a number; double-{slug} agency path |
| 70 | ads-youtube | 16 | B | Fix | Ads | Double-{slug} agency path; extensionless Company/offers reads; no audit counterpart anywhere despite plan-only |
| 71 | agent-builder | 16 | B | Fix | Design+Builders | promises a 'runnable agent' but emits a bespoke .config.md into Library/agents/ (in no scaffold) that nothing  |
| 72 | blog-post | 16 | B | Fix | Content | Unbounded near-duplicate of seo-content, and never reuses the content-plan-scaffolded folder it claims to cons |
| 73 | copy-optimize | 16 | B | Fix | Web/Site-QA | The differentiating REFUTE step spawns the judge from a vault path no setup step creates |
| 74 | decision-toolkit | 16 | B | Fix | Meta-OS | Description advertises phantom command /decision; step 1 reads Library/styles/brand-voice.md, which setup neve |
| 75 | doubt-check | 16 | B | Fix | Meta-OS | Mandatory judge step points at a vault file that never exists, and the highest-stakes verdict skill lacks the  |
| 76 | excalidraw | 16 | B | Fix | Design+Builders | agency path Clients/{slug}/Projects/{project}/ contradicts scaffold work/ variant; Company/brand missing .md i |
| 77 | fact-checker | 16 | B | Fix | Meta-OS | {slug} for Projects/{slug}/data/ undefined when checking an ad-hoc claim list with no project; also uses 'enab |
| 78 | landing-page | 16 | B | Fix | Ads | Its single bundled reference references/structure.md does not exist at either resolution |
| 79 | lead-qualify | 16 | B | Fix | Sales/Leads | Agency mode requires Clients/{slug}/context/icp.md that /client onboarding never creates; no missing-ICP fallb |
| 80 | newsletter | 16 | B | Fix | Content | References a bundled references/structure.md (issue skeletons) that does not exist at either resolution |
| 81 | process-interviewer | 16 | B | Fix | Design+Builders | claims sop-create 'consumes Operations/processes/{slug}.md' — sop-create never references that path; plus two  |
| 82 | seo-compare | 16 | B | Fix | SEO | Near-duplicate of seo-competitor-pages with zero boundary; keep this one, merge the other in |
| 83 | seo-content | 16 | B | Fix | SEO | Unbounded triple collision with blog-post and seo-optimize; agency Content/ variant + Memory-only ledger |
| 84 | seo-optimize | 16 | B | Fix | SEO | Boundary only toward the audit skill, not toward its real colliders seo-content/blog-post; bare Clients/{slug} |
| 85 | seo-plan | 16 | B | Fix | SEO | Verbatim trigger collision with content-plan; agency context reads target unscaffolded files |
| 86 | seo-sitemap | 16 | B | Fix | SEO | Agency home Clients/{slug}/Projects/ (unscaffolded) and client metrics routed to shared Memory ledger |
| 87 | site-audit | 16 | B | Fix | Web/Site-QA | Ledger file never named; two of six lenses have no agent; merge severity scale unnormalized |
| 88 | stitch | 16 | B | Fix | Design+Builders | primary input `Projects/{slug}/data/sections/` has no producer anywhere in the repo |
| 89 | taste | 16 | B | Fix | Design+Builders | step 2 depends on a 'browse skill' that does not ship in the plugin, no connector check or fallback |
| 90 | youtube-thumbnail-generate | 16 | B | Fix | YouTube/Media | Agency voice path 'their Library/styles/brand-voice.md' implies Clients/{slug}/Library/, a tree that exists in |
| 91 | ads-budget | 15 | B | Fix | Ads | Agency deliverable goes to nonstandard Clients/{slug}/final/ and client KPI rows go to the shared Memory ledge |
| 92 | churn-watch | 15 | B | Fix | Client-Ops | Agency write target undefined: only stated path is firm Operations/reviews/{date}-churn-watch.md while guardra |
| 93 | customer-onboarding | 15 | B | Fix | Client-Ops | Agency output home is hedged across two spellings/paths; on the shipped agency-vault neither offers source exi |
| 94 | infographic | 15 | B | Fix | YouTube/Media | on-graphic copy written to brand-voice.md' literally instructs writing deliverable copy into the shared voice  |
| 95 | linkedin-writer | 15 | B | Delete-or-merge | Content | Full functional subset of social-post, and Agency deliverables are misrouted to Content/ instead of Clients/{s |
| 96 | meeting-capture | 15 | B | Fix | Client-Ops | Agency client-meeting metrics routed to firm Memory/kpi-ledger.md instead of Clients/{slug}/goals.md — firewal |
| 97 | pipeline-update | 15 | B | Fix | Sales/Leads | Run-on unpunctuated description (B6-012); the batch's only mutating skill has no Verification/Red-flags and no |
| 98 | setup | 15 | B | Fix | Meta-OS | Scaffolds no _system/agents/ and never seeds Library/styles/brand-voice.md, stranding 10 judge-calling skills  |
| 99 | youtube-packaging | 15 | B | Fix | YouTube/Media | Agency ledger row goes to a file no scaffold creates and no skill reads; consumes nothing from the brief it pa |
| 100 | ads-linkedin | 14 | C | Fix | Ads | Double-{slug} agency path Clients/{slug}/Projects/{slug}/ plus client KPIs into the shared Memory ledger |
| 101 | generate-visual | 14 | C | Fix | YouTube/Media | Agency mode reads house Company/icp.md for the client's audience (no client ICP path exists) and the client br |
| 102 | operator | 14 | C | Fix | Meta-OS | Its only bundled ref (references/connectors.md) does not ship, and it filters on a connector status ('enabled' |
| 103 | redesign | 14 | C | Fix | Web/Site-QA | Head-on collision with taste with zero boundary; {slug} undefined; no Agency output mapping despite firewall c |
| 104 | social-post | 14 | C | Fix | Content | Agency write path is an ellipsis plus a 'if your taxonomy firewalls there' judgment call; double trigger colli |
| 105 | team | 14 | C | Fix | Client-Ops | All four References files missing at both resolutions (B7-001), and Process edits _system/permissions.md while |
| 106 | website-launch-kit | 14 | C | Fix | Web/Site-QA | Zero Agency/firewall/confidential handling on archetypal client work; off-scale ledger confidence 'medium |
| 107 | wp-refresh | 14 | C | Fix | Web/Site-QA | Connector staging op ('DRAFT or pending revision against the existing post') has no safe WP-core mechanism and |
| 108 | ads-google | 13 | C | Fix | Ads | Zero trigger phrases while its audit territory is explicitly claimed by ads-audit; reads _system/rules·permiss |
| 109 | sales-rep-analyzer | 13 | C | Fix | Sales/Leads | analyze the pipeline' trigger collides with pipeline-review; unique-variant paths (Pipeline/, Operations/) and |
| 110 | seo-images | 13 | C | Fix | SEO | Its only bundled reference (references/image-targets.md) does not ship, and its ledger block contradicts the c |
| 111 | title-generation | 13 | C | Fix | YouTube/Media | All three client paths (icp.md, brand-voice.md, Projects/) are 1-of-112 inventions no scaffold creates — agenc |
| 112 | seo-competitor-pages | 12 | C | Delete-or-merge | SEO | Duplicate of seo-compare on the wrong path convention (Clients/{slug}/Projects/), agency metrics to shared Mem |
