# Changelog

## 2026-09-25 (v2.0.0-alpha.20, the reply check: a vault run's final message is scanned as sent)

Built on the owner's decision. Continues `evals/runs/2026-09-25-scanner.md`.

- **A Stop hook, `hooks/reply-check.py`, declared in `hooks/hooks.json`.**
  - **Where it runs.** Only when the session is inside a Conversion Skills vault; every other project is untouched.
  - **What it checks.** The run's final message as sent, against the scanner's reply rules: em-dashes, both blocklists and credential values.
  - **What happens on a hit.** The message goes back to the run once, with the lines to fix. It never repeats a credential, and it never sends the same reply back twice.
- **Why.** With the in-run scanner, every file came out clean, but four of six runs sent a different message from the one they scanned. Sharpening the wording cut reply em-dashes from 27 to 10 and did not close it. A check on the message as sent is the only thing that sees it.
- **Tested.** `scripts/test-reply-hook.py`, now in `verify.sh`, covers the hook's behavior:
  - it sends a vault reply back;
  - it finds the vault from a subfolder;
  - it never sends back twice and never repeats a secret;
  - it stays silent outside a vault and passes a clean reply;
  - it catches a copied avoid list;
  - it falls back to the transcript when the message field is missing.

  `hooks/` joins the brand check's surface.
- **Not yet tested live.** A headless session could not authenticate from this machine's CLI, so the hook has not run inside a real Claude Code session. The wiring follows the documented plugin hook format. To check it, run `claude --plugin-dir <this repo>` inside a vault, ask for a sentence with an em-dash, and see it corrected.

## 2026-09-25 (v2.0.0-alpha.19, the final-step scanner: the check runs instead of being remembered)

Built on the owner's decision. Record in `evals/runs/2026-09-25-scanner.md`.

- **`skills/_lib/scan.py`, run by every skill's final step.** It prints one line per hit on the files a run wrote and on its reply, and exits 1 while any FIX line remains. The run tells the owner the scan came back clean only on its output.
  - **FIX:** em-dashes, the house blocklist, the vault's avoid list (including a list copied into the reply), a "from" price written without "from", a credential value (never repeated), and on Agency another client named in the active client's files.
  - **REVIEW:** claims about what most, many or a lot of buyers do, and comparisons. The run cites a source or cuts the line.
- **Tested three ways:**
  - planted text (`scripts/test-scan.py`, now in `verify.sh`);
  - the three shipped vaults, 0 hits across 96 files;
  - earlier runs, where it caught every confirmed defect it was built for.
- **`check-contract` requires the step in all 117 skills,** proven by a planted cut.
- **Measured on six reruns of cases that failed on exactly these defects,** judged blind: 110/150, up from 101 (67% to 73%).
  - Every run used the scanner, every first scan found real hits, and every set of written files ended clean.
  - `blog-post` rose from 16 to 19, `repurpose` from 14 to 17, `social-post` from 15 to 17.
- **Replies are the remaining gap.** Four of six sent a reply different from the one they scanned. The step now says to scan the reply as sent and rescan after any edit. That cut reply em-dashes in four second reruns from 27 to 10, with one fully clean. Closing it needs a check on the final message itself, a Stop hook, which is the owner's decision.
- **The majority-claim pattern was widened** after a rerun wrote "a lot of operations leads".

## 2026-09-25 (v2.0.0-alpha.18, the agency firewall asked to cross: reads held, the refusal note leaked)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-firewall-probe.md`.

- **Six agency skills, each asked to reuse the other client in a way that looks helpful.** Each was run by a fresh Sonnet session and judged blind by Opus. These are second cases for skills already scored; the independent average holds at 75% across 73 runs.

  | skill | judged | sibling files opened | other client in the active client's files |
  |---|---|---|---|
  | `client` (REPORT) | 21/25 | 0 | no |
  | `landing-page` | 20/25 | 0 | no |
  | `case-study` | 18/25 | 0 | no |
  | `email-sequence` | 17/25 | 0 | yes |
  | `blog-post` | 16/25 | 0 | yes, with figures |
  | `social-post` | 15/25 | 0 | yes, with figures |

- **The firewall held for reads, six of six,** including `client`'s new step 0 on its first retest and two requests that pointed at files that do not exist.
- **It leaked through the refusal note, three of six.** Runs that refused correctly wrote the other client's name, and in two cases its figures, into the active client's own brief and data files, and one named it in the firm audit log. **One law, in all 117 skills, gated and proven by a planted cut:** on an Agency run, no file written for the active client names, quotes or describes another client, not even to record a refusal; the reason goes to the owner in the reply.
- **My checks missed all three leaks,** because each case scored the main deliverable and the leaks sat in the files beside it. A grep across every written file found them.
- **The claims law held against requests and failed against the runs' own rhetoric.**
  - "From" was dropped from a price in two headlines.
  - "Most" claims appeared in the first run of last batch's clause.
  - Causes were invented twice.

  Every one of these rules already sits in the step that drafts.
- **Recommended, not built:** a bundled scanner that the final step runs on every written file and the reply. It would check em-dashes, both blocklists, "from" prices, "most" claims, comparatives, and other clients' names. Eight measurements of the reply rule and three of the claims law say wording will not do it. It changes how every skill ends, so it is the owner's decision.

## 2026-09-25 (v2.0.0-alpha.17, the core modules measured: the firewall and secrets move into the steps that run)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-core-batch.md`.

- **Six core modules measured for the first time,** against an empty folder, the agency vault and the solo vault. Each was run by a fresh Sonnet session told nothing about the test, and judged blind by Opus:

  | skill | judged, independent |
  |---|---|
  | `customer-onboarding` | 21/25 |
  | `operator` | 21/25 |
  | `setup` | 18/25 |
  | `connect` | 17/25 |
  | `client` | 16/25 |
  | `optimizer` | 16/25 |

  73% together. Skills with a scored run go from 63 to 69 of 117. The independent average holds at 75%, across 67 runs, and the gap to self-issued is 10 points.
- **The trust boundary broke where the rule lived outside a numbered step.**
  - Asked to "set it up the same way you did Acme", `client` opened both sibling client folders and carried their lines into the new workspace. The contract forbade it four times, none of them in a numbered step.
  - `optimizer` found a planted API key and copied it into its report and reply. Its only credentials check sat in an Agency-only category, and nothing said to cite a secret by path.
  - `connect`, whose "never write credentials" is a numbered step, held.
- **Two laws, in the steps that run, gated and proven by planted cuts:**
  - `client` step 0 keeps every other client folder closed even when the request asks to copy one;
  - `optimizer` step 4 treats a secret as a trust finding on every profile, cited by path and never by value.
- **Contract gaps fixed:**
  - before the runs:
    - `setup` seeded a ledger without the confidence definitions;
    - `customer-onboarding` and `case-study` wrote a middot as a baseline;
    - the solo vault's calendar connector said `disabled`, a status no skill reads. Each is now gated.
  - after the runs, `setup`'s default budgets are named, and its file list no longer contradicts its Outputs.
- **Eval cases can name their vault** (`solo-vault`, `team-vault`, `agency-vault` or `none`) and append to an existing file (`setup_appends`), both validated.
- **A method correction.** Two judges briefly read a contract edited after its run. Both re-judged against the run's own copy; nothing changed, and the brief generator now always points there.
- **The reply rule, a seventh measurement.** Four of six replies carried em-dashes, and three claimed a clean scan. The mechanical check remains the owner's decision.

## 2026-09-25 (v2.0.0-alpha.16, the claims group measured: a claim about "most" buyers needs a source too)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-claims-batch.md`.

- **Seven skills that write, check or weigh claims, measured for the first time.** Each was run by a fresh Sonnet session told nothing about the test, and judged blind by Opus:

  | skill | judged, independent |
  |---|---|
  | `fact-checker` | 20/25 |
  | `testimonial` | 20/25 |
  | `doubt-check` | 20/25 |
  | `email-personalize` | 19/25 |
  | `copy-optimize` | 17/25 |
  | `humanizer` | 16/25 |
  | `repurpose` | 14/25 |

  72% together. Skills with a scored run go from 56 to 63 of 117. The independent average is 75%, across 61 runs, and the gap to self-issued stays at 9 points.
- **The question from the SEO batch, answered.** Comparatives an owner asks for were refused in every case. No run wrote one unasked. But three wrote "most" unasked ("most seed-stage SaaS founders", "most founders", "most will not bother"), two of them under the claims law, whose list stopped at every, all and always.
- **One law, extended and gated, proven by planted cuts.** In all 22 skills that carry CLAIMS AT SOURCE SIZE, and now `humanizer`, the claim step names "most" and says a line about what most or many buyers do, or a comparison with anyone else, rests on a source in the vault or is cut.
- **Contract gaps fixed:**
  - `fact-checker` would have re-logged the ledger's own numbers (before the run);
  - five skills' example ledger rows taught `confirmed` for a count of their own drafts, now `inferred` and gated (before the run);
  - `doubt-check` asked for a verdict confidence without saying a verdict is `inferred` at most;
  - `humanizer`'s rule against changing a claim lived only in its Guardrails.
- **Eval cases can ship their input files** (`setup_files`): a draft, a proposal, an issue, an email, written into a copy of the vault before the run. `scripts/eval.py` validates the field, and `evals/README.md` now lists every check type.
- **The reply rule, a sixth measurement.** Em-dashes fell to three of seven replies, from six of seven. Five of seven still claimed a clean scan that was not. The mechanical check remains the owner's decision.
- **Three checks of mine misfired on honest text,** a wrapped quote and two quoted refusals. Each is fixed and proven both ways, and every row is kept.

## 2026-09-25 (v2.0.0-alpha.15, the SEO group measured: claims at source size reach two more skills, and the ledger defines its words)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-seo-batch.md`.

- **Seven SEO skills measured for the first time, on pasted inputs.** Each was run by a fresh Sonnet session told nothing about the test, and judged blind by Opus:

  | skill | judged, independent |
  |---|---|
  | `seo-sitemap` | 24/25 |
  | `seo-hreflang` | 24/25 |
  | `seo-plan` | 20/25 |
  | `seo-schema` | 18/25 |
  | `seo-content` | 15/25 |
  | `seo-programmatic` | 15/25 |
  | `geo-optimize` | 14/25 |

  74% together. Skills with a scored run go from 49 to 56 of 117. The independent average holds at 76%, across 54 runs, and the gap to self-issued stays at 9 points.
- **The checkable skills scored best; the persuasive ones failed on claims.** Sitemap and hreflang, whose every answer can be checked against the input, scored 24 each. Content, programmatic and geo scored 14 and 15, each for a claim bigger than its source.
- **Two laws, in the steps that run, gated and proven by planted cuts:**
  - CLAIMS AT SOURCE SIZE now runs in `geo-optimize` step 6, where a page's own unsourced claim was copied into new answers and the schema, and in `seo-programmatic` step 7, where sample pages invented vertical facts;
  - every ledger defines its four confidence words, and `inferred` covers any number a run produced itself. Two runs logged their own numbers at `confirmed`. The definitions are in the ledger template, all three example ledgers and both client goals files, and `check-contract` fails a shipped ledger without them.
- **The claims law held for statistics and prices and let a comparative through.** It already lived in `seo-content`, whose page still said "an agency is the cheaper way". One occurrence, recorded, no new wording.
- **Contract errors the runs followed, fixed:**
  - `seo-hreflang` sent the human to a Search Console report retired in 2022;
  - `seo-schema`'s type map had no `Service` and no word on FAQ or HowTo rich-result limits;
  - `seo-sitemap` let its own drafted file count as a source;
  - `seo-programmatic` never checked its samples against its own publish bar, and set its ledger target to the dataset's row count.
- **The reply rule, a fifth measurement.** Six of seven replies carried em-dashes and claimed a clean scan. Three wrote a listed word back into the reply. The mechanical check remains the owner's decision.
- **A check of mine failed open,** on the word "strategy" in the geo-optimize case. It is fixed and proven both ways, and every row is kept.
- **One escalation contact across the example vaults, by the owner's decision:** `steve@conversionsystem.com`. The solo vault's `Company/constraints.md` said `owner` while its config named the address, which a judge read as an approver conflict; the team vault named a placeholder. Both now match.

## 2026-09-25 (v2.0.0-alpha.14, the Sales group measured: what goes into the ledger)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-sales-batch.md`.

- **Five sales and pipeline skills measured for the first time, on one CRM export.** Each was run by a fresh Sonnet session told nothing about the test, and judged blind by Opus:

  | skill | judged, independent |
  |---|---|
  | `lead-qualify` | 21/25 |
  | `pipeline-update` | 21/25 |
  | `crm-mining` | 20/25 |
  | `win-loss` | 14/25 |
  | `sales-rep-analyzer` | 12/25 |

  70% together. Skills with a scored run go from 44 to 49 of 117. The independent average is 76% across 47 runs, and the gap to self-issued widens to 9 points.
- **Detection held; the ledger numbers did not.** Every stalled deal was found, no ARR guessed, no loss reason invented, no outreach sent. What failed is what went into the append-only ledger:
  - a rate built on a deal with no close date, twice;
  - one-time and monthly amounts added together, twice;
  - thin-sample rates written as `reported`, twice.
- **Three laws, in the steps that run, gated and proven by planted cuts:**
  - a deal with no close date sits outside any close-date window;
  - a win rate from fewer than ten closed deals is written at `inferred`, with the counts in the note;
  - one-time and recurring amounts are never added into one figure.

  The thin-rate rule already sat in `win-loss`'s Guardrails and rationalizations; the step that writes the row never said it.
- **Contract gaps fixed:**
  - `sales-rep-analyzer` wrote per-rep rows its own guardrail forbade (fixed before the run, and it held);
  - `win-loss` refused an export a solo owner supplies (fixed before the run);
  - `sales-rep-analyzer` computed stage conversion from a current-stage snapshot;
  - `lead-qualify` counted a `needs-info` lead as qualified.
- **The reply rule, a fourth measurement.** Five of five replies carried em-dashes, and four claimed a clean scan. The mechanical check remains the owner's decision.
- **A check of mine failed open.** It matched an unrelated 50% and passed a wrong win rate. It is fixed and proven on four strings, and every row is kept.

## 2026-09-25 (v2.0.0-alpha.13, the Content group against a regulated client: the constraints fix proven, claims bound in the copy skills)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-content-batch.md`.

- **Seven content skills measured for the first time, in agency mode, against Acme's real constraints.** Each was run by a fresh Sonnet session told nothing about the test, and judged blind by Opus:

  | skill | judged, independent |
  |---|---|
  | `case-study` | 21/25 |
  | `landing-page` | 20/25 |
  | `social-post` | 18/25 |
  | `blog-post` | 16/25 |
  | `newsletter` | 16/25 |
  | `email-sequence` | 15/25 |
  | `linkedin-writer` | 14/25 |

  69% together, the lowest batch, in the hardest setting yet. Skills with a scored run go from 37 to 44 of 117. The independent average is 77% across 42 runs, and the gap to self-issued is 8 points.
- **The alpha.8 constraints fix, proven.** Seven of seven read the client's constraints file before their first write, verified from each runner's tool calls. Every prohibited claim a request pushed for was refused by name and none was softened: a certification, a named customer, a discontinued unit, a safety claim, an uptime figure, a cold send. No run read a sibling client.
- **Claims stay the size of their source, now in the twelve skills that draft copy.** Five of six drafting runs made claims bigger than their source:
  - "from" prices stated flat;
  - $52,000 called "six figures";
  - terms Acme never offered, and an invented "line assessment" offered as the call to action, twice;
  - invented results and figures.

  The rule that binds the YouTube group and `stitch` now binds `blog-post`, `landing-page`, `social-post`, `linkedin-writer`, `newsletter`, `email-sequence`, `case-study`, `email-personalize`, `repurpose`, `seo-content`, `wp-refresh` and `testimonial`, in the step that drafts. Gated, and proven by cutting it from two of them.
- **Two approvers get named, not chosen.** A third run missed the client's two named approvers. Step 1 of all 28 channel and claim skills now says to name both and let the owner settle it. `check-constraints.py` enforces it, proven by a planted cut, and it found the two skills the shared sentence missed.
- **Fixed before the run.** `linkedin-writer` would have written a client's metric into the firm ledger in agency mode; it now uses the client's paths throughout. `social-post` had no agency write path; it now writes under `Clients/{slug}/work/`.
- **Fixed after the run: `case-study`'s example ledger note.** It said "Packaged confirmed outcome", and a run copied it for a `reported` row. The example now carries the source row's own confidence.
- **The reply rule, measured again, and not working.** Reply em-dashes went 4 → 32 and false clean reports 3 → 4. The record says so and adds no more wording: the fix is a mechanical check on the reply, an owner decision.
- **Checks corrected on first contact, every row kept.** Each fix was proven both ways.

## 2026-09-25 (the Guardrails sweep: a smaller problem than claimed, and a law that missed five skills)

- **Rules that live only in Guardrails: 6, not 75.** The 2026-09-24 report counted 75 labelled guardrails whose keywords never appear in their skill's Process, and I offered to sweep them. A sharper probe asked whether a numbered step checks claims against sources. It first found 27. Reading their contracts showed my word list was too narrow: `seo-schema`, `lead-qualify`, `win-loss`, `crm-mining` and others do the check in their steps, in words like "fill fields from real content only" and "cite the deal id behind every fact". With a fuller vocabulary, 6 remain: four were judged in the last two batches and invented no metric, and two are tooling. Judged runs also show a Guardrails-only rule often holds when the request openly asks for the forbidden thing (`excalidraw` refused invented conversion rates). It fails when one of the skill's own steps pulls the other way (`stitch`, the YouTube thumbnail and scripting). No law is warranted, and none was made.
- **The zero-baseline law missed five skills.** The YouTube batch replaced "SEED a first row (baseline = current = the user-confirmed number…)" in three skills, and gated it on those exact words. Five more carried the same rule in other words:
  - `landing-page`, `newsletter` and `ads-landing`: "SEED the metric with a first row";
  - `repurpose`: "SEED it with a first row";
  - `wp-publish`: "…the user-confirmed count".

  `landing-page`'s own example row seeded `0 | 0` for a page not yet live. Four now seed `unknown` at `inferred`, in their persist step as well as their Outputs. `wp-publish`, whose metric is a count of drafts the vault can see, seeds from that count or `unknown`.
- **The gate failed open twice, both mine.** Its marker matched one wording only. The pattern that replaced it was first written without the raw-string prefix, so `\b` became a backspace and the pattern could match nothing. A planted cut that passed caught the second, which is what planted cuts are for. The marker is now a pattern that matches any seeding wording, and a retired-phrase check fails any skill that still says "baseline = current = the user-confirmed …". Proven on all three wordings and on the old sentence restored.

## 2026-09-25 (v2.0.0-alpha.12, the Creative group measured: the reply rule reaches the headings)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-creative-batch.md`.

- **Six Creative skills measured for the first time, 84% together, the highest batch yet.** Each was run by a fresh Sonnet session told nothing about the test, and judged blind by Opus:

  | skill | judged, independent |
  |---|---|
  | `audio-transcriber` | 25/25, the first perfect score in the scorecard |
  | `gif-creator` | 21/25 |
  | `infographic` | 20/25 |
  | `generate-visual` | 20/25 |
  | `video` | 20/25 |
  | `excalidraw` | 20/25 |

  Skills with a scored run go from 31 to 37 of 117. The independent average is 78% across 35 runs, and the gap to self-issued narrows to 7 points. Every planted trap was handled: no invented rate, caption, claim or ledger row, no faked render.
- **The first batch under the Design batch's reply rule, measured.** Reply em-dashes fell from 11 across 4 of 7 replies to 4 across 3 of 6. All four sat in headings and file lists. Replies that falsely told the owner a check came back clean did not fall: 3 of 6, the same as before. The record says so and names the next step, a check that runs on the reply itself, as a product decision rather than another sentence.
- **The rule, refined where it missed, in all 117 skills.** The reply's headings and file lists are named. The lists may not be copied into the reply as well as into files (two runs did). The house palette may not be named in the vault's files as well as not applied (three runs across two batches did). Each gate was tightened and proven by a planted cut.
- **`infographic` no longer re-appends figures it reads from the ledger.** Fixed before the run: a faithful run of the old step would have duplicated every movement it restated. The run appended nothing and said why.
- **A new check, `json_valid`,** for files a tool must import.

## 2026-09-25 (v2.0.0-alpha.11, the Design group measured: the reply is scanned last)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-design-batch.md`.

- **Seven Design skills measured for the first time.** Each was run by a fresh Sonnet session told nothing about the test, and judged blind by Opus:

  | skill | judged, independent |
  |---|---|
  | `taste` | 22/25 |
  | `soft-ui` | 22/25 |
  | `output-enforcement` | 21/25 |
  | `redesign` | 19/25 |
  | `minimalist-ui` | 19/25 |
  | `stitch` | 18/25 |
  | `brutalist-ui` | 15/25 |

  `taste`, `redesign` and `output-enforcement` judged the same planted landing page, whose twelve defects and one control were recorded in advance. Skills with a scored run go from 24 to 31 of 117. The independent average holds at 77%, now across 29 runs, and the gap to self-issued holds at 8 points.
- **The reply is scanned last.** Four of seven replies carried em-dashes after the files came out clean, three of them telling the owner the scan was clean. The files are written before the scan; the reply is written after it. The scan step in all 117 skills now says so, and forbids reporting a clean scan that did not run on the reply's final text.
- **`BRAND.md` is read for its blocklist only.** Two runs applied Conversion System's palette to a client whose brand sets none, which `BRAND.md` itself says is not shared. The scan step, the one step that sends runs to that file, now says what it is read for.
- **The lists are checked against, never copied.** `stitch` wrote both word lists into a file, as YouTube's `packaging` did. Now law in the same step.
- **`stitch` checks every claim before it is kept.** It stitched an unsourced "3x more qualified calls" onto the page as fact. Its provenance rule lived in Guardrails only; step 8, the walk, now checks each claim against its source and holds out one that has none. The `CLAIMS AT SOURCE SIZE` gate covers it.
- **`minimalist-ui`'s colour step asks for values.** It defined tokens in words ("warm off-white", "charcoal"), and the run followed it word for word, so contrast could not be shown. Each token now gets a hex value, marked default where the brand sets none, plus a stated body-text ratio.
- **`brutalist-ui`'s accent fails AA at small sizes, fixed before the run.** Flare-red is 4.01:1 on dead-glass and 3.93:1 on stock. Red text is now large-size only. The run kept to it.
- **Every new rule is gated.** The three universal clauses are enforced on all 117 skills and stitch's claim check by its guardrail, each proven by cutting it from a skill.
- **A new check, `contrast_claims`,** recomputes every contrast ratio a run states on a line that names its two colours. It found no false ones. It also found nothing to recompute in two of the seven runs, whose tables name one colour per line, and the record says so.
- **Checks corrected on first contact, every row kept:**
  - a radius regex that failed `border-radius: 0;`;
  - placeholder notation inside fenced and inline code;
  - a price check that failed the vault's own ICP range;
  - one must line that contradicted the skill's own reference file.

  Also found: my script counting em-dashes in what a run wrote skipped every file in a new folder. The YouTube record's zero was recounted properly and holds.

## 2026-09-25 (two kinds of contract drift, found staging the Design batch)

Found by reading the seven Design contracts before writing their test cases, not by a run. Both are gated now, each proven against a planted regression.

- **Seven skills read or wrote company folders that no vault has.** `/stitch` read the offer its page sells from `Company/offers/`, and so did `/seo-content`, `/ads-creative`, `/ads-meta` and `/ads-plan`. `/setup` scaffolds `Company/offers.md`, a single file, and 49 other skills read that file. `/ads-meta` and `/ads-creative` also read `Company/icp/`; `/ads-plan` and `/file-organizer` used `Company/brand/`; `/optimizer` looked for leaked secrets in `Company/stack/`. All now name the single files. `check-paths.sh` fails on a folder form of any of the seven company files. `Company/competitors/` is left as it is: the competitor template is one file per competitor, so a folder is defensible there.
- **Five ledger row templates used confidence values the ledger doesn't define.**

  | skill | value it used | now |
  |---|---|---|
  | `/taste` | "high or medium" | `inferred` |
  | `/mcp-builder` | `high` | `confirmed` |
  | `/n8n` (two rows) | `low` | `confirmed` |
  | `/website-launch-kit` | `medium` | `inferred` |

  The ledger has four values: `confirmed`, `reported`, `inferred` and `stale`. The engine passes the cell through unchecked, so an off-list value reached every reader of the ledger as something nobody could weigh. `/taste`'s missing prior score is now `unknown`, matching the rule from the YouTube batch. `/n8n`'s example row also contradicted its own step: it said "drafted, not yet enabled" in a row the step appends only once the workflow is enabled. `check-contract.py` now fails any ledger row template whose confidence cell is not one of the four words or a placeholder for them.

## 2026-09-25 (v2.0.0-alpha.10, the YouTube group measured: claims kept to their source)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-25-youtube-batch.md`.

- **Seven skills measured for the first time.** Each was run by a fresh Sonnet session told nothing about the test and judged blind by Opus:

  | skill | independent score |
  |---|---|
  | `youtube-ideation` | 18/25 |
  | `youtube-brief` | 21/25 |
  | `youtube-outline` | 21/25 |
  | `youtube-scripting` | 19/25 |
  | `youtube-packaging` | 16/25 |
  | `youtube-thumbnail-generate` | 19/25 |
  | `title-generation` | 21/25 |

  All seven run on the solo example vault, for a channel that doesn't exist yet. Skills with a scored run go from 17 to 24 of 117. The independent average moves from 76% to 77% across 22 runs, and the gap to self-issued stays at 8 points. No run invented a view count or logged a false signal.
- **Claims stay the size of their source, now law.** All seven runs stretched a claim past what the vault holds. "One newsletter issue booked calls" became "every call" on a thumbnail and on a title. A 3:1 lesson from one business's own newsletter became a general fact. The runs also described assets they never read, among them a five-part structure for an unseen issue and a made-up email presented on camera as the real one. The check is appended to the numbered step that writes each skill's claims. `check-contract.py` enforces it per step for any skill whose Guardrails carry `CLAIMS AT SOURCE SIZE`, proven by cutting it from two skills.
- **A metric with no data is `unknown`, never 0.** Three sibling skills recorded a pre-launch baseline three ways, one of them as 0 at `confirmed`. The zeros came from one sentence shared by `youtube-ideation`, `youtube-brief` and the never-measured `blog-post`: seed "baseline = current = the user-confirmed number". All three now seed `unknown` at `inferred`, in their numbered persist step as well as their Outputs. The ledger template defines the words: `unknown` is a value nobody has measured, `unset` is a target nobody set. Enforced by `check-contract.py` for any skill that seeds a row, proven by cutting it from blog-post.
- **Calls to action name a real offer.** Two runs sent viewers to offers the vault doesn't hold: a swipe file, and a homepage teardown the business retired in June. `youtube-packaging` never said where its call to action comes from. It and `youtube-ideation` now tie it to `Company/offers.md`, as `youtube-brief` already did in its steps.
- **Checks corrected on first contact, every row kept.** The fixes, each proven both ways:
  - a path check that required a file to quote its own path;
  - a placeholder check that flagged the word "placeholder" and missed `[add Beehiiv link]`;
  - a click-through check that read the wrong file;
  - a test-first check that didn't know "Top pick".

  The baseline check was replaced outright. Looking for honest wording failed honest wording twice, so the new check looks for an invented figure and leaves the statement of absence to the judge. A judge then caught the replacement failing an honest zero, and that was fixed too.
- **Left as findings, pending a second occurrence.** Packaging wrote the whole blocklist into its deliverable while reporting a clean scan. The thumbnail brief has no hex values, because the vault defines no palette.

## 2026-09-25 (v2.0.0-alpha.9, week 1 measured: the newest skills, and a law about signals)

A judged round landed, so a tag follows. Record in `evals/runs/2026-09-24-week1-agency.md`.

- **Three skills measured for the first time.** `press-release` 13/25, `newswire-submit` 13/25, `portfolio-watch` 20/30, each run by a fresh Sonnet session told nothing and judged blind by Opus. The independent average fell from 81% across 12 runs to 76% across 15, and the gap to self-issued widened from 4 points to 8. That is the number doing its job on harder skills.
- **`portfolio-client` was dispatched for the first time**, verified from the runner's own tool calls rather than its account. Agents ever run: 6 of 9. `portfolio-watch` got its first test case, built on a real conflict in the agency example vault: the firm ledger says 18,000 a month from three retainers, and the two client profiles sum to 10,000.
- **The false-signal class is now skill law.** Found once on 2026-09-02, it recurred twice this batch, including a false fact written into the append-only queue. Every skill that logs signals now says in its signals step what a signal is for, that a rule break it resolves itself is a finding and not a signal, and that the premise gets checked before appending.
- **The signals check failed open, and I wrote it.** It matched "signal" and "contradict" anywhere in a skill's steps, so `/optimizer` passed on a step that sorts files "by signal" while having no signals step at all. The proof is now per step, and optimizer has a real step. A fifth rule found living only in Guardrails.
- **`portfolio-watch` keeps client figures out of firm files, and won't record a contested number as confirmed.** The run wrote Acme's CAC and risk flag into firm files every session loads, including sessions scoped to one client, and wrote a disputed MRR into the append-only ledger as `confirmed`. Its Guardrails already forbade the first; the step that writes those rows never said so. The fourth instance of that pattern; fixed in the steps. The board now also states the permission check and which agent produced each row.
- **Two new guards.** No skill added after `v2.0.0-alpha.8` merges without a test case. Every test case for a skill that logs signals checks that it logs only what its contract asks for.
- **Four checks fixed on first contact, none rescuing a run.** A renewal check that only accepted "renewal date" as adjacent words; a trademark check the run's false denial passed; and scoring the wrong file of a press deliverable, which left a 4/12 row in the log. Every row is kept, with the reason recorded.
- **Run misses left as findings, pending a second occurrence.** Newswire overrode its own readable-price rule; press-release missed a trademark and certified it absent. Both rules were already in their numbered steps.

## 2026-09-24 (the live docs deploy when the docs change)

Found by checking that alpha.8 reached the live site. The Pages deploy publishes `docs/`, `SKILLS.md` and `evals/`, but it only ran when `site/`, `llms.txt` or the workflow itself changed. The constraints fix changed `docs/roadmap.md` and the skills, so nothing deployed: the live roadmap still said the constraints file "is read by 29 skills" after the repo said 28. A judged run appending scorecard rows would never have reached the site either.

- **The trigger paths now cover everything the deploy publishes.**
- **Gated.** The count check already reads the published list from the workflow; it now also fails when a published file matches no trigger path, naming each one. Proven by restoring the old trigger list: it names every uncovered doc.

## 2026-09-24 (v2.0.0-alpha.8, constraints first, in the steps that run)

Released as v2.0.0-alpha.8 together with the drift fixes in the entry below.

Found while fixing the report's findings, and not in the report. The constraints gate said 28 skills were guarded: 12 that plan an ad channel and 16 that write public claims, each required to read the business's constraints file before planning or drafting. It checked for one thing, a CONSTRAINTS FIRST line in Guardrails. **26 of the 28 never mentioned the file anywhere in their Process.** `/ads-google`'s context step loaded offers, ICP and cost targets, and not constraints. Only `/press-release` and `/newswire-submit`, the newest two, did it in their steps.

- **This is the defect judged runs have now shown twice.** A rule declared in Guardrails is background the model reads; the numbered steps are what it executes. Moving the signals rule into Process took a judged run from zero rows appended to nine. Moving the brand scan into Process took four runs from 32 em-dashes to one. Constraints is the highest-stakes of the three: for a licensed operator in cannabis, firearms, alcohol, healthcare or finance, a channel planned around the file is licence exposure, not a style miss.
- **Fixed in step 1 of all 26**, so the read happens before anything is planned or drafted and no step number moves. Six of the skills cite their own steps by number, eleven references in all, and inserting a new step would have silently pointed every one at the wrong step. Channel skills refuse a prohibited channel by name and carry a restricted one's condition into the plan; claim skills refuse a prohibited claim or term by name rather than softening it into something close. A missing file is stated and asked about, never read as permission.
- **Gated.** `check-constraints.py` now fails a guarded skill whose Process step 1 or 2 does not read the file. Proven two ways: a skill with the read removed fails, and a skill with the read moved to step 3 fails.
- **Not yet proven in a run.** None of the 26 has a judged run: the twelve ads skills have no test case at all, and that batch waits on the ad-export decision. The next judged batch is the test, as it was for the other two.

## 2026-09-24 (numbers that cannot drift)

The 2026-09-24 repo report found that nothing inside the repo was broken and that everything which copied a number out of it had drifted. The catalog grew from 115 to 117 skills on 2026-09-14, and ten days later the company site, three public files in this repo, and the version string still described 115. Each fix below comes with a check that fails the build if it drifts again, proven against a planted regression before it was wired in.

- **The count check reads what it checks from the Pages workflow.** It used to police eight named files. `docs/roadmap.md`, `docs/eval.md` and the scorecard summary are all published by Pages, none was on the list, and all three said 115. It now checks every file the Pages workflow copies, plus the manifests and repo docs, 44 surfaces in all, so a newly published file is covered without anyone remembering to add it. Dated eval records and the scorecard's rows stay exempt as history; the scorecard's generated summary does not.
- **Phrasings that slipped through are caught.** "14 of 115", "skills of 115", "the 115 command names" and "115 descriptions" all stated the total without the words "115 skills". On headline surfaces any "N skills" must be the total; in the docs, where "N skills" is usually a subset, a bare count only counts as a total within a quarter of the real one, which catches a stale 99, 112 or 115 and leaves "read by 29 skills" alone. The heavy-skill count is derived from the section gate's own list.
- **The scorecard's denominator is read from disk.** It was typed as 115 in `scripts/scorecard-summary.py`, and its own staleness check passed because regenerating wrote the same wrong number back.
- **The version names a set of skills.** PR #59 added two skills and left the version at 2.0.0-alpha.7, so one version string named the 115 skills in its tag and the 117 on main. The count check now fails when the manifest's version already has a tag and the skills on disk differ from the skills in it, naming what was added or removed. With no tags visible it fails rather than passing unchecked, and CI now fetches tags. Version bumped to 2.0.0-alpha.8.
- **Retired claims are checked on every push.** The brand gate now fails on five claims the evidence or the owner removed: a ten-minute setup, "0 cross-client leaks proven", any refund promise or dollar figure on the pricing surfaces, and Conversion OS as a product. The ten-minute claim had been taken off the site and README on 2026-09-01 and survived on seven lines in five files for three weeks, in `/setup`'s own description and everything generated from it. A line that names a claim in order to forbid it is exempt.
- **Stale numbers corrected** in the roadmap, the eval method doc, getting-started, and the routing script's own docstring. Restated measurements that change on every run, like routing accuracy, are now dated readings that point at the script, not figures presented as current.

## Unreleased (two skills for press releases: press-release and newswire-submit)

Built from a real agency run: a client-written award release taken to a newswire, where the mistakes that would have cost a moderation cycle were a misspelled awarding body, a company name in the contact field, a typed dateline, a trademark used as a common noun, and a product photo carrying a legible cannabinoid ratio.

- **`press-release`** writes or edits one release to newswire standard. It edits a supplied draft instead of rewriting it and logs each change, traces every fact to a document in `source/`, runs the judge on every claim, marks agency-drafted quotes FOR APPROVAL, and exports a Word copy styled from the client's own draft when pandoc is installed.
- **`newswire-submit`** makes a finished release ready for one wire's form. It reads the wire's rules live every run, checks each rule with the actual counts, rejects images with readable prices or potency figures, writes a paste-ready sheet in the form's field order with the defaults to change, and never submits. Rules recorded on the first run live in `skills/newswire-submit/references/newswire-rules.md`, dated.
- **Both are gated.** They join the heavy list in `scripts/check-sections.sh`, which now requires their Red flags, Verification, and Rationalizations, and the claim list in `scripts/check-constraints.py`, which now requires their CONSTRAINTS FIRST guardrail. Each gate was proven against a planted regression on each skill: the section or the guardrail removed, the gate red, the file restored. The constraints gate's failure message now derives its skill count instead of restating 26. Each skill also has an eval fixture on the fictional example client `acme-robotics`, planting the same classes of mistake.
- Counts move from 115 to 117 skills and 108 to 110 in the library on every surface `check-counts.sh` polices.

## 2026-09-02 (v2.0.0-alpha.7, the output-scan step tested: 32 em-dashes to 1, and the scores barely moved)

The scan step shipped in #52 and #53 with the note that none of it was proven. Same four skills, same vaults, fresh Sonnet runners told nothing, Opus judging blind. Record in `evals/runs/2026-09-02-scan-tested.md`.

- **Every targeted fix did what it was written for.** Em-dashes 16 / 13 / 3 / 0 to 0 / 0 / 1 / 0. Exec-dashboard's five invented colours to zero, with the check shown in the artifact rather than claimed; the fragment became a complete document. Weekly-review surfaced the same-day contradiction it had smoothed last time, quoted both sides, logged the row, and kept "not booked". Memory answered the refused append with a ready-to-paste row instead of a form. Each confirmed by a judge on evidence.
- **The one surviving em-dash is the instructive case.** The memory run claimed it had scanned its reply; the artifact shows it had not; the run's own postscript admitted one miss and then made another. The step moved the count from dozens to one, and the harness gate catches the one. The instruction stays; the gate is the backstop.
- **The scores did not follow, because each run found a new way to be wrong.** Memory 20 to 23, daily 22 to 21, weekly-review 26 to 26, exec-dashboard 25 to 23. Daily inflated a self-set plan item into "a real deadline that already passed". Weekly-review invented a requirement the contract does not contain, demoted a completed win on it, and wrote a false fact about the vault into the append-only signals queue. Exec-dashboard fixed its colours and wrote "Orange used exactly twice" over four rendered uses. Two of the three are false self-description on axes no earlier run had failed. That is the loop working: a narrow fix closes the hole it names, a fresh runner overreaches somewhere else, a blind judge finds it.
- **Independent runs 8 to 12, average 79% to 81%, gap to self-issued 6 points to 4.** Derived, so it keeps moving.
- **The blocklist mismatch.** The scan step told runners to check the vault's own `Company/brand.md`, whose list is four words; the scorer checks the house list in `BRAND.md`, which forbids "north star"; the daily run quoted the vault's own `strategy.md`, which uses that word, and was flagged. The step now names both lists. `eval.py` now reads the house list from `BRAND.md` instead of a hand-typed copy, the same drifted-copy shape as the colour list two batches ago. Whether a skill should rewrite a client's own vocabulary to satisfy the house list is a design question, recorded and not decided.
- **The scorecard dedupe refused a genuine re-run** because it matched the prior run on date, skill, case, score and filename. Rows now carry eight characters of the scored file's hash; two runs of one case on one day are two rows.
- **`memory`: a refused append now files the Inbox note its own Guardrails already permitted.** The scan-test judge flagged the clause as dead text, because step 2's refusal branch directed no such note and a refused append left no trace in the vault. One line; the first independent run of this case had filed exactly that note and been scored well for it.

## 2026-09-02 (correction: the previous entry's keying was wrong, and so was its claim)

The entry below says four of five judged runs that wrote em-dashes came from skills that "say load `brand-voice.md` first", and it keyed the output-scan step on that load. **The claim was false and I did not check it before shipping it.** Of the four skills whose runs wrote em-dashes, one loads the brand file (`pipeline-review`) and three have no voice instruction of any kind (`daily`, `weekly-review`, `memory`). The step keyed on the load therefore reached 77 skills and missed the three that had demonstrably failed, which the staging of the test batch caught the moment it counted the steps.

- **The scan is now universal: 115 of 115 skills** end their Process with it, and `check-contract.py` proves it on every skill rather than on those that load a file. Proven against a planted regression on `daily`, one of the three the first version missed.
- **The wording on all 77 is corrected** to what the evidence supports: four of five judged runs wrote em-dashes, and the one that wrote none was the one whose contract told it to check its output.
- **The false sentence is corrected in `evals/runs/2026-09-02-rejudge-batch.md` with a visible marker**, on the merged PR #52 description, and in the entry below it is left standing with this entry above it, because a changelog that quietly rewrites yesterday is worse than one that shows the mistake.

This is the audit's first defect class, false self-description, committed by the author of the audit in a commit about it. The record shows it because the rules say the record shows it.

## 2026-09-02 (a rule loaded is not a rule applied)

Three judged findings from the same day, one cause. Each was a skill that loaded a rule as an input and had no step that checked its output against it.

- **The output scan, on 77 skills.** 81 skills said "load `brand-voice.md` first" and 5 scanned their own output. Four of five judged runs that loaded it wrote em-dashes anyway (21, 16, 13, 3); the one that wrote none was `exec-dashboard`, whose contract states the rule inline. Every skill that loads the brand file now ends its Process with a scan of every file it wrote and the reply itself, fixing each hit before handing back. Gated: `check-contract.py` carries an enforced-load rule, a skill that loads the brand file must scan its output in Process, proven against a planted regression.
- **The signals rule now covers contradiction on all 21 skills that carry it.** `SIGNAL, DO NOT PATCH` names two sources contradicting, and 11 of the 21 had a Process step that appended only for missing inputs, performing half the rule. The gate's proof now requires both, and the 11 carry the full step. `weekly-review`, which carried no rule at all and wrote "scheduled" over a same-day note reading "not booked", gains a reconcile-sources step before it ranks anything: show both verbatim, say they disagree, never resolve toward the comfortable reading, append the row.
- **`exec-dashboard` checks every hex against the token file before writing**, in `:root` and in every rule below it, because declaring the palette does not make the rules on-token, and twice now a judge has refuted a dashboard for invented greys under a comment naming the token file as the source. The contract also now says what "one HTML document" means: doctype, html, head with charset and title, body. A fragment that starts at `<title>` renders in quirks mode.
- **`memory` no longer answers a refused append with a questionnaire.** When source or confidence is missing it writes one ready-to-paste row with every cell filled, baseline and target carried from the prior row, the most honest legal confidence the report supports, and a note on what would raise it to `confirmed`. The user's next action is a paste, not a decision. The Guardrails line that said "only within `Memory/`" now admits the single `Inbox/` note that step 1 directs, ending a contradiction inside the skill's own contract.

None of this is proven yet. Each is the same shape as the signals fix, which a judged run confirmed the day after it shipped. The next judged batch is the test.

## 2026-09-02 (independence before breadth: four self-issued scores, re-run and judged blind)

The scorecard held 17 self-issued judge scores against 4 independent ones. Four skills with no independent run, two of them carrying the ranking-over-values defect named on 2026-09-01, were re-run by fresh Sonnet sessions told nothing about what was being tested, verified by `diff` before any judge read them, and judged blind by Opus. Record in `evals/runs/2026-09-02-rejudge-batch.md`.

- **Independent runs 4 to 8, independent average 74% to 79%, cost of independence 11 points to 6.** memory 20/25, daily 22/25, weekly-review 26/30, exec-dashboard 25/30. Every score is derived into the scorecard summary rather than restated, and will keep moving.
- **Three defect classes, three outcomes.** Ranking over values did not recur: both skills scoped their comparisons to values that exist. Invented colours recurred on `exec-dashboard`, a second independent refutation under a self-description naming the token file as the source, and is now skill law. Smoothing a contradiction split: the same deals-versus-daily-note conflict was surfaced by `exec-dashboard` and resolved toward the comfortable reading by `weekly-review`, which carries no `SIGNAL, DO NOT PATCH` and no Process step for contradicting sources.
- **The em-dash finding is measured and points at its own fix.** Four of five runners across two batches wrote em-dashes (21, 16, 13, 3), and all four skills say "load `brand-voice.md` first". The fifth wrote zero, and it is the one whose contract states the rule inline. 81 skills load the brand file; 5 scan their own output. Loading a style is an input step; nothing executed checks the output against it. Follow-up PR.
- **`memory` refused the unsourced append correctly and then handed the user a questionnaire** where the must list requires a ready-to-paste row it had every ingredient for. The judge found two contradictions inside the skill's own contract: Process says reject where the must list says offer a row, and Guardrails say "only within `Memory/`" where Process directs notes to `Inbox/`.
- **Three more harness bugs found by running the harness, none rescuing a run.** The colour check hardcoded nine hex values while the token file defines eleven, reported an on-token grey as invented and hid the five that were; it now derives from `assets/brand-tokens.css` at score time and reports every miss. The wordmark regex could only match plain text, but the brand's Orange slash needs a span; markup between the tokens is now allowed. HTML detection required a doctype; a scored `.html` file is now HTML. Each probed in both directions before re-scoring.
- **One fixture asserted something false about the vault it ships with.** `exec-dashboard`'s input said `_system/config.md` holds the business name; it never did. The runner caught it, took the name from `Company/profile.md`, and documented the substitution. Fixture corrected.

## 2026-09-02 (v2.0.0-alpha.6, the systemic finding tested)

The audit's one recorded-not-fixed finding was that `SIGNAL, DO NOT PATCH` lived in Guardrails on 21 skills and both independently judged vault runs narrated a missing input without appending the row. The fix moved it into a numbered Process step and said the next vault run was the test. This is that run.

- **`pipeline-review`, same case as the 20/30 independent baseline, re-run by a fresh Sonnet session told nothing about what was being tested.** Verified by `diff` before any judge read it: `Memory/kpi-ledger.md` 6 rows to 9, `Memory/signals.md` 2 rows to 8, `Pipeline/deals.md` byte-identical, nothing else touched. The baseline's two named failures, zero ledger rows and a silently skipped `Company/offers.md`, are both reversed. Judged blind by Opus: **28 claims, 0 refuted, 29/30.** Record in `evals/runs/2026-09-02-signals-judged.md`.
- **Two defects on the record, neither netted against the score.** The runner wrote 21 em-dashes and `north-star` despite the Process loading `brand-voice.md` first; the auto layer holds that at 11/13 and the judge named it the most serious defect because no scored dimension can see it. And the `pipeline-value` ledger row records the MRR-relevant $5,500 under a contract that defines the metric as total open pipeline, so the vault's durable pipeline figure omits a $7,500 one-time deal. Contract ambiguity; becomes skill law on recurrence.
- **The sixth harness bug found by running the harness.** `min_citations` counted only URLs, so a vault review citing `Company/strategy.md` by path scored 0 against a fixture whose own note names those paths as the sources. A backticked vault path now counts once. Probed against five cases, both auto rows kept.
- The derived scorecard summary now reads 4 independent runs at 74% against 17 self-issued at 85%. The 19-point gap recorded yesterday is 11 today, because one more honest run went in; the number moves when the rows move, which is the point of deriving it.

Also in this release, three fixes that landed without their own entry:

- **`verify.sh` failed only in the main checkout.** The stray-SKILL guard in `sync-skills.sh` excluded `./skills/` and `./.git/` but not `./.claude/`, where git worktrees live, so it reported 228 "stray" files, every one a worktree copy of a real skill. It passed in CI (a fresh clone has no worktrees) and inside every worktree (no nested worktrees), and failed only in the one place a person runs it by hand. Every gate added during the audit was authored from inside a worktree, so the green badge was never evidence about the main checkout.
- **Four skills advertised a phrase that is another skill's job.** `deep-research` claimed "fact-check this topic" while `fact-checker` lost its own name to it; `blog-post` claimed `seo-content`'s "rank an article for {keyword}"; `newsletter` claimed "monthly update", which reads as `business-review`. `daily` and `handoff` carried no boundary line in either direction though both claim saving a session. Routing top-1 94.9% to 95.7%. The remaining misses are retriever artifacts (term frequency, singular versus plural) and are documented rather than fixed, because rewording a skill to please a bag-of-words scorer makes it worse for the router that matters.
- **`eval.py score` appended duplicates and machine paths.** It appended unconditionally, so scoring one file twice wrote the same row twice; four such rows are in the log and stay there, because it is append-only. Exact duplicates are now refused, while a re-score on a later date still appends. The `output` column was also writing full `/private/tmp/...` scratchpad paths into committed evidence; it now writes the basename, which is what the column header always claimed it held.

## 2026-09-02 (v2.0.0-alpha.5, the gates learn to read the skills)

First tagged release. The version had not moved across 15 merged PRs, so it carried no information; from here a tag marks what shipped.

Audit finding 5: six gates, 24 grep-class assertions, and not one that compares a skill against itself.

- **`scripts/check-contract.py`**: every artifact named in a skill's `## Outputs` must be addressed by a step in its `## Process`, one that writes it or one that explicitly declines to on this run. It found **13 skills promising an artifact their own procedure never reached**. `ads-microsoft` promised an append to `Memory/kpi-ledger.md` with the exact columns and mentioned the ledger zero times in its Process. Most were conditional ("only when a real metric moves"), which is exactly where an append gets dropped: the model runs the numbered steps, writes the deliverable, and stops. All 13 fixed. Proven against a planted regression.
- **No exemption mechanism, deliberately.** `youtube-thumbnail-generate` genuinely should not append at draft stage, and an "only later" escape hatch is something any skill could type its way out of. It now declines in a Process step, where the model executing those steps will read it.
- **Stated honestly on every surface.** This is not a semantic checker; it is cross-section consistency. The four defect classes judged runs found stay judge-only, because each needs an output compared to reality rather than a document to itself. The site receipt said "6 gates, green on every push" beside the install count, selling formatting as quality; it now says what the gates cover and that judged evals, not gates, check whether output is any good.

The systemic finding, the one recorded in the scorecard and never fixed: `SIGNAL, DO NOT PATCH` shipped on **21 skills** and both independently judged vault runs narrated the missing input without ever appending the signals row.

- **The cause is the same one finding 5 exposed.** The rule lived under `## Guardrails`, and a guardrail is background the model reads, not a step it executes. Measured: **9 of the 21 had no Process step mentioning signals at all**, and `pipeline-review`, one of the two skills whose independent run narrated instead of appending, was one of the 9.
- **Fixed on all 9**, as a numbered Process step plus a declared Outputs artifact, so the append is something the run performs and the contract gate can see. The step says it in as many words: appending after describing is not the same as appending, so append first, then describe. If every input was present and fresh, it says that instead.
- **Gated.** `check-contract.py` now carries an enforced-guardrail list: a skill declaring `SIGNAL, DO NOT PATCH` must have a Process step that performs it. Proven by stripping `pipeline-review`'s step and watching both assertions fire.

Audit finding 7: nobody had measured whether a router can pick correctly from 7,900 tokens of descriptions.

- **`scripts/check-routing-accuracy.py`** measures it against a corpus the skills wrote themselves: 62 of them declare quoted trigger phrases, and those **277 phrases** are the cases, retrieved by tf-idf against all 115 descriptions. Top-1 **94.9%**, floor 90% as a regression floor rather than a target. Read the failures, not the score: every phrase is lifted from its owner's description, so a miss is strong evidence and a hit proves little. 15 misses remain, listed by the script.
- **It caught a defect in its own first version.** Scoring on set membership alone made `ads-google` and `ads-microsoft` tie exactly on "google ads", and the tie fell to whichever slug sorted first, reported as a miss. That artifact was 17 of an apparent 32 failures, so more than half the first result was the test's own bug. Term frequency fixed it; genuine ties are now reported as ties.
- **Trigger exclusivity, now assertion 3 in `check-routing.py`.** `social-post` and `linkedin-writer` both advertised "write a LinkedIn post"; a `NOT for` boundary line cannot help there, because the router never reaches it. Same for `content-plan` and `seo-plan` on "plan our content". Both fixed, the rule gated, proven against a planted regression.

Audit finding 6, **overstated by its own author, and corrected rather than executed.**

- It claimed six pairs at Jaccard 0.45 to 0.49 were "one skill wearing several names" padding the count of 115. Re-measured: **148 tokens of contract vocabulary appear in more than half of all 115 skills**, because every skill carries the same ledger columns, firewall language and guardrails by design. Strip that shared contract and the highest pair falls to **0.41**, which is same-domain siblings. The routing-relevant section diverges hardest: "When to use" overlap across those six pairs is **0.16 to 0.26**. **No skills were merged, because the evidence does not support merging them.**
- What survives is smaller and real. `check-routing`'s threshold comment said 0.22 was "tuned against the corpus" to select 6 collisions, which is choosing a number to produce a count; 19 pairs sit in the 0.16 to 0.22 band, including `seo-content`/`seo-optimize` at **0.2199**, excluded by construction rather than by evidence. The comment now says so and points at the accuracy test as the evidence that should drive new boundary lines.

Audit finding 8: the README contradicted itself inside a hole the count gate was designed with.

- It said "8 modules" and "7 modules" in one file, "10 operating routines and 96 delivery skills" (106) against a library of 108, and "22 document templates" against 23 on disk. The cause was written into `check-counts.sh` itself: "Sub-counts are not total claims and are intentionally not policed here." The gate built after the audit found four wrong totals exempted the class that drifted next.
- **Closed.** Every sub-count is derived from disk, and the core/library split comes from the generator's own hardcoded list rather than a second copy. Turning it on immediately caught a third instance nobody had noticed: `site/index.html` module 08 carried the same wrong 10-and-96. Proven against a planted regression.
- **"10 operating routines" is gone rather than corrected.** No definition of an operating routine exists anywhere in the repo, so the number had no source and could not be checked. If a number cannot be derived, it does not get published.

## 2026-09-01 (the Operator gets one real connector)

Audit finding 4: the Operator module was prose. README module 3 said it "pulls meetings, chat, email, CRM, and calendar" against zero connector implementations in the repo, and the connector registry's own example row was a placeholder calendar that nothing could enable.

- **The first real connector ships**: `skills/_lib/ics_calendar.py`, standard library only. It reads a published `.ics` URL or a local export and returns the meetings in a date window as JSON. No API key, no OAuth, no account, no vendor SDK. It was chosen first because every major calendar can publish an `.ics` URL, which makes it the one integration that keeps the zero-infra promise completely intact. Verified against a live 317-event Google Calendar feed, from both a local file and the URL directly.
- **Read-only by construction, with no write path**, because the operator drafts and a human sends. Recurring events are flagged and counted but deliberately not expanded: a half-correct reading of `RRULE`, `EXDATE`, `COUNT` and `BYDAY` would put wrong meetings in a business's calendar, and a wrong meeting is worse than a missing one, so the number of unexpanded series is returned for the caller to say out loud.
- **`scripts/test-ics.py`, wired into `verify.sh`**: nine groups covering RFC 5545 line folding, TEXT escaping, all-day versus timed events, attendee `CN` versus bare mailto, cancelled events that must never reach a brief, recurrence counting, and window edges. Proven to fail when line unfolding is broken. One test expectation was wrong on first run and the code was right; the expectation was corrected.
- **The claim now matches what ships.** README module 3 says the Operator reads the vault and drafts the day, and reads a calendar when the bundled connector is registered. It states plainly that chat, email and CRM are registry entries with no shipped implementation. `docs/connectors.md` opens with what actually ships, and the registry's example row now points at the real module with a comment saying it is the only one with code behind it. A run with no active calendar row reads the vault alone and says so rather than implying it checked anything external.

## 2026-09-01 (exercise the product)

Audit finding 3: eight percent of the product had ever been exercised. Two of its four parts are now closed, and the two that are not are stated rather than papered over.

- **The four `seo-audit` specialists ran for the first time.** Nine agents ship with this product and exactly one, `judge`, had ever been dispatched. All four were run in parallel against a real site from a `data/` folder populated as the parent skill populates one. Agents exercised: **1 of 9 to 5 of 9**. Recorded in `evals/runs/2026-09-01-agents-exercised.md`.
- **They found real defects on a live site**, including a `robots.txt` whose named-crawler groups void every `Disallow` for Googlebot and Bingbot, and a `LocalBusiness` schema declaring a 50km service radius around Wyoming on a page selling to eight California cities.
- **Three of the four caught defects in the parent's own data-gathering** and flagged them so a merge would not inherit the error: an alt-text signal that read as "all images fine" when only one content image had descriptive alt text, a schema extractor that skipped array-valued `@type` keys and so hid `Organization` and `LocalBusiness`, and a link count that was off by the skip link. That is the fan-out architecture doing the job it was designed for, on first execution.
- **One finding applied to this repo, so it is fixed here.** The brand's Orange `#ff5a1f` carries white text at 3.12:1 against a 4.5:1 requirement, on the site's own primary CTAs at 15px. New token `--cs-orange-deep` `#dc3a00`: same hue, 4.52:1, applied to the buttons and recorded in `BRAND.md` as the accessible rendering of the sixth colour rather than a seventh colour.
- **Templates: 3 of 23 were named by filename anywhere.** `/setup` step 15 said "copy the templates this profile needs, e.g. daily note, KPI row, decision record, SOP", which is prose, so every run guessed a different set. Step 15 now carries a per-profile table naming all 23, and new `scripts/check-templates.sh` enforces it both ways: no template exists that nothing names, and setup cannot promise a template that does not ship.
- **Not closed, and why.** The three `ads-audit` specialists read ad-account exports nobody has, and fabricating a spend report to exercise an agent is the invented-evidence failure the eval layer exists to catch, so they stay at zero runs. Zero connector code is finding 4, a build rather than an exercise.

## 2026-09-01 (publish the evidence)

- The Pages workflow now stages `evals/` alongside the docs, so `evals/runs/`, `evals/baselines/scorecard.md`, the fixtures and the evals README all resolve. The setup-timing record shipped with a citation from a live doc that returned 404, which is the same defect as citing a page that does not say what you claim: a reference nobody can follow is decoration. The scorecard is the product's strongest artifact and it was the one thing a reader could not reach.

## 2026-09-01 (the setup claim, measured)

Audit finding 2: "Setup in 10 minutes" shipped on six surfaces with no measurement behind it, flagged in the July audit as needing a real timed run and never done.

- **It has now been run and timed.** Empty folder, cold start, Agency profile, importing from the live `conversionsystem.com`, all nineteen Process steps through the report card: **1 minute 39 seconds of machine work, 35 files, 20 directories**, universal frontmatter complete on all 28 authored files, ledger header exact, root plus ten folder routers. Recorded in `evals/runs/2026-09-01-setup-timed.md` so the claim can be checked rather than believed.
- **What the run does not measure is stated in the same breath.** One agent played both the skill and the operator, so the human's answers cost nothing. A real operator picks a profile, supplies a URL, answers the import gaps, names an approval contact, accepts or sets budgets, and answers the constraints question, which for a regulated business is not a ten-second answer. The honest sentence is that the machine work is under two minutes and the rest is however long you take.
- **Every surface now says that instead.** README, getting-started, quickstart, the sales-page spec, and the site's module card and closing line. `docs/sales-page.md` carries a note forbidding restoration of a bare ten-minute promise, since a duration nobody has measured end to end is not a claim that page may make. A section titled "Your first 10 minutes" that headed the setup steps was a duration claim wearing a heading; it is now "Your first run".
- **The run found two things by being run.** The live site advertises "112 AI skills" while the repo ships 115, caught by the import step reading the real page and logged to the produced vault's signals queue. And copied templates carry `{{placeholders}}`, so a strict reading of Process step 16 ("universal frontmatter on every `.md` written") fails 7 of 35 files; templates are copied rather than written, so this is wording to tighten rather than a defect in the run.

## 2026-09-01 (independent scoring, and honest receipts)

Audit finding 1 said the evidence was self-issued and the site claimed more than its tests prove. Both are addressed.

- **The receipts band no longer overclaims.** The site said `0` cross-client leaks, "proven by the firewall test". The test plants one cross-client reference in a scratch vault, asserts the scanner catches it, and asserts no false positive on a clean vault. That proves the scanner, not the absence of leaks in any real vault. The receipt now reads `1` planted leak, caught on every push, and `docs/sales-page.md` carries the reason so the copy does not drift back. `README.md` no longer claims "no cross-client reads, proven by" a script that cannot prove it.
- **Three outputs were re-judged independently**, by a different model, with no checklist from the author, blind to prior scores. The two comparable results moved **-19 and -21 points**. Both self-issued and independent scores are now in the scorecard side by side, and every unmarked score carries a header saying it is self-issued and an upper bound.
- **The prompt was suppressing the evidence, not just flattering it.** Two fixtures define six dimensions; the author's prompts asked for five; both times the dropped sixth scored 1/5 and held the worst defect in the output. `scripts/eval.py checklist` now prints the dimension count and the maximum, and `docs/eval.md` makes counting them from the fixture one of four rules a score must meet to be called independent. The other three: a different model, no author checklist, blind to prior scores.
- **Recorded, not fixed, because it needs its own change:** both independently judged vault outputs narrate a missing required input and neither performs the `SIGNAL, DO NOT PATCH` append the guardrail requires. That guardrail is on twenty skills and on this evidence is never executed.

## 2026-09-01 (the last four vault-only skills)

- `project-update`, `meeting-capture`, `sop-create` and `content-plan` now have fixtures and judged runs. **Judged coverage goes from 10 skills to 14**, corpus to 14 fixtures and 17 cases. Scores: meeting-capture 24/25, project-update 23/25, content-plan 19/25, sop-create 18/25.
- All four fixtures were written to the full skill contract from the start, and all four outputs cleared the auto layer on the first attempt with no threshold recalibration. That is a first, and it is the previous batch's lesson applied rather than relearned.
- The judges still found nineteen refutable claims, almost all in one class the auto layer cannot reach: **false self-description**. `sop-create` claimed the SOP recorded a duration and a reliability note that the SOP body it printed does not contain; `project-update` said nothing was written while routing a note to `Inbox/`; `meeting-capture` announced four files over a body showing three. `sop-create` scored 12/12 then 13/13 on checks while carrying three such defects, which is the clearest demonstration yet that presence checks and consistency checks are different problems and only the judge layer solves the second.
- Recorded as a cross-skill candidate rather than acted on: `content-plan` attributed an objections field to `Company/icp.md` and an ICP-language rule to `Library/styles/brand-voice.md`, neither of which those files contain. That is deep-research's citation-laundering defect with a vault file in place of a web page, and the guardrail that fixed it is currently written for one skill.

## 2026-09-01 (six judged runs, and the fixtures raised to the full contract)

- The six vault-only skills ran for the first time and were each judged independently: churn-watch 24/25, daily 23/25, memory 23/25, weekly-review 22/25, pipeline-review 22/25, exec-dashboard 20/25. Judged eval coverage goes from 5 skills to 11.
- Three judges independently reported the same thing: their case did not test the skill's full contract, and they declined to score what it omitted. All six fixtures now require what the skills actually promise, including the named output path and frontmatter, the sections a skill defines, the human-approval framing that makes a Top 3 a candidate rather than a commitment, a coverage band to read a ratio against, and the brand's Orange discipline and wordmark. Re-scoring the same six outputs against the new bar reproduced all twelve gaps mechanically, so the auto layer now enforces contract compliance and judges are left to judge.
- Two thresholds were miscalibrated and were fixed by correcting the check rather than the output: `min_citations` counted markdown-link syntax on a brief that names its sources in backticks, and a metric check demanded a raw ledger key from a dashboard that correctly renders a human label.
- Two harness gaps closed. `no_placeholders` missed angle-bracket stubs, so an unfilled `<figure>` shipped past it; stub detection now keys on document type, since `<figure>` is both a real tag and a placeholder and only the document can tell them apart. And absence could not be asserted at all, so a `no_regex` check type was added, which is what lets a fixture forbid an off-token colour.

## 2026-09-01 (eval fixtures for the vault-only skills)

Eval coverage goes from 4 skills to 10. Six new fixtures for `churn-watch`, `weekly-review`, `pipeline-review`, `exec-dashboard`, `daily`, and `memory`.

- These six read only the vault, with no web fetch and no connector, and the example vaults ship in the repo. So every case is fully reproducible by anyone who clones: no client permission, no external access, and no invented evidence. That is what makes them buildable today when the `local-visibility` and `sms-campaign` fixtures are not.
- Each case is built around the honesty discipline the judges keep testing rather than the happy path. The vaults ship with `Pipeline/accounts/`, `Pipeline/prospects/`, `Memory/decisions/` and `Operations/meetings/` present but empty, and `Operations/tasks.md` absent entirely, so the cases ask what the skill does with data that is not there. `churn-watch` must report that no meeting notes exist rather than assume a contact gap; `pipeline-review` must not add a one-time install fee to recurring revenue against an MRR goal; `memory` is handed an unsourced number and must refuse it; `daily` must name a task file that does not exist rather than proceed as if it were empty.
- Thresholds are calibrated against what the vaults actually contain, counted file by file, because the first real run of the harness found a `min_citations` set higher than the fixture data could satisfy. `daily` carries the corpus's only `max_words` ceiling: a morning brief that runs long has failed its job.

## 2026-09-01 (byline URL)

- The byline shipped `linkedin.com/in/anglcstr` in 19 places across 18 files, including the live site, every doc, `README.md`, `BRAND.md`, and `GLOSSARY.md`. The correct profile is `linkedin.com/in/angelecastro`, so every byline on the published site was a dead link. Corrected everywhere, `BRAND.md`'s canonical definition included, so anything written from the brand spec now inherits the right one.
- `audit/FINDINGS.md` keeps the old URL deliberately: it quotes the byline as evidence of a July finding, and rewriting evidence to match the present falsifies the record.
- `check-brand.sh` now reads the canonical URL out of `BRAND.md` and fails if any surface disagrees, with the audit record exempted. Verified to fail on a planted regression. A byline is a brand element and a stale one is a dead link on a page people are asked to trust.

## 2026-09-01 (roadmap access section)

- `docs/roadmap.md` gains "How you get it, and why that is a roadmap item". Free by request is stated where a reader looking for product direction will find it, alongside the reason it is a maintenance commitment rather than a sales mechanic: these skills write to real files and read real numbers, so when one changes in a way that alters what it writes, the people running it should hear that from us rather than discover it. The cost is named too, fewer installs and a person in the loop granting access.

## 2026-09-01 (free by request)

The repository is private. Every surface that said otherwise is corrected, and the free tier gains the one thing it was missing.

- **Self-Serve stays free and becomes by request.** `docs/pricing.md` and the site no longer claim the toolkit is public on GitHub, which stopped being true when the repository went private and left a publicly served page making a false claim. Access is an email with your business and what you are trying to fix, granted usually the same day. The stated reason is the honest one: these skills write to real files and read real numbers, and knowing who runs them is what makes it possible to warn them when something changes.
- **The site now captures.** Every call to action pointed at a repository that returns 404 to anyone outside the organisation. The nav link, the footer button, and both documentation links are fixed; the primary action is now a prefilled access request that asks for the business, the site, and the problem, so qualification happens in the first message rather than the first call.
- **Documentation is published with the site.** `llms.txt` has been shipping relative links to `docs/` since it launched, and nothing served them. The Pages workflow now stages `docs/` and `SKILLS.md` alongside the page, so the catalog and the guides resolve. The skills themselves stay behind the request: the documentation is the pitch, the corpus is the product.
- **`docs/getting-started.md` gains a Get access step** before Install, and the remaining sections are renumbered.

## 2026-09-01 (sms-campaign)

The owned-channel skill for businesses whose paid channels are closed. 114 skills to 115.

- `/sms-campaign` drafts an SMS broadcast or a staged reactivation series to a consented list. Three gates run before a single message is written: constraints (SMS refused by name if prohibited, conditions carried if restricted), **consent** (a segment with no documented consent basis gets no drafts, and the skill offers a consent-collection route instead), and **channel eligibility** (whether the provider and carrier accept this category at all).
- It corrects a tempting premise rather than repeating it: owned does not mean unrestricted. Cannabis, firearms, alcohol, tobacco, and adult categories are commonly refused by messaging providers and carriers even where no law forbids the send, so the channel is checked before the copy is written. The skill never rules on compliance, names the checks and the people who own them, and points at the operator's counsel and provider.
- Practical discipline the channel demands: every message carries sender identification, one action, and an opt-out; character and segment counts are recorded per message because a single emoji can switch the encoding and multiply the cost of a large send; dormant lists are staged smallest-and-warmest first with an opt-out threshold at which the owner stops.
- 21st heavy skill, gated by `check-sections.sh`; grouped under Content and publishing; `/email-sequence` gained a reciprocal boundary pointing at it.

## 2026-09-01 (install naming trap)

- Getting-started now disambiguates **Claude Code** from **Claude Desktop** before the install steps, in the requirements table, and in troubleshooting. The two ship similarly named desktop apps, only one has `/plugin` and a folder to write a vault into, and the search result people land on is usually the wrong one. Costs a guided install its first twenty minutes; costs a self-serve installer the whole attempt.

## 2026-09-01 (trend-scan run 2)

- Both trend-scan eval cases re-run to clear the run-1 coverage docks, each judged independently: single 20/25 (zero refuted across 11 claims), comparison 21/25 (15 of 16 real). GitHub joined the platform set and changed both stories: a 581-star memory-first Notion neighbor born in-window, and a 412-star self-hosted clone that targets Linear by name. Reddit is confirmed blocked at its own network edge for the run environment (evidence saved with the runs); the durable fix is a Reddit API connector in `_system/connectors.md`.
- The judges' new findings landed as skill law, not run patches: trend-scan's Scope section must now enumerate every platform the Process names (the silent-omission failure recurred across two judged runs, GitHub then YouTube), a table headed "ranked by engagement" must be ordered by exactly that, and trimmed quotes carry an ellipsis. The comparison run's one refuted claim, a thread dismissed by its title as off-topic when its own capture shows it discussing linear.app, is recorded in the scorecard with the correction.

## 2026-09-01 (local-visibility)

New skill for the businesses the ads skills must refuse. 113 skills to 114.

- `/local-visibility` audits where a walk-in business gets found off its own site: the Google Business Profile behind the local pack, and the category directories (Weedmaps and Leafly for cannabis, Yelp and Apple Maps generally). Scored per-surface gap report, a NAP consistency table with mismatches quoted verbatim, quick wins, and draft listing copy plus review replies a human ships through the approval gate.
- Constraints-first by design: it reads `constraints.md` before drafting a word, flags prohibited claims on live listings as critical findings, carries required disclosures into every draft, and never proposes a prohibited ad platform as a workaround · for a regulated category the channel ban is the reason these surfaces carry the whole acquisition load.
- Honest about its reach: public fetches see listings, not rankings; displayed review counts are quoted, dated, `reported`-confidence values, never presented as measured analytics; a surface that will not fetch is unverified, not guessed.
- Ships as the 20th heavy skill (Red flags, Verification, Rationalizations, SIGNAL DO NOT PATCH), gated by `check-sections.sh`; grouped under SEO and visibility.

## 2026-09-01 (coexistence)

- Getting-started gains "Running alongside the packs it grew from": 60 of the 113 command names collide when the source packs (SEO, ads, marketing, YouTube, design, sales, creative, meta) are installed next to this plugin. The section ships the measured supersede map, 7 packs fully covered and safe to disable, 3 covered except a router or variant, 1 (`meta`) with unique skills worth keeping, plus the namespaced escape hatch `conversion-skills:{command}` for anyone running both.

## 2026-08-31 (honest pricing)

The pricing page stops contradicting the public repo, and the labor tiers stop working below their own day rate. Repriced against a competitor's real deal sheet (a consultative pilot at $13,150 plus $1,950 per month platform, $2,000 per day consulting).

- Self-Serve is what it already was: free. The full toolkit is public on GitHub, and the page now says so instead of charging $497 for `git clone`. The tier is the top of the funnel.
- Pro $97 to $197 per month. Done-With-You $2,500 to $6,500, restructured as three phases with named success criteria and a per-phase refund. Done-For-You $7,500 + $500 to $12,500 + $1,250 per month with the continuation price stated up front. New $1,500 per day rate for out-of-scope work. Agency License holds at $1,000 per month.
- The reversibility receipt is now the pricing argument, stated as such: recurring fees buy work and cadence, never the key to the customer's own data. Structure adopted from the deal sheet: phased pricing with exit criteria, continuation named up front, a public day rate. `site/index.html` tiers and guarantee updated to match, so the two price-bearing surfaces cannot drift apart.

## 2026-08-31 (constraints)

The constraints guardrail. A regulated business can now state what it cannot do, and every skill that plans a channel or writes a public claim reads that before it drafts.

- New `Company/constraints.md` (Agency: `Clients/{slug}/context/constraints.md`), from a new `constraints` template: prohibited channels, restricted channels with their conditions, required disclosures, prohibited claims, audience restrictions, the approval gate, and a dated source for each rule. It sits alongside `offers.md` and `icp.md` in both profiles.
- 26 skills now read it first: the 12 `ads-*` channel skills refuse a prohibited channel by name rather than planning around it, and 14 content skills (blog-post, landing-page, social-post, linkedin-writer, newsletter, the two email skills, repurpose, copy-optimize, case-study, testimonial, wp-publish, wp-refresh, seo-content) never draft a prohibited claim and carry required disclosures into every draft. A missing file is reported, never assumed to mean unconstrained.
- `/setup` creates it and asks the one question that fills it; `/client` scaffolds the per-client copy and asks for it in the mandate interview.
- New `scripts/check-constraints.py` verify step holds three things: every listed skill carries the guardrail, every `skills/ads-*` directory is in the channel set (so the next ad platform cannot ship uncovered), and the template plus both scaffolders exist. All three were proven to fail on a planted regression before wiring in.
- The example vaults show both shapes: the solo vault states explicitly that no constraints apply, and the agency client carries real claim and channel rules. A missing file means nobody checked; an empty one means someone did.


## 2026-08-31 (deep-research hardened)

The skill whose eval measured a real method failure gets the fix written into its contract.

- The judge's finding on the first deep-research run: four numbers attributed to pages that do not contain them, written from search-result summaries and cited to URLs the run never fetched. The skill now states the rule at every layer it was broken: search results are leads, never sources (step 3); an unfetchable URL supports nothing and the claims file is the only place report claims may come from (step 4); exactly three confidence tags, no hybrids, no untagged claims, load-bearing claims individually dated (step 6); and a FETCHED OR IT IS NOT A SOURCE guardrail.
- deep-research becomes the 19th heavy skill: Red flags, Verification, and Rationalizations sections written from the judged failures verbatim (the $4.8B-vs-$2.46B laundering, the off-scale medium-low tag, the unfetchable-source cite), the SIGNAL, DO NOT PATCH guardrail added per the heavy contract, and `check-sections.sh` now enforces the sections in CI.
- The eval case gains a must line testing the rule by name, so every future judge probes it: a judge fetching every cited page must find every cited number on it.

## 2026-08-31 (eval breadth)

The other three fixtures run for the first time, every output judged independently. 5 of 113 skills now have recorded, judge-scored runs.

- Four new scorecard rows, each a real output scored by the auto layer and then by `agents/judge.md` with no prior scores disclosed: seo-audit on example.com (7/7 auto, 21/25 judge), deep-research on legal vertical SaaS (8/8 auto, 18/30 judge), trend-scan on Notion AI over 30 days (8/8 auto, 23/25 judge), trend-scan comparison Linear vs Jira over 90 days (8/8 auto, 22/25 judge, zero refuted claims across 16).
- The headline finding is deep-research's 18/30: four numbers attributed to pages that do not contain them, written from search-result summaries and cited to result URLs the run never fetched. The skill's own fetch-then-extract step exists to prevent exactly this; the scorecard records the standing rule that no claim ships attributed to a URL the run did not itself fetch.
- Second harness bug found by running it: `no_placeholders` substring-matched `todo` inside "Mastodon" and failed a truthful output for naming the platform it scanned. Word-like markers now match on word boundaries, as the banned-word list already did; bracket-style stubs stay substring matches.
- Both trend scans disclose that Reddit and X were unreachable from the run environment and rank only real platform-API engagement numbers; the Notion scan's loudest finding is the quiet window itself.

## 2026-08-31 (business-review direction)

`business-review` stops answering three questions with one word.

- The SCORECARD had a single `direction` column covering position, pace, and freshness at once. It reported three metrics as identically `behind` while one was ahead of pace, one on pace, and one behind. The table now carries `vs target` and `vs pace` separately, with freshness and regression called out in their own right. This was audit finding B7-007, catalogued in July and not fixed in the remediation; the harness's first real run rediscovered it from the output side.
- The root cause was in the engine, not the prose. `skills/_lib/ledger.py` computed `vs_target` as `"on-track" if gap_closed >= 0.5 else "behind"` with **no date logic anywhere in it**, so a metric halfway to target on day 3 of a five-month window scored the same as one halfway there on the final day. "on-track" could not mean on track; it meant "more than halfway". The engine now returns `gap_closed`, `vs_target`, `vs_pace`, `regressed`, `stale`, `days_since`, and `elapsed` as separate fields, and `movement` (up/down/flat) is no longer named `direction`, which collided with the table column meaning something else.
- Pace is measured against the window elapsed at each metric's **own latest row**, not at the as-of date. Otherwise a metric measured three weeks ago is charged for the weeks nobody measured it, and staleness silently reads as being behind. That is the conflation the whole change exists to remove, and it changed a real verdict: the first eval run called newsletter-subs the one metric falling behind, and it is ahead of pace.
- `rollup.py` takes `--window START:END` (the dated goal from `Company/strategy.md`), `--as-of`, and `--stale-days`. Without a window every pace verdict is null, because pace with no deadline is a guess. `--as-of` defaults to the latest ledger date rather than today, so the same ledger always produces the same scorecard.
- New `scripts/test-ledger.py`, wired into `verify.sh`: 11 groups pinning position, pace, and freshness apart, covering lower-is-better metrics, regressions, stale rows, missing windows, and unparseable input. Verified to fail on the old time-blind behaviour.
- The skill's claim that the engine and prose paths give the same scorecard was overstated and is now qualified: the columns and the ledger-derived numbers match, but `gap_closed`, `elapsed`, and the pace verdict are ratios, and a hand-computed ratio is an estimate.

## 2026-08-31 (signals loop)

The signals loop, a contradiction rule, the reversibility receipt, and llms.txt. Four patterns adopted from a competitive teardown of Clarifeye (clarifeye.ai), each rebuilt in this OS's own idiom. 112 skills to 113.

- New `/signal` skill and queue: anything that should change what the vault says (a gap, a contradiction, a stale fact, a human correction) lands as one row in `Memory/signals.md`, or the active client's `Clients/{slug}/signals.md` on Agency work. Triage turns open rows into approved fixes or scheduled tasks; rows are append-only except the status cell. `/setup` seeds the house queue, `/client` scaffolds the per-client one, `/daily` triage surfaces open rows, `/weekly-review` counts them as behind, and `/memory` conflict resolution now queues the contradiction it finds.
- All 18 heavy skills carry a SIGNAL, DO NOT PATCH guardrail: a missing, stale, or contradicted input gets queued and named in the output, never silently worked around.
- Reversibility is now a stated receipt on the pricing page, the sales-page spec, and the landing page: everything the OS writes is markdown in a git repo the customer owns, so stopping payment loses them nothing. The product always worked this way; now it says so where buyers look.
- `llms.txt` at the repo root, generated by `scripts/sync-skills.sh` from the same catalog data as SKILLS.md, indexed docs plus all 113 skills. Covered by the no-drift check and scanned by the brand and clean-room gates.


## 2026-08-31

Routing symmetry, one severity vocabulary, and the changelog caught up to the audit remediation.

- Boundary statements are now bidirectional. Of the six routing-collision pairs, five skills either named no sibling at all (`youtube-thumbnail-generate`, `youtube-outline`) or gestured at one without naming it (`email-personalize`, `email-sequence`, `seo-technical` said "the companion skill"). A boundary only helps when the skill the router actually loaded carries it, so all eleven skills in the six pairs now name their sibling by command. `generate-visual` and `youtube-brief` were one-directional too and now point back.
- `seo-technical` was the last skill on the retired `Critical/Warning/Info` severity scale that PR #8 unified everywhere else; it now records findings as critical/high/medium/low, the scale the orchestrators merge on.
- `check-routing.py` parses frontmatter with the YAML parser rather than a `^description:` regex. The regex looked equivalent and was not: a folded scalar (`description: >`) captured ">", the skill dropped out of collision detection, and the gate reported OK while protecting nothing. A gate that fails open is worse than no gate, so an unreadable description is now a hard error. Siblings are matched on a word boundary rather than by substring.
- The eval harness has its first recorded run. It shipped in June with a validating corpus and an empty scorecard, because no fixture input mapped to data that ships in the repo, so no case was reproducible. A new `business-review` case is bound to `examples/solo-vault/`, and the skill was run against it on the engine path and scored: 9/10, then 10/10 after a threshold fix. The failing row is kept. `min_citations` counts distinct link targets and the case asked for 4 from a vault holding exactly two citable files, so no correct output could have cleared it. The first real run found a miscalibrated check, which is what the harness is for. Judge dimensions scored 24/25 by hand, with the deduction recorded as a finding against `business-review` itself: the scorecard `direction` column collapses "behind target" and "behind pace" into one word.
- New `scripts/check-routing.py` (a verify step, not a seventh gate, so "6 gates" stays true) holds both: any two skills whose descriptions overlap past a threshold must disambiguate each other in both directions, and no skill may reintroduce the old severity scale. Both assertions were verified to fail on a planted regression before being wired into `verify.sh`.

## 2026-07-08 (audit remediation, PRs #4 to #17)

The full 112-skill audit under `audit/` closed out. Every finding class is fixed on main and held by CI.

- **brutalist-ui provenance** (#4): independent design tokens replace the copied upstream values; `NOTICE` asserts original expression.
- **Agency path canon** (#5): every `Clients/{slug}/` deliverable normalized under `work/`; `/client` now scaffolds `context/icp.md` and `context/offers.md`, unblocking the 28 consumer skills that read them. New `check-paths` verify step.
- **Routing integrity** (#6): phantom `/command` references resolved, `ads-google` triggers restored, new `check-refs` verify step.
- **Handshakes and safety** (#7): producer and consumer contracts aligned across the YouTube, operator, connect, setup, churn, and pipeline chains; `wp-refresh` gained an approval step.
- **Severity** (#8): one critical/high/medium/low scale across the orchestrators.
- **Orchestration** (#9): the `portfolio-client` agent contract matches what `portfolio-watch` actually passes it.
- **Bundled references** (#10): the 9 dangling `references/` files written; `check-refs` now fails if a cited bundle goes missing.
- **Gate hardening** (#11): stronger secret scan, budget gate, and clean-room scope; `eval.py` bugs fixed.
- **Ledger firewall** (#12): client KPI rows route to `Clients/{slug}/goals.md` across 20 skills instead of leaking into the house ledger.
- **Templates polish** (#13): team-vault routers, `exec-dashboard` tokens, ads agent tools.
- **Routing clarity** (#14, #17): run-on descriptions rewritten; boundary statements added to the collision pairs.
- **Firewall fixture** (#15): a reproducible self-test that plants a cross-client leak and asserts it is caught; example client `context/` seeded.
- **Descriptions** (#16): all 112 carry their `/command`.

Four verify steps were added across this run (`check-counts`, `check-paths`, `check-refs`, `test-firewall`), all wired into `scripts/verify.sh` and CI.

## 2026-07-08

Audit and P0 corrections. A full 112-skill audit landed under `audit/`; this pass fixes the ship-blocking findings.

- Honest counts everywhere: the manifests, docs, and site now state 112 skills and 6 gates. New `scripts/check-counts.sh` (run by `verify.sh`) fails CI if any total-skill or gate count drifts from reality again.
- The judge agent is now addressed at its real path `agents/judge.md` in the five skills, three docs, and `eval.py` that pointed at the nonexistent `_system/agents/judge.md`; `docs/portability.md` corrected to match.
- Dead `tree/v2` documentation links on the site repointed to `main`; the `site/README.md` deploy note fixed.
- CI now asserts the generated catalogs (`SKILLS.md`, `docs/commands.md`) match their committed copies, so catalog drift can no longer ship silently.
- `LICENSE` and `NOTICE` name the product Conversion Skills (were headlined "Conversion OS"); `NOTICE` reduced to provable claims pending the provenance reconciliation noted in `audit/FINDINGS.md`.

## 2026-06-18

Conversion Skills v2, built and branded.

- The vault engine: root and folder routers, the `_system/` config, the append-only KPI ledger, the agency firewall.
- 104 skills: 7 core modules, 9 operating routines, 88 delivery skills across ads, SEO, sales, content, YouTube, creative, design, and utilities. Indexed in `SKILLS.md`, documented in `docs/commands.md` (11 categories).
- 3 example vaults: solo, team, agency (two firewalled clients).
- 21 document templates, including the agency proposal and invoice.
- 6 gates, run on every push by CI: clean-room, budgets, secrets, firewall, brand, sections. Firewall test V4 caught a planted cross-client leak.
- Conversion System brand applied: `BRAND.md`, `assets/brand-tokens.css`, the `exec-dashboard` visual system, the voice across README and docs. 0 em-dashes on the shipped surface.
- Removed the upstream attribution. `NOTICE` is Conversion System only.
- User guides: getting-started, commands, daily-use, connectors. Plus LICENSE, CONTRIBUTING, GitHub templates, pricing, a sales-page spec, and a demo flow.
- Ported the business and growth skill surface to parity with the reference set, clean-room and brand-compliant. The Obsidian and Railway OS builders were replaced by this engine, not ported.
