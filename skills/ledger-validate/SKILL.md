---
name: ledger-validate
description: Research a claim, a price, competitors or a number for a Ledger venture. Use when the user says "validate the thesis", "validate pricing", "validate assumption A-nn", "research comparables", "who are the competitors", "what do competitors charge", "pressure-test the model", "is $X/month realistic", "check the regs", "is that legal here", "what is the going rate", "find the benchmarks", "sanity-check this number". The research arm of Ledger. Takes a claim (a number, a comparison, a "they will" about a third party, a regulation's reading), an assumption id from docs/canon/assumptions.md, or a whole document, and does the legwork a human would otherwise be asked to do - classifies the claim, researches comparables, competitors, pricing, demand signals, regulations, and cost benchmarks via web search and fetch, pulls the venture's own history from connected systems (Pipedrive, QuickBooks), reasons about base rates and best/base/worst sensitivity, triangulates at least two dated sources per number, and returns a verdict per claim (CONFIRMED, NARROWED with the new range, REFUTED, or UNTESTABLE-NEEDS-FIELD-TEST with the cheapest real-world test designed and a pass/fail threshold). Writes the evidence into the assumptions register and a dated docs/validation/ report, mirrors to Notion Assumptions, refreshes the standing "Competitors and comparables" section of docs/canon/market.md, and proposes the concrete plan change for the owning decision tier, never applied silently. Also runs when ledger-critic (Check 2, before any escalation) or ledger-discovery (Stage 0 sniff test, Stage 2 before the canon spar, Stage 3 epic typing) invokes it. Never invents a number; research never substitutes for a field test on behavior.
---

# Ledger-Validate Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Owner ruling 2026-08-22: agents challenge before humans decide. Until this skill existed, the critic could only flag an unconfirmed assumption and hand it to the mentor, which turned every spar into a homework list for a person. That is backwards. Most of the claims a business plan leans on can be researched in an afternoon by an agent that knows where to look: what furnished rentals in the county actually list for, whether insurers pay housing vendors directly, what a competitor charges, what the city says about leases under 30 days, what a contractor referral fee looks like in this trade. This skill does that work first, comes back with dated evidence, and says which way the claim moved: confirmed, narrowed to a range, refuted, or not answerable from a desk. Humans still decide. Agents do the legwork.

The second half of the purpose is teaching (brief principle 7). Every validation report shows the search strategy, the sources found, and why one source outranks another, so the operator can repeat the method without the agent next time. A validation the operator cannot reproduce has taught nothing.

## Trigger phrases

Trigger phrases are in the frontmatter description. Three entries:

- A human asks directly: "validate the thesis", "validate pricing", "validate assumption A-07", "research comparables", "who are the competitors", "pressure-test the model", "is $9k a month realistic", "check the regs".
- ledger-critic calls it inside Check 2 (does the plan lean on an unconfirmed assumption). The critic batches every unconfirmed assumption the document leans on and sends them here in one call; only what comes back UNTESTABLE-NEEDS-FIELD-TEST or REFUTED-with-a-plan-change-needed goes on to the mentor.
- ledger-discovery calls it in Stage 0 (the proof point and the top three assumptions before the sniff-test decision), Stage 2 (the whole assumptions register before the canon spar), and Stage 3 (to decide whether a Research epic is a field test or is just desk work this skill should have done).

Disambiguation: "validate the thesis" means every claim in `docs/canon/investment-thesis.md` plus the register entries it leans on. "Validate pricing" means the price and terms in `docs/canon/offer.md` and every competitor rate in `docs/canon/market.md`. A bare assumption id means that one entry.

## Inputs

- **A claim**, in one of three forms: free text ("$9k/month insurance-paid midterm rent is repeatable"), an assumption id (`A-07`), or a document path (`docs/canon/investment-thesis.md`, a phase PRD, an epic plan). A document is decomposed into its claims first (step 1), then each claim runs the process.
- `docs/canon/assumptions.md`: the register. Every claim validated here must map to an entry; a claim with no entry gets one (status `unconfirmed`) before research starts, so the verdict has somewhere to land.
- `docs/canon/market.md`, `offer.md`, `economics.md`, `legal-regulatory.md`: what the venture currently believes, so the verdict can say what changed.
- `.ledger/config.md`: roles, decision tiers, connectors present, the venture's geography (city, county, state) which scopes every comparables search.
- Connectors, if present: Pipedrive (or the CRM), QuickBooks, Calendar, Drive. Absent connectors narrow the methods available; say so in the report rather than guessing what the books would have shown.

## Reconcile on claim

On claiming the venture, before any step below:

1. Pull first: `git pull --ff-only origin main` (`references/sync-discipline.md`).
2. Read the Notion deltas since the last session of record (task states, epic states, dates, and notes that changed while no session was watching) and fold them into the working picture.
3. A gate this skill opened (a Tasks row with Kind `gate`) that is now `done` with an `Answered` date means its step continues from where it stopped, with the recorded answer; `todo` means say so in one line and stop again; `dropped` means treat it as declined.
4. Flag anything that looks like a replan trigger before doing this skill's own work (design brief principle 11).

## Process

### Step 1: Decompose and classify

For a document input, list every claim the document leans on: each number, each "X will do Y" about a third party, each "the rules allow", each timeline, each conversion rate. Map each to a register entry or create one. Present the list before researching; the human may strike claims that are already settled or add one the sweep missed. For a single claim, skip the list and classify.

Classify every claim as exactly one kind. The kind picks the methods (step 2) and the sources that count (step 3).

| Kind | What it sounds like | Example (Harbor Lane) |
|---|---|---|
| Market size / demand | "there are enough of them", "this happens N times a year here" | displaced-family housing claims in the county per year |
| Pricing / comparables | "we can charge $X", "the market rate is" | $9k/month for a furnished 3-bedroom on a 2-6 month term |
| Competitor landscape | "nobody does this", "the others charge", "we are the only" | who else offers ALE housing to insurers locally |
| Unit cost / benchmarks | "it costs about", "margin is", "a cleaner runs" | furnishing cost per unit, turnover cost, referral fee norms |
| Regulatory / legal | "the city allows", "we do not need a license", "insurers can pay us directly" | short-term vs midterm lease rules, occupancy tax, vendor status with carriers |
| Channel / conversion rates | "1 in 5 contractors will refer", "a listing converts at" | contractor-to-placement rate, Furnished Finder inquiry rate |
| Timeline feasibility | "we can place a family in 10 days", "the entity takes a week" | time from loss event to move-in, LLC formation turnaround |
| Customer behavior | "families will choose furnished over a hotel", "adjusters prefer one vendor" | what the ICP does when offered the choice |

A claim that spans two kinds (a price that depends on a regulation) is split into two claims with two ids. Behavior claims get the field-test path (step 2d) by default; research can narrow them but rarely settles them.

### Step 2: Pick methods per kind

Run every method that fits the kind. Record the search strings and the sources tried, including the ones that returned nothing; a failed search is evidence of its own and is what the operator needs to see to repeat the work.

**(a) Public web research (WebSearch, WebFetch).** For pricing and comparables: live listings and rate cards on the platforms the ICP actually uses (for furnished rentals: Furnished Finder, Airbnb monthly, Zillow furnished filter, corporate-housing providers' published rates), filtered to the venture's geography, bedroom count, and term length. For competitors: their sites, their listings, their Google Business profiles, reviews, and any press. For regulations: the city and county code, the state statute, the licensing office's own page, the tax authority's page on occupancy and transient taxes; industry-association summaries only as pointers back to the primary text. For demand: public claims data, disaster declarations, building-permit counts, insurer and industry reports, local news counts of loss events. For cost benchmarks: supplier rate cards, trade-association surveys, published contractor or cleaner rates in the area. Note every source's date; a listing seen today is dated today, a report carries its own publication date.

**(b) Connected data (the venture's own history).** If Pipedrive or the CRM is connected: the real conversion counts by stage, time-in-stage, source of every won deal. If QuickBooks is connected: what was actually invoiced, to whom (a carrier, a family, a contractor), when it was paid, and the actual cost lines. If Calendar is connected: how long placements actually took from first contact to move-in. This is the strongest evidence the venture can have for channel and timeline claims, and it is always `agent-observed`. When a connector is absent, write "not connected; the books would settle this" and move on.

**(c) Structured reasoning (base rates and sensitivity).** For every quantitative claim, build a best / base / worst case from the sources found, and state what has to be true for the base case: "base case holds if the county sees at least {{n}} covered losses a month and one in {{m}} reaches a contractor we know." Use base rates from the research, never from memory. Sensitivity is the answer to "which input, if wrong by half, breaks the plan"; name that input. This method never produces a number on its own; it arranges numbers that steps (a) and (b) found.

**(d) Field-test design (for what a desk cannot answer).** Customer-behavior claims, third-party willingness ("the contractor will refer"), and anything where the only real source is the person in question. Do not fake a finding. Design the cheapest real-world test the operator can run this week: five calls with a two-question script, one listing posted at the proposed price, a one-page landing page with a single call to action, one adjuster asked one question. Each test carries: what is done, by whom (from the RACI), by when, what is counted, the pass threshold and the fail threshold (a number, not a feeling), and what each outcome changes in the plan. The test is the verdict's deliverable; it becomes a Research epic in ledger-discovery Stage 3 or ledger-scoping.

### Step 3: Triangulate

A quantitative claim needs at least two independent sources that agree within a stated tolerance before it can be CONFIRMED; one source NARROWS at best. Independent means different publishers, not two pages of the same site. Every source carries: URL or connector query, the date seen, the date the source itself carries, and a quality grade:

| Grade | What it is |
|---|---|
| Primary | the venture's own books or CRM; the statute or code itself; a live listing or rate card seen today |
| Secondary | an industry report, a platform's published market data, a trade association's survey |
| Anecdotal | a forum post, a single operator's blog, a news quote; useful for direction, never for a number |

Two anecdotal sources do not add up to a confirmation. Where sources disagree, report the spread and say which is more recent and more primary. Where nothing was found, say so; absence of evidence is reported as absence, never as "no competitors".

### Step 4: Verdict per claim

One verdict per claim, with confidence and what would change it.

| Verdict | Meaning | Register status | Goes to |
|---|---|---|---|
| CONFIRMED | two or more independent sources agree with the claim within tolerance | `confirmed ({{date}})` | clears the critic's check; no human needed |
| NARROWED | the claim is directionally right but the evidence gives a different or tighter range | `confirmed ({{date}}), range {{x}} to {{y}}` | a plan-change recommendation to the owning tier; the critic issues REVISE with the evidence |
| REFUTED | the evidence contradicts the claim | `refuted ({{date}})` | a plan-change recommendation; escalates to the mentor if the change touches canon, a gate metric, or a kill criterion |
| UNTESTABLE-NEEDS-FIELD-TEST | a desk cannot settle it; the field test is designed | stays `unconfirmed`, evidence column holds the test | escalates to the mentor with the test as the proposed epic |

Confidence is `high`, `medium`, or `low`, and is justified in one line: the number and grade of agreeing sources, their age, the geography match. "What would change it" names the single observation that would flip the verdict: a carrier's written vendor policy, a month of CRM data, the city code being amended.

### Step 5: Write the evidence down

1. **Register entry** in `docs/canon/assumptions.md`: update Status, write the evidence obtained into the evidence column (one line: verdict, range, source count, date), and append a line under "Status changes" with the date, the transition, the sources, and "recorded by ledger-validate". Entries are never renumbered and a refuted entry stays in the table.
2. **Validation report** at `docs/validation/YYYY-MM-DD-<slug>.md` (slug from the claim or the document name). Sections: the claim as stated and its id; kind; the search strategy (every query, every site, what each returned); the sources table (URL, date seen, source date, grade, the figure or fact it gave); the triangulation (spread, agreement, tolerance); best / base / worst with what has to be true; the verdict with confidence and what would change it; the field test if one was designed; the recommendation (step 6). The report is written so the operator can re-run it.
3. **Notion mirror**: update the matching Assumptions row (Status, Evidence) per `references/notion-schema.md`; read it back and confirm the status landed. Repo-only ventures skip this with the standard loud warning.
4. **Market canon refresh** (step 7) when the claim touched competitors, comparables, or pricing.
5. **Commit and push** (0.11.0): the register, the validation report, and the market refresh, commit and push with the commit-and-push block from `references/sync-discipline.md` (`git status --short`, read it; stage by name; commit; `git push origin main`; `git status -sb` clean); the Notion Assumptions write (item 3) and the push are one step. In batch mode (a critic or discovery call) the calling skill's own push at its stage boundary covers this when it follows immediately; a standalone run pushes here.

### Step 6: Strengthen: the recommendation by tier

A verdict that does not change the plan is trivia. For every NARROWED or REFUTED verdict, and for every CONFIRMED verdict that tightens a number the plan uses loosely, write one concrete plan change:

- **Reprice**: offer.md's price moves into the observed range; state the new number and its basis.
- **Narrow the ICP**: market.md's ideal customer drops a segment the research shows is not there or not payable.
- **Add a contingency**: a second channel or a fallback price when the base case depends on one input the research found fragile.
- **Change a gate metric or kill criterion**: the phase plan's target moves to what the comparables make achievable, or the kill date moves to when the evidence will exist.

Each recommendation carries the decision tier from `docs/governance/decision-rights.md` that may apply it (a price is typically `decide-with-review`; a gate metric or a deal term is `escalate`), the person who holds that tier by name, and the skill that applies it (ledger-replan for canon and the phase plan; ledger-scoping or ledger-discovery for a PRD in progress; the epic owner for a plan). Nothing is applied by this skill. The recommendation is written into the validation report and presented in the turn as buttons for the tier holder when they are present, or, when they are not, as a tier-decision gate owned by them (ledger-inbox's create-gate helper; Notes: the verdict line and the recommendation; phrase `decide <task name>`) with a form-3 footer naming the gate.

### Step 7: The standing "Competitors and comparables" section

`docs/canon/market.md` carries a section headed `## Competitors and comparables (refreshed by ledger-validate)`. This skill owns it and rewrites it, in place, whenever a validation touches pricing, competitors, or comparables. Contents: a dated competitor table (name, what they charge, the term and unit the price is for, channel, URL, date seen); a dated comparables table (listing or rate card, location, size, term, price, URL, date seen, grade); the observed range for the venture's own offer; and a "last refreshed" date. The critic's check for "comparables and competitors present and dated" reads this section; if it is absent or older than the refresh interval in `.ledger/config.md` (default 90 days), the critic issues REVISE and this skill fills it. Rewriting this section is the one canon write this skill makes, because it is a dated observation, not a decision; the rest of market.md stays locked.

## Batch mode (when ledger-critic or ledger-discovery calls)

A calling skill hands over a list of assumption ids, or a document path, and expects a verdict table back in one call. Batch mode runs the same process with these differences:

1. **One report, many claims.** The report file is named for the document (`docs/validation/2026-08-22-prd-phase-0.md`), with one section per claim, and the verdict table at the top so the caller can read it without the body.
2. **Shared searches are run once.** Ten claims about the same county share the comparables pull; the report says which claims each search served.
3. **Order by what blocks the most.** Kill criteria and gate-metric inputs first, then the thesis proof point, then prices, then everything else. If the session runs out of time the blocking claims have verdicts.
4. **The caller gets the table and nothing else decides.** The verdict table is:

```
| Id | Claim (short) | Kind | Verdict | Confidence | Range / test | Recommendation (tier, holder) |
```

ledger-critic reads it as: CONFIRMED clears the claim for Check 2; NARROWED becomes a REVISE finding quoting the range and the source; REFUTED becomes a REVISE finding if the fix stays inside the document, or an ESCALATE if the fix is a canon change, a gate metric, or a kill criterion; UNTESTABLE-NEEDS-FIELD-TEST always escalates with the designed test as option [1]. ledger-discovery reads it as the input to the sniff-test decision (Stage 0), the researched register the critic then attacks (Stage 2), and the list of field tests that become Research epics (Stage 3).

5. **Nothing is skipped for being obvious.** A claim the caller marks "surely fine" still gets at least method (c) and one search; the cheap ones are exactly the ones that turn out to be the fake-precision smell.

## Geography, unit, and term scoping

Comparables are worthless if they are for the wrong place, size, or term. Before any search, fix three scopes from canon and the config and print them in the report header:

- **Geography**: the city and county from `.ledger/config.md` (or `market.md`), plus the radius the ICP would actually accept (a displaced family stays near the damaged home and the children's school; a corporate traveler does not care). Widen only when the local pull returns fewer than three comparables, and say so.
- **Unit**: what one unit of the offer is (a 3-bedroom furnished house; one placement; one month). A per-night listing is converted to per-month with the arithmetic shown, and a cleaning fee or utilities inclusion is noted because it moves the comparison.
- **Term**: the length the offer sells (2 to 6 months for midterm). Monthly-stay listings, corporate-housing rate cards for 30+ nights, and lease listings under a year are comparables; nightly short-term listings and 12-month unfurnished leases are bounds, not comparables, and are labeled as bounds.

Every comparable in the sources table carries all three scopes so a reader can reject one that does not fit.

## Staleness and refresh

Evidence ages. Each register entry validated here carries the date, and `.ledger/config.md` may set `validation_refresh_days` (default 90). Rules:

- A CONFIRMED or NARROWED entry older than the refresh interval is treated by the critic as unconfirmed for pricing, comparables, and demand claims (markets move), and as still confirmed for regulatory claims unless a source date newer than the entry says the rule changed.
- ledger-closeout lists every entry past its refresh date in the look-back, and this skill refreshes them in one batch before the next phase's scoping.
- The "Competitors and comparables" section of `market.md` carries its own "last refreshed" date; the critic's check reads that date, not the register's.
- A refresh never deletes the prior evidence; the register's "Status changes" list grows by one dated line, and the prior validation report stays in `docs/validation/` as history.

## The report, section by section

`docs/validation/YYYY-MM-DD-<slug>.md`:

```
# Validation: {{claim or document}} ({{date}})

- Requested by: {{human | ledger-critic | ledger-discovery stage N}}
- Scope: {{geography}}, unit {{unit}}, term {{term}}
- Connectors used: {{Pipedrive | QuickBooks | Calendar | none connected}}

## Verdicts

| Id | Claim | Kind | Verdict | Confidence | Range / test | Recommendation (tier, holder) |

## {{A-nn}}: {{claim}}

### Search strategy
{{each query or connector pull, the site or system, what it returned, in the order run}}

### Sources
| # | Source | URL or query | Date seen | Source date | Grade | What it says |

### Triangulation
{{agreement, spread, tolerance, which source outranks which and why}}

### Best / base / worst
| Case | Figure | What has to be true |

### Verdict
{{verdict}}, confidence {{high|medium|low}} because {{one line}}.
What would change it: {{one observation}}.

### Field test (UNTESTABLE only)
- What: {{the action}}
- Who: {{owner from RACI}}, by {{date}}
- Counted: {{the observable}}
- Pass: {{threshold}}; fail: {{threshold}}
- If pass: {{plan consequence}}; if fail: {{plan consequence}}

### Recommendation
{{the plan change}}; tier {{tier}}, decided by {{name}}, applied via {{skill}}.
```

Every section is present for every claim; a section with nothing in it says why ("no connector; the books would show this").

## Worked example: Harbor Lane, "$9k/month insurance-paid midterm rent is repeatable"

Register entry A-03 (illustrative), leaned on by `investment-thesis.md` (the proof point) and `economics.md` (the revenue line). Decomposed into four claims, because "repeatable" hides four bets:

| Id | Claim | Kind |
|---|---|---|
| A-03a | A furnished 3-bedroom in {{county}} rents for around $9k/month on a 2-6 month term to a displaced family | Pricing / comparables |
| A-03b | The insurer pays the housing vendor directly under the policy's additional-living-expense (ALE) coverage, rather than reimbursing the family | Regulatory / legal |
| A-03c | Disaster-recovery contractors refer displaced families to a housing provider as a matter of course, and some expect a referral fee | Channel / conversion + Unit cost |
| A-03d | Enough covered losses happen in {{county}} each month to fill {{n}} units | Market size / demand |

**A-03a, methods (a) and (c).** Search strings logged in the report: "furnished 3 bedroom monthly rental {{city}}", "{{city}} corporate housing 3 bedroom rate", "{{city}} insurance housing furnished", plus Furnished Finder and Airbnb monthly-stay filters for {{city}}, 3+ bedrooms, 30+ nights. Record every live listing as a comparable: address area, size, term, monthly price, date seen. Corporate-housing providers' published rate cards count as a second independent source. Triangulate: the observed range is {{observed range}} across {{n}} listings and {{m}} rate cards seen {{date}}; the venture's $9k sits {{inside the range | above the top of the range by {{x}} | below it}}. Sensitivity: the base case holds if insurer-paid placements sit at the top of the furnished range, which is a separate claim (A-03b), so A-03a alone can at best be NARROWED to the observed range. Verdict shape: NARROWED, confidence {{medium}}, "what would change it: three ALE placements invoiced through QuickBooks at the claimed rate."

**A-03b, method (a) with primary sources.** Search: "additional living expense direct bill housing vendor", "ALE housing provider insurer payment", the state insurance department's consumer page on ALE, and the public vendor-enrollment pages of the temporary-housing companies that work with carriers (they describe the direct-bill arrangement in their own words). Grade: the state department page and the carrier-facing vendor pages are primary for "does this arrangement exist"; they are not evidence that any particular carrier will direct-bill Harbor Lane. Verdict shape: CONFIRMED that direct-bill ALE housing is a standard arrangement ({{source count}} sources, dated), NARROWED on who gets it: carriers typically route through established temporary-housing networks, so the claim "the insurer pays us directly" depends on enrollment with those networks or a per-claim agreement with the adjuster. Recommendation: add a Setup epic for vendor enrollment, tier `decide-with-review`, and a contingency (family-pays-then-reimbursed terms in offer.md) for placements without direct bill.

**A-03c, methods (a), (b), and (d).** Desk research on referral norms: trade forums and contractor-association pages on housing referrals, any published referral-fee ranges for the restoration trade ({{observed norm}}, grade anecdotal unless a trade body publishes it). Connected data: if Pipedrive holds the contractors that referred the first placements, count them and the time-to-referral. Then the field test, because "contractors refer as a matter of course" is behavior: the operator calls five restoration contractors not already in the CRM with a two-question script (do you currently refer displaced families anywhere; would a dedicated furnished-housing partner be useful, and what would you expect in return). Pass: {{k}} of 5 say they refer today or would; fail: fewer than {{j}} of 5. Owner: Kira (RACI, partner relationships). By: {{date}}. Verdict shape: UNTESTABLE-NEEDS-FIELD-TEST with the test attached; the test becomes a Research epic in Phase 0.

**A-03d, method (a).** Search: state insurance department claims statistics by county, FEMA and state disaster declarations for the area, local fire department incident counts, building permits for fire and water restoration. Most of these are annual and coarse; the report says so. Verdict shape: NARROWED to {{observed range}} covered losses per year with confidence `low`, and a recommendation that the Phase 0 gate metric be restated in placements the pipeline can show rather than in market-share terms the data cannot support.

**Roll-up for the thesis.** "$9k/month insurance-paid midterm rent is repeatable" is NARROWED: the rate is within or near the furnished range ({{observed range}}), the direct-bill mechanism exists but requires enrollment or per-claim agreement, the referral channel is untested and has a field test designed, and demand is coarsely bounded. Recommendation to the mentor and investor (tier `escalate`, because it touches the thesis): restate the proof point as "{{n}} insurer-paid placements at {{observed range}} within Phase 0", and add the enrollment Setup epic and the contractor field test as Phase 0 epics. Every figure in the real report carries its URL and date; none of the placeholders above are numbers.

## The turn (what the human sees)

The report is for the record; the turn is for the decision. After writing the files, report in this order:

1. **One line per claim**: the id with its claim text (cite and define), the verdict, the confidence, and the range if narrowed. Example shape: "A-03a (a furnished 3-bedroom rents for about $9k/month on a 2-6 month term): NARROWED to {{observed range}}, medium confidence, {{n}} listings and {{m}} rate cards seen today."
2. **What moved**: which register entries changed status and which canon section was refreshed.
3. **Field tests designed**: each with owner, date, and pass/fail threshold, in one line each.
4. **Recommendations**, grouped by tier, each with the holder's name. If the holder is in the session, present them as buttons (AskUserQuestion): "Apply via {{skill}}" / "Reject, keep the plan" / "Park for the next readout". The pick lands in `docs/governance/decision-log.md` with the tier. If the holder is not present, create a tier-decision gate owned by them (ledger-inbox's create-gate helper; Notes: the verdict line and the recommendation; phrase `decide <task name>`) and end with a form-3 footer naming the gate.
5. **How to repeat this**: two or three lines naming the searches and filters that did the work, so the operator can run them in a browser next month. This is the teaching line and it is never skipped.

Then the next-step footer, last.

## Hard rules

1. **Never invent a number.** A figure this skill writes anywhere (register, report, market.md, the turn) has a source and a date next to it, or it is a placeholder marked as such. "About $X" with no source is the fake-precision smell and the critic will catch it in the validator's own output.
2. **Two independent sources per quantitative claim** before CONFIRMED; one source narrows. Same-publisher pages are one source.
3. **Research never substitutes for a field test on behavior.** A claim about what a customer, partner, or third party will do is settled by them doing it, or by their books showing they did. The desk can narrow it and design the test; it cannot confirm it.
4. **Every recommendation carries the decision tier and the person.** Nothing is applied by this skill; the tier holder decides, through the skill that owns that document.
5. **The one canon write** this skill makes is the dated "Competitors and comparables" section of market.md. Everything else in canon is locked to it.
6. **PII rules are ledger-intake's.** Names, phones, and emails of partners found in public sources are business data and may land in the report and in Notion Partners/People, tagged `contains-contact-data`. Government IDs, account numbers, and credentials encountered in any source are never copied. Nothing personal goes into a search query.
7. **The operator learns the method.** Every report shows the search strategy and the source ranking so Kira (or any operator) can repeat it. A report that only shows the answer fails this rule.
8. **Absence is reported as absence.** "No competitor found for {{query set}}" is the finding; "there are no competitors" is a claim this skill is not allowed to make.
9. **Verify every Notion write**; read the Assumptions row back before reporting the status moved.
10a. **A standalone run pushes its evidence** (`references/sync-discipline.md`); a batch run leaves the push to the caller's stage boundary and says so. `git add -A` only after `git status --short` was printed and read.
10. **No em-dashes**, in reports or turns. **Plain English and cite-and-define** on every human-facing turn (`references/plain-english.md`, `references/cite-and-define.md`): every assumption id carries its claim, every verdict carries its meaning. **The next-step footer** per `references/next-step.md` ends every turn; button turns exempt.

## Outputs

- `docs/canon/assumptions.md`: Status and evidence updated per validated entry; a dated line under "Status changes" for each transition.
- `docs/validation/YYYY-MM-DD-<slug>.md`: the report, one per claim or per document batch, with the search strategy, sources table, triangulation, best/base/worst, verdict, field test if any, and recommendations by tier.
- `docs/canon/market.md`: the "Competitors and comparables (refreshed by ledger-validate)" section rewritten with a refresh date, when pricing, competitors, or comparables were touched.
- Notion Assumptions rows updated and read back.
- In the turn: one line per claim (id, claim, verdict, confidence, range if narrowed), the recommendations as buttons for the tier holder if present, the field tests listed with owner and date, and the footer.
- When invoked by ledger-critic: a verdict table the critic consumes to clear Check 2, revise with evidence, or escalate only the UNTESTABLE and REFUTED-with-plan-change items.

## What this skill does NOT do

- Does not decide. The mentor and investor apply or reject every recommendation at the named tier; the operator applies plan-level changes to their own epic plan.
- Does not patch canon beyond the dated comparables section. ledger-replan, ledger-closeout, and ledger-discovery own canon edits.
- Does not run the field test. It designs it with a threshold; the operator runs it as a Research epic, and ledger-acceptance scores it.
- Does not critique. ledger-critic judges whether the plan is sound; this skill only reports what the world says about a claim.
- Does not confirm behavior from a desk. A partner's intent, a customer's choice, and an adjuster's preference stay `unconfirmed` until observed.
- Does not touch NDLC, GitHub, or any code. A Build epic's technical feasibility is NDLC's question.
