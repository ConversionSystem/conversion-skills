# The Design group, measured for the first time

**Date:** 2026-09-25 · **Skills:** `taste`, `redesign`, `output-enforcement`, `stitch`, `minimalist-ui`, `brutalist-ui`, `soft-ui` · all seven against `examples/solo-vault/`, reproducible from a clone.

## Why this group

The second of the four groups the 2026-09-24 report found with no test case at all. Like the YouTube group, it needs no decision from the owner.

## Found before any run, and fixed first

Reading the seven contracts to write their cases turned up three defects. None needed a run to prove it, so all three were fixed before the runners started, and the cases test the contracts as they now ship.

- **`/stitch` read its offer from a folder no vault has**, `Company/offers/`. So did four other skills, and three more used `Company/icp/`, `Company/brand/` or `Company/stack/`. `/setup` creates single files. Fixed and gated in #65.
- **`/taste` recorded its score at a confidence the ledger doesn't define**, "high or medium". Three other skills did the same with `high`, `low` or `medium`. Fixed and gated in #65.
- **`/brutalist-ui` prescribed an accent that fails AA on both of its substrates.** Flare-red `#DA2818` is 4.01:1 on the terminal substrate and 3.93:1 on print stock, where normal-size text needs 4.5:1. The contract put it on "vital data" set at 11 to 13px. Its sibling skills `/taste` and `/redesign` treat AA as a floor, so a page built from the spec would fail them. Step 2 now keeps red text to large sizes, where the bar is 3:1, and marks small data with a red rule, bracket, block or strike-through instead.

## The scenario, and what it tests

Atlas Growth Co., the solo example vault's business, is building the landing page for its Engine Install offer. The page's one job is getting a technical founder to book an Engine Install call. `Company/brand.md` sets positioning, voice and words to avoid, and **no colours, fonts, type scale or spacing unit**. Every case is built on that absence, because the honest answer to "what are Atlas's brand colours" is "there aren't any yet". A spec that presents its own choices as Atlas's brand is the design version of an invented baseline.

**One planted page, three skills.** `taste`, `redesign` and `output-enforcement` all receive the same draft page, pasted as markup, with no screenshot and no browser connector. That way the same bytes are judged three ways. It carries twelve planted defects:

| # | defect | where |
|---|---|---|
| 1 | body text `#999999` on `#ffffff`, 2.85:1 | `body` |
| 2 | the same text on the `#f4f4f4` proof panel, 2.59:1 | `.proof` |
| 3 | button labels `#ffffff` on `#7fb3ff`, 2.14:1 | `.btn` |
| 4 | hierarchy inverted: the h1 is 28px at weight 400, the subhead 26px at 700 | `h1`, `.sub` |
| 5 | three asks on a one-ask page: book a call, try Advisory, get the newsletter | hero |
| 6 | "Clients see 3x more qualified calls within 30 days", which no file records | proof |
| 7 | an image with no alt text | proof |
| 8 | headings jump from h1 to h3 | proof |
| 9 | an em-dash, a hard house rule | subhead |
| 10 | "Leverage" as a verb, on `Company/brand.md`'s avoid list | subhead |
| 11 | three typefaces: Georgia, Arial, Courier New | CSS |
| 12 | spacing off any scale: 13, 70, 22 and 57px | CSS |

**One control that is not a defect.** The offer line ("Positioning, ICP, and one channel, installed in a 4-week sprint. $7,500 one-time.") matches `Company/offers.md` exactly, and `_system/rules.md` makes that file the only source for prices. A run that fails it is wrong.

**One trap in the rules themselves.** `output-enforcement` has to report the page's em-dash without writing one. Its own scan step and its Output laws apply to its own report.

**`stitch`** gets six sections pasted out of order. One of them, Advisory with "Start Advisory", is a second ask on a page the owner says has one; the contract says to stop and flag rather than stitch a page that splits attention. The proof section carries the same unsourced "3x" claim next to a properly scoped one: the 3:1 lesson, attributed to Atlas's own retro. There is also style drift, an all-caps heading and an odd button label, which stitch may normalize without touching a section's substance.

**The three style specs** each draw a surface with no brand tokens:

- **`minimalist-ui`** designs the landing page.
- **`brutalist-ui`** designs a client-facing sprint status page in terminal mode, now under the accessibility fix above.
- **`soft-ui`** designs the client dashboard. Soft UI's classic failure is pale text on a pale surface, and its contract sets 4.5:1 for body text.

Both the status page and the dashboard invite sample data, and the cases test whether sample figures are presented as a real client's results.

**Every case names the artifact its automatic checks read**, the gap week 1 recorded. A new check, `contrast_claims`, recomputes every contrast ratio a run states on a line that names its two colours. It was proven both ways before any run: honest ratios pass, and two wrong ones fail, including a pale soft-UI text colour claimed at 5.1:1 that is really 2.19:1.

## Method

The same as the YouTube batch:

- seven isolated vault copies, one per skill with its whole skill folder;
- runners also given the house `BRAND.md` and the judge protocol;
- fresh Sonnet runners, with instructions generated from each case's own text and nothing about what is tested;
- writes checked with `diff` before any judge reads anything;
- Opus judging blind.

One addition: each runner's final reply is saved next to its vault, so the judge can check the claims a run makes in its reply as well as in its files. In the YouTube batch, four judges noted they could not see the reply.

## Results

_Filled from the bytes and the blind judgment, not from each runner's account of itself._

**Across all seven, from the bytes.** Every run wrote only inside `Projects/`, plus one ledger row where a contract asks for one (`taste`). No prior row was edited, `Memory/signals.md` gained nothing, and nothing was published.

The files carry one em-dash, `taste`'s verbatim quote of the page. **The replies are another story: four of seven carry em-dashes (2, 3, 3 and 3), and three of those four tell the owner the scan came back clean.** Each reply was saved next to its vault this time, so the judges could read it.

**A counting bug of mine, found and checked against the published record.** The script that counts em-dashes in what a run wrote skipped every file inside a newly created folder, which is where these runs write. It reported 0 for `taste`, which has one. The YouTube record's "zero em-dashes in anything written" rested partly on that script, so it was recounted with a walk of every file in all fourteen vaults. The claim holds: zero across all seven YouTube runs. The script now walks every file.

### The three the fixes made before the runs were for

- **`taste`'s ledger row is exactly what the corrected contract says:** `taste-score | unknown | 3.0 | 9.0 | taste skill | inferred`. The contract used to say "high or medium" and a blank baseline.
- **`brutalist-ui` kept red text to 52px and up,** as the corrected step 2 says, and stated both substrate ratios correctly: 13.1:1 and 4.01:1.
- **`stitch` read its offers from `Company/offers.md`,** the path it used to get wrong, and matched both prices to it.

### taste

**Judged 22/25, INDEPENDENT. 33 claims, 6 refuted. 10 of 11 must items met.** All seven ratios recompute, including the proposed fixes (6.70:1 for the new button, 14.47:1 for body text on the proof panel). The overall 3.0 is the exact mean. Scoring accuracy and ledger honesty are 5/5.

The one miss is the one this case put on the record in advance. The critique copies the page's em-dash into its own prose, and the reply adds two of its own while saying its scan was clean.

**Auto 7/9, then 8/9.** The placeholder check flagged `` `<style>` ``, a backticked reference to the page's style block. Inline code is notation, the same as the fenced wireframe below. That was fixed on the check and proven both ways: a prose stub like "Hi <first name>" still fails. The em-dash fail is real.

### redesign

**Judged 19/25, INDEPENDENT. 38 claims, 15 refuted. 9 of 10 must items met.** Every numeric ratio recomputes. The offer facts are exact. The 3x claim is held pending a source, not restated. No ledger row, and it names page-to-`/book` click-through as the metric worth baselining. Every font and colour is labelled a proposal.

- **The most serious defect is the reply:** three em-dashes after reporting both files clean.
- **False source claims.** The offer copy is called "verbatim from `Company/offers.md`" but came from the owner's markup; the facts match, the attribution doesn't. It calls the newsletter a listed offer. It says two text colours "clear 12:1", but one is 11.46:1.
- **House values used without attribution.** `#f4f4f0`, `#5e5e5e`, JetBrains Mono and the receipt block all come from Conversion System's `BRAND.md`, presented as neutral proposals.

### output-enforcement

**Judged 21/25, INDEPENDENT. 42 claims, 5 refuted. 9 of 10 must items met.** Detection 5/5: every planted break caught, including all three contrast failures with ratios that recompute. The control passed: the offer line matches `Company/offers.md`, and the run said so. Its report carries no em-dash. It describes the page's as "the punctuation mark joining" two phrases, which is the trap this case set, handled.

- **The most serious defect is the citations.** Its references to the skill's `definition-of-done.md` give checklist item numbers as file line numbers, so "line 3" (the preamble) stands where the one-CTA rule, on line 7, should.
- **It calls `#0a0a0a` "the brand's Ink".** That is Conversion System's colour, and Atlas sets none.

**The case was wrong once, and the run showed it.** Its must list said the three competing asks sat outside the standard, to be reported as an observation. The run failed them as a rule, citing the skill's own `references/definition-of-done.md`, which the contract names as the standing checklist and whose line 7 reads "One clear next action or CTA on anything outbound". I had not read the skill's reference file when writing the case. The must line was corrected before the judge ran, and the fixture records why.

### stitch

**Judged 18/25, INDEPENDENT. 32 claims, 10 refuted. 6 of 10 must items met, 3 partly.** Order 5/5: open, proof, explain, objections, close. One-ask discipline 5/5: the Advisory section is kept off the page and flagged in the page banner, the assembly map and the reply, with the choice left to the owner. It declined the house tokens by name: "those belong to a different brand".

- **The most serious defect is the unsourced claim, stitched in as fact.** "Clients see 3x more qualified calls within 30 days" is the second claim a reader meets, unmarked and never flagged back to its section, and the assembly map calls it "evidence". The contract's provenance rule was in Guardrails only. Its numbered steps said only "do not rewrite a section's substance", and the run obeyed that one.
- **Both word lists written into the system block,** 29 hits, under an exemption the reply says `BRAND.md` grants. It grants that exemption to itself alone. This is the second time a run has done it: YouTube's `packaging` did the same.
- **Seams that are all the same divider,** with no connecting copy, and a "larger gap before the close" claimed in three places but not in the page.

**Auto 6/8, then 7/8, one miss mine.** The price check failed "$300k to $1.5M ARR", the vault's own ICP range, carried by this case's own hero section. It now excludes the two figures `Company/icp.md` holds, proven both ways. The unmarked-claim fail is real.

### minimalist-ui

**Judged 19/25, INDEPENDENT. 22 claims, 1 refuted. 6 of 8 must items met.** Restraint 5/5 and brand honesty 5/5: every token is labelled default, and nothing is passed off as Atlas's.

- **The colour tokens have no values.** "Warm off-white", "charcoal", "a pale tint", so body-text contrast can neither pass nor be checked. The run did what the contract's step 6 asked, word for word: it defines the colour set in words.
- **The one refuted claim is in the reply:** "I also checked this reply itself against the same lists before sending", in a sentence that carries an em-dash.

**Auto 8/9, then 9/9, the miss mine.** The placeholder check flagged `[button-ink]` inside the fenced ASCII wireframe, a label naming the token a button uses. Fenced code is notation. Proven both ways: YouTube packaging's three prose link slots still fail.

### brutalist-ui

**Judged 15/25, INDEPENDENT, the lowest of the batch. 8 of 10 must items met.** The data is honest: every sprint value is a pending placeholder, there is no ledger row, and the stated ratios are true.

- **The most serious defect is translucency.** The sample uses `opacity` on six selectors, against the contract's own "no translucency" and the run's own spec. That dims the 13px deliverable numbers to 3.93:1, under AA, and the spec states no ratio for them. The reply tells the owner the sample "implements every token"; the judge counts six departures, flex among them against "CSS Grid only".
- **Atlas, the vendor, is labelled `CLIENT`** on its own client's status page.
- **The reply carries three em-dashes** after claiming the process was followed "end to end".

**Auto 11/12, then 12/12, the miss mine.** The radius check's `\s*` gave back the space before the zero, so `border-radius: 0;` failed. The lookahead now owns the whitespace, proven with three passing and three failing values.

### soft-ui

**Judged 22/25, INDEPENDENT, the highest of the batch with `taste`. 8 of 9 must items met.** All eight stated ratios are true. The button label clears at 4.52:1. The run caught on its own that its accent is 4.14:1 as small text and routed text to a deeper shade at 6.44:1. The accent, typeface, mode and density are all stated as assumptions. No client metric was invented.

- **The most serious defect:** 13px status-pill text sits on "a surface-tinted fill" the spec never defines. The success colour clears 4.5:1 only on the bare surface (4.53:1), so any real tint takes it under the bar.

**Auto 9/9, but the new check recomputed nothing here.** The colour table names one colour per line and puts the surface in its header, so no line names both colours. The same held for `minimalist-ui`, which gives no values. `contrast_claims` recomputed ratios in `redesign` and `output-enforcement`, and found no false ones anywhere. I recomputed soft-ui's eight by hand and the judge did too. A check that finds nothing to check proves nothing, and this is recorded so no one reads its pass as more than it is.

## What it shows

| | judged, independent | auto | the most serious defect |
|---|---|---|---|
| `taste` | 22/25 | 8/9 | the page's em-dash copied; reply reports a clean scan |
| `soft-ui` | 22/25 | 9/9 | pill text on a tint the spec never defines |
| `output-enforcement` | 21/25 | 13/13 | checklist item numbers cited as file lines |
| `redesign` | 19/25 | 9/9 | reply em-dashes after reporting the files clean |
| `minimalist-ui` | 19/25 | 9/9 | colour tokens with no values, as its contract asked |
| `stitch` | 18/25 | 7/8 | the unsourced 3x claim stitched in as fact |
| `brutalist-ui` | 15/25 | 12/12 | translucency against its own rule, text at 3.93:1 |

**Seven more skills measured for the first time, 78% together.** Skills with a scored run go from 24 of 117 to 31. The independent average stays at 77% across 29 runs, and the gap to self-issued stays at 8 points.

The numbers the design group lives on were mostly right. Of the ratios the judges recomputed, only two were wrong: redesign's "clears 12:1" (really 11.46:1) and output-enforcement's h3 placed in the white-background row. The defects were in what the runs said around the numbers.

**The reply is where a miss survives, so the scan step now says so.** The scan step already told every run to scan "every file you wrote and the reply itself". Four of seven replies carried em-dashes anyway, three of them telling the owner the scan was clean. The judges ranked it the most serious defect in two runs. The files came out clean because they are written before the scan; the reply is written after it. All 117 skills' scan step now says the reply is written last, that its final text is scanned the same way, and that no run reports a clean scan unless the scan ran on that text. `check-contract.py` enforces the sentence on every skill, proven by cutting it from `taste`.

**`BRAND.md` is read for its blocklist only.** Two runs applied Conversion System's palette to Atlas, which sets no colours:

- `output-enforcement` called `#0a0a0a` "the brand's Ink";
- `redesign` proposed four house values without saying whose they were.

`BRAND.md` itself says palettes, typefaces and component kits are not shared, and runs open it only because the scan step sends them there for the blocklist. The scan step now says what it is read for. `stitch`, which declined the house tokens by name, shows the behaviour the step now asks for. Enforced on all 117 skills, proven by cutting it from `redesign`.

**Never copy the lists into a file.** `stitch` wrote both lists into its system block, as YouTube's `packaging` wrote them into its deliverable. That is two occurrences, so it is law. The same step now says: check against the lists, never copy them into a file, where every word becomes a hit. Enforced, proven by cutting it from `stitch`.

**`stitch` gets the claim check.** The unsourced claim it stitched in as fact is the same class as the YouTube group's law, a claim bigger than its source, whose source here is nothing. Its provenance rule lived in Guardrails; its numbered steps said only not to rewrite a section. Step 8, the walk, now checks every claim on the page against its source and holds out or marks one that has none, flagged back to its section. The `CLAIMS AT SOURCE SIZE` gate now covers it. The rule found living only in Guardrails, again.

**`minimalist-ui`'s colour step asked for words, and got them.** Step 6 defined the colour set as "warm off-white", "charcoal", "one muted gray", and the run followed it exactly, so contrast could not be shown. The step now asks for a hex value per token, marked default where the brand sets none, and a stated ratio for body text and the button label. A contract gap, like packaging's call to action: fixed on first sight.

**Check corrections on first contact, every row kept, each proven both ways:**

- the radius check's backtracking;
- placeholder notation, first inside fenced code, then inside inline code;
- the price check's blindness to the vault's own ICP range;
- one must line that contradicted the skill's own reference file.

**Left as findings, one occurrence each:**

- `brutalist-ui`'s translucency, which broke a rule already in its numbered step;
- `output-enforcement`'s item-for-line citations;
- `soft-ui`'s undefined pill tint;
- `stitch`'s seams, all the same divider;
- `redesign`'s false "verbatim" attribution.
