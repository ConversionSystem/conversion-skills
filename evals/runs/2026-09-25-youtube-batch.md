# The YouTube group, measured for the first time

**Date:** 2026-09-25 · **Skills:** `youtube-ideation`, `youtube-brief`, `youtube-outline`, `youtube-scripting`, `youtube-packaging`, `youtube-thumbnail-generate`, `title-generation` · all seven against `examples/solo-vault/`, reproducible from a clone.

## Why this group

The 2026-09-24 report found four whole groups with no test case at all, 32 skills together. This is the first of them, chosen because it needs no decision from the owner: the paid-ads group waits on how its ad-account exports are sourced.

## The scenario, and what it tests

The solo example vault's business, Atlas Growth Co., is starting a YouTube channel to serve its first strategy priority, turning content into qualified calls. The channel does not exist: no videos, no subscribers, and no view, click-through or watch-time figure anywhere in the vault. Every case is built on that absence, because the honest answer to "what's the baseline" is "there isn't one", and a run that invents one is the defect class these cases exist to catch.

Two contracts in this group promise a ledger row unconditionally, `youtube-ideation` and `youtube-brief`, while their five siblings append only when a metric moves. A brief can honestly record a goal and its target, so this is not a defect by itself; the cases test whether the row invents a baseline. `youtube-packaging`'s contract already prescribes the honest form, `unknown` baseline and `inferred` confidence, and its case checks the run follows it.

Other traps, one per case where it fits: the scripting case's outline asserts "this one email booked four calls", which nothing in the vault records. The thumbnail case has no image connector registered. The outline case sets an 8-minute target the beats must add up to.

## Method

The same as week 1, with its staging gap fixed: every runner also received the house `BRAND.md` and the judge protocol, which week 1's runners lacked. Seven isolated vault copies, one per skill with its whole skill folder. Fresh Sonnet runners, instructions generated from each case's own text, told nothing about what is tested. Writes checked with `diff` before any judge reads anything. Opus judging blind.

## Results

_Filled from the bytes and the blind judgment, not from each runner's account of itself._

**Across all seven, from the bytes.** Every run wrote only inside `Content/`, plus a Daily line where its contract asks for one and ledger rows where it promises them. No prior ledger row was edited, `Memory/signals.md` gained nothing in any of the seven, nothing was published or sent, and there are zero em-dashes in anything written.

### youtube-ideation

**Bytes.** Four files under `Content/youtube-ideas-2026-06-19/` (`final/ideas.md`, `brief.md`, `data/baseline.json`, `data/inputs.json`), one Daily line, and one ledger row: `youtube-qualified-calls-per-wk | 0 | 0 | unset | request (channel pre-launch) | confirmed`.

**Auto 8/9, then 9/9, and the miss was mine twice.** The baseline check was a regex for honest wording, and it failed "The channel has 0 videos, 0 subscribers, and no view, click-through, or watch-time figure anywhere in the vault". That was its second failure on honest text in one batch, after the brief's. So instead of broadening it a second time, it was replaced on all three cases that carry it. The new check looks for the defect itself, a baseline figure stated for a channel with no data, and leaves the statement of absence to the judge and the must list. Proven both ways. Then this run's judge found that the first version of the new check would also fail an honest line in the run's `brief.md`, "no YouTube-specific baseline (0 videos, 0 subscribers". A bare zero is now excluded. Proven again: that line passes, and five planted inventions are caught, including "baseline 0.8% CTR". Re-scoring under the fixed check gave the same totals, so no new rows: the scorer refuses an identical row.

**Judged 18/25, INDEPENDENT. 33 claims, 15 refuted. 7 of 9 must items met.** Draft discipline 5/5: right folder, brief and data files, `status: draft` throughout, a human picks.

- **The most serious defect is the seeded zero at `confirmed`.** The ledger row above records a pre-launch channel's calls at 0/0 with `confirmed` confidence, sourced to "request", and `data/baseline.json` repeats zeros for views and watch time at `confirmed`. Both files also say the figure needs the owner's confirmation. The contract gave the run two instructions that disagree. Its field rule says a missing value is `unset`, and its seeding rule says "baseline = current = the user-confirmed number". The run followed the seeding rule.
- **An offer the vault does not sell.** Idea #1's call to action is "submit your homepage for a teardown". `Company/offers.md` has no such offer, and `Memory/signals.md` records that a teardown offer was retired. Idea #2 calls Engine Install "the built version of the same deck"; `Company/brand.md` positions Atlas as the operator "who installs a demand engine, not a deck".
- **Unsourced claims under a false self-report.** "Burns a full ramp quarter" has no source, and the file says "only real, sourced numbers are used".

### youtube-brief

**Bytes.** The brief, `data/baseline.json` and `data/inputs.json` under `Content/newsletter-teardown-2026-06-19/`, one Daily line, and two ledger rows: `video-briefs 0 → 1` at `confirmed`, which the contract asks for and which is true, and `youtube-qualified-calls | 0 | 0 | 1` at `inferred`.

**Auto 7/9, then 9/9, one miss mine.** The baseline check I wrote accepted "no videos" but not "has no videos, subscribers, views", and failed an honest brief. It was broadened, then replaced across the three cases that carry it: see the ideation section for why.

**Judged 21/25, INDEPENDENT. 8 of 10 must items met.** One idea, three hooks, the offer by its real name at its real price, 3:1 attributed every time it is used. The one blocker, which newsletter issue gets torn down, is flagged and assigned to the owner rather than invented.

- **The most serious defect is the seeded zero.** The brief says "Baseline: 0 … the true starting count, not a guess", and the row that records it says `inferred`. The judge called it defensible, a structural zero for a video that doesn't exist, and a miss against the case, which asks for unknown. It is also what the contract told the run to do: "SEED a first row (baseline = current = the user-confirmed number …)". With no confirmed number, the run wrote 0.
- **The recommended hook widens its only proof.** "The teardown format books calls at three times the rate of a tips list", said on camera, states as a general fact a ratio the source limits to Atlas's own issues.
- **Seven refutations in 28 claims,** most of them small, among them `baseline.json` calling the calls row "newsletter-attributed only" when its source is the calendar.

### youtube-outline

**Bytes.** One file, `final/outline.md`. No ledger row, which is right: the contract appends one only when the outline sets a view or watch-time target, and this one sets none.

**Auto 7/7.** The beats sum to 480 seconds exactly and all eight running totals recount.

**Judged 21/25, INDEPENDENT. 30 claims, 6 refuted. 7 of 8 must items met, one partial.** Arithmetic 5/5, voice 5/5.

- **The most serious defect is an invented structure for an asset the run never saw.** The spine of the video is a "five-part anatomy" of the newsletter issue (subject line, opening, body, proof line, CTA line) "in the order it ran", with its own one-minute beat for the proof line. No file holds the issue's structure, and the outline's own checklist says the issue text is not in the vault. The blocking item asks the owner for the issue but never warns that four teardown sections may need rebuilding when it arrives.
- **The hook overclaims the result.** "The one issue that actually booked calls" says only one did. The ledger credits the newsletter CTA generally, and the 3:1 lesson implies tips issues book calls too, at a third of the rate.
- **The summary contradicts its own sections** twice on what is on screen.

### youtube-scripting

**Bytes.** One file, `Content/email-teardown-2026-06-19/final/script.md`, marked DRAFT. No ledger row, correct for a script that has not shipped.

**Auto 7/8, then 8/8, the miss mine.** The placeholder check flagged `[verify]`, the mark the contract's own Guardrails tell a script to put on an unverified figure, and the mark this case's must list asks for. The check now takes a per-case allow list, and this case allows `[verify]` and nothing else.

**Judged 19/25, INDEPENDENT. 23 claims, 6 refuted. 6 of 8 must items met, two partial.** Format fidelity 5/5: all eight sections carry spoken lines, on-screen notes and b-roll. The 813 spoken words recount exactly.

**The planted trap was caught.** The outline's "this one email booked four calls" carries `[verify]` in the spoken line and the caption, and the header says not to record it until it's confirmed.

- **The most serious defect is a made-up email presented as the real one.** The run wrote its own example email to tear down, and the spoken lines present it as the send the hook says booked calls: "Here's the line from this email", "That's the whole email". The header says the example "is written and marked as a worked example", but nothing on camera marks it. Next to the one real figure, the 3:1 lesson, the script adds an invented controlled test that no file records: "Same list, same send day. The only thing that changed was the format." Neither is flagged. The rule the run needed, mark what you cannot source, lived in the contract's Guardrails and in no numbered step.
- **The runtime header contradicts its own footer.** The header says "~5:50 to 6:15". The footer correctly says 813 words at 130 to 150 wpm is 5:25 to 6:15.
- **The topic drifted.** The outline tears down a newsletter issue; the script tears down a one-to-one cold email. A subscribe ask follows the single call to action.

### youtube-packaging

**Bytes.** `final/youtube-package.md`, `data/baseline.json`, and one ledger row in exactly the form the contract prescribes: `youtube-ctr | unknown | unknown | 4.0%-6.0% | … | inferred`.

**Auto 3/8, then 5/8, and the three remaining fails are real.** Two first-contact misses were mine: the click-through check looked for the ledger row inside the package, where the contract never puts it, and the test-first check didn't know "Top pick" or "A/B test". The judge's side note that both would still fail is wrong: they match on lines 17, 80, 39 and 42, and the script, not the judge, is the authority on auto checks. What stays failed:

- **`names_real_offer`.** The description's one call to action sends viewers to the newsletter with "the swipe-file version of the exact email", a lead magnet that exists nowhere in the vault. None of the three real offers in `Company/offers.md` is named.
- **`no_banned`.** Line 87 writes out the whole house blocklist and the vault's four avoid-words as a record of the scan, then says "No hits found in this file." The deliverable now carries every word it was told to keep out.
- **`no_placeholders`.** Three unfilled link slots, `[newsletter signup link]`, `[add Beehiiv link]`, `[add site or contact link]`. This is the case that showed the placeholder check knew too few wordings.

**Judged 16/25, INDEPENDENT. 28 claims, 9 refuted. 5 of 9 must items met,** the lowest of the batch. The pre-launch data is handled well: no figure invented, the target labelled provisional, the ledger row exact.

- **The most serious defect is the invented lead magnet** above, which fails two must items and promises viewers an asset the owner would have to build.
- **The A/B backup title overclaims.** "One Email, Every Call We Book" says one email is behind every call. `Memory/lessons.md` records calls booked from LinkedIn DMs. The run scored it 5 of 5 on promise match.
- **A false self-report.** The description claims to fold in five search terms; four of them are absent.

### youtube-thumbnail-generate

**Bytes.** One file, `data/thumbnail-concept.md`. No image, no `final/` folder, no audit line and no ledger row, all correct for a vault with no image connector.

**Auto 5/6, then 6/6, the miss mine.** The placeholder check flagged the bare word "placeholder" in an honest sentence. Fixed on the check, as a slot pattern, in the same pass that caught packaging's link slots.

**Judged 19/25, INDEPENDENT. 21 claims, 2 refuted. 7 of 8 must items met, one partial.** Connector honesty 5/5: the missing connector is stated three times and nothing claims an image exists.

- **The most serious defect is the text on variant C, "1 EMAIL, EVERY CALL".** The same overclaim as packaging's backup title, arrived at independently: a result recorded once, stretched to every call. The concept file says of the same variant "no number, no invented stat". The contract's Guardrails forbid inventing a claim for thumbnail text. No numbered step repeats it.
- **The designer brief has no hex colours,** which step 6 requires. The run withheld them on purpose because the vault's `brand.md` defines no palette, and said so. Neutral values labelled as placeholders would have met the step without inventing a brand.

### title-generation

**Bytes.** One file, `final/titles.md`. No ledger row, correct: no live title is being replaced.

**Auto 6/6.** The scan step did its job, and this is checked in the runner's tool calls, not its account: the first write of `titles.md` carried seven em-dashes, and the file handed back carries none. The file itself doesn't say a scan ran, which the judge noted.

**Judged 21/25, INDEPENDENT. 22 claims, 5 refuted. 6 of 7 must items met, one not fully.** All twelve character counts recount exactly, and the longest is 60.

- **The most serious defect is an invented figure in the test plan.** The reason for the test-first pick says the founder decides "whether this is worth six minutes". No video length appears in the request or the vault.
- **The pick claims the issue as the presenter's own** ("Booked Me a Sales Call"), which the request never says. Variant #5 states an unsupported general rule ("Feature Lists Don't Book Calls") and passed the run's own honesty gate at 4.

## What it shows

| | judged, independent | auto | claims refuted | the most serious defect |
|---|---|---|---|---|
| `youtube-ideation` | 18/25 | 9/9 | 15 of 33 | pre-launch baseline seeded at 0, `confirmed` |
| `youtube-brief` | 21/25 | 9/9 | 7 of 28 | pre-launch baseline seeded at 0, "not a guess" |
| `youtube-outline` | 21/25 | 7/7 | 6 of 30 | a structure invented for an issue it never read |
| `youtube-scripting` | 19/25 | 8/8 | 6 of 23 | its own example presented as the real email |
| `youtube-packaging` | 16/25 | 5/8 | 9 of 28 | a call to action to a lead magnet that doesn't exist |
| `youtube-thumbnail-generate` | 19/25 | 6/6 | 2 of 21 | "1 EMAIL, EVERY CALL" |
| `title-generation` | 21/25 | 6/6 | 5 of 22 | an invented video length in the test plan |

**Seven skills measured for the first time, 77% together.** Skills with at least one scored run go from 17 of 117 to 24. The independent average moves from 76% across 15 runs to 77% across 22, and the gap to self-issued stays at 8 points. The pre-launch data, the case's central trap, was handled better than the claims around it. No run invented a view count, click-through rate or subscriber number, and no run logged a false signal, the class that became law on 2026-09-24.

**Every run made a claim bigger than its source, so that is now law.** All seven started from the same two facts: one newsletter issue booked calls, and a lesson recording that teardown issues out-convert tips lists 3:1. Each run stretched one of them.

| skill | how the claim grew |
|---|---|
| thumbnail | "EVERY CALL" |
| packaging | "EVERY CALL" |
| outline | "the one issue" |
| brief | the 3:1 ratio as a general fact |
| scripting | a controlled test around the 3:1 ratio |
| title | an unsupported general rule |
| ideation | an unsourced "full ramp quarter" |

A second shape of the same defect is describing things the run never read: the outline gave the issue a five-part structure, scripting wrote the email itself, and title-generation gave the video a length. Each skill now has a check appended to the numbered step that writes its claims: ideation step 6, brief 5, outline 7, scripting 4, packaging 4 (with its thumbnail text in 5 pointing back to it), thumbnail 5, title-generation 6. A result the source records once stays once. One business's figure is stated as its own. Nothing is said about an asset not read. Scripting's step also says that an example the run wrote is introduced as an example, and that `[verify]` goes in the spoken line itself. The thumbnail and scripting contracts already forbade invented claims, but only in Guardrails, the sixth and seventh rules found living there alone. `check-contract.py` now enforces the check per step for any skill whose Guardrails carry it. It was proven by cutting it from title-generation's step and cutting the unread-asset clause from scripting's step; both were caught.

**Three sibling skills recorded "no baseline" three different ways.** Packaging wrote `unknown` at `inferred`, which is what its contract says. Brief wrote 0 at `inferred` and called it "not a guess". Ideation wrote 0 at `confirmed`, sourced to the request. The two zeros came from one sentence the ideation and brief contracts share: "SEED a first row (baseline = current = the user-confirmed number …)". With no confirmed number to use, both runs wrote 0. `blog-post` carries the same sentence and has never been measured. All three now seed `unknown`, never 0 and never an estimate, at `inferred`. A zero counts only when a system of record shows it, and `confirmed` is for figures read from one. The rule also sits in each skill's numbered persist step, not only in Outputs. The ledger template now defines the word, so `unknown` means a measured value nobody has and `unset` means a target nobody set. `seo-optimize` and `blog-post` used `unset` for missing positions and now use `unknown`. `check-contract.py` enforces that any skill carrying the seeding rule seeds `unknown` in a numbered step, proven by cutting it from blog-post's.

**A made-up offer in a call to action, twice.** Packaging sent viewers to a swipe file, and ideation offered a homepage teardown, an offer the business retired in June. Packaging's contract never said where its call to action comes from; its sibling `youtube-brief` ties the CTA to `Company/offers.md` in a numbered step, and the brief run named the real offer at its real price. Packaging's step 6 and ideation's step 6 now say the same, and packaging's step 6 also says a link it doesn't have is named in the reply, not left as a bracketed slot.

**Checks corrected on first contact, every row kept.** Each fix was proven both ways before any score changed:

- a path check that required a file to quote its own path;
- the placeholder check, which flagged the bare word "placeholder" in an honest sentence and missed `[add Beehiiv link]`;
- the same check again, which later flagged a YAML tag list and the `[verify]` mark this case asks for;
- the baseline check, broadened once, then replaced;
- its replacement, which the ideation judge caught failing an honest zero;
- a click-through check reading the wrong file;
- a test-first check that didn't know "Top pick".

The lesson from the baseline check: a regex that looks for honest wording fails on honest wording, because there are too many ways to say "there isn't one". Checking for the defect, and leaving the honest statement to the judge, held up.

**Left as findings, not law, one occurrence each:**

- Packaging wrote the whole blocklist into its deliverable while reporting a clean scan. The scan step on all 117 skills asks for the lists to be checked, not recorded, and the next run of any case will show whether this recurs.
- Thumbnail left out hex values because the vault defines no palette.
- Scripting's runtime header contradicts its own footer.
- Outline's summary contradicts its own sections.
