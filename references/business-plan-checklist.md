# Business plan checklist: the deep interview ledger-discovery must complete

This is Stage 1 of discovery. Canon cannot be generated until every section below has
either a recorded answer or a recorded "unconfirmed" assumption. The interview produces
`docs/discovery/interview-transcript.md` (what was asked, what was answered, by whom) and
seeds every canon doc in `docs/canon/` and `docs/governance/`.

## The three rules of the interview

1. **Never invent.** If the operator does not know, the skill writes the gap into the
   Assumptions Register (`docs/canon/assumptions.md`) with status `unconfirmed`, names the
   evidence that would confirm it, and moves on. A plausible-sounding number the skill made
   up is worse than a blank: the critic will later attack the plan for leaning on it, and
   the operator will not know it was guessed.
2. **Driver is not operator.** The person typing may be the mentor (Avery driving for Kira).
   Every question is addressed to the operator by name ("Kira, who pays the deposit?").
   The transcript records `answered by:` on every answer. An answer the mentor gave on the
   operator's behalf is marked `answered by: Avery (for Kira)` and the operator is asked to
   confirm it before canon is generated; unconfirmed proxies land in the register.
3. **Strong answers are specific.** The "strong answer contains" column below is the bar.
   An answer that meets it goes straight into canon. An answer that does not is followed
   up once, then recorded as-is with the gap noted.

Route (Fresh Idea / Existing Business / Takeover / Turnaround) changes emphasis, not the
checklist: an Existing Business interview starts from intake's pre-answers
(`docs/intake/inventory.md`) and asks the operator to confirm or correct rather than
answer cold.

## Section 1: Venture (`docs/canon/venture.md`)

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| What is this business, in one sentence a stranger would understand? | The customer, the thing sold, the money mechanism | Ask for the last time they explained it to a friend; record that |
| Why you, why now? The personal why. | A reason that survives a bad quarter | Record "no stated why"; flag to mentor |
| What is this explicitly NOT? | Two or three adjacent things you will refuse | Leave blank; critic will ask on the first canon spar |
| What does success look like in plain words? | A picture, not a number (the numbers go in goals) | Record as unconfirmed |

## Section 2: Goals by horizon (`docs/canon/goals.md`)

When `docs/discovery/venture-config.md` has `first_goals:` (onboarding J1b, `references/journey.md`), the six-month and three-year goals and the success picture are proposed from it as the recommended options, never asked fresh; only the missing horizons are asked, and the real goal defaults to the six-month goal.

Every horizon gets a financial goal AND an anecdotal one (the story you want to be able
to tell). Horizons: 30 days, 90 days, 1 year, 3 to 5 years.

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| Financial: revenue, margin, or cash in hand at each horizon | A number, a date, and what it is measured from | Register: `unconfirmed`, evidence = "operator sets after economics section" |
| Anecdotal: what will you be able to say happened? | A concrete event ("a contractor called us first") | Record "no anecdotal goal" and ask again at closeout |
| Which of these is the real one (the one you would trade the others for)? | One horizon named | Default to 90 days; note the default was the skill's |

## Section 3: Market, ICP, referral ecosystem (`docs/canon/market.md`)

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| Who is the ideal customer (ICP)? Describe one real person or household. | Situation, urgency, who pays, how they find you | Register as unconfirmed; a Research epic in Phase 0 |
| Who refers them? List every referrer type. | Named categories plus at least one named human per category | Categories only is acceptable; names become an Outreach epic |
| Who competes, and what do they charge? | Three named competitors with a rate each | Register: "competitor rates unconfirmed"; Research epic |
| How are you positioned against them in one line? | A difference the ICP cares about, not a feature list | Leave blank; critic attacks canon for it |
| What is the size of the reachable market, honestly? | A count you can defend (not a TAM slide) | Register as unconfirmed with the source that would settle it |

## Section 4: Offer and pricing (`docs/canon/offer.md`)

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| What exactly is sold? Unit, duration, what is included. | A unit the invoice will name | Cannot proceed; ask again in other words |
| Price, and how it was set | A number plus its basis (cost-plus, market, competitor anchor) | Register: "price unconfirmed"; Research or Outreach epic to test it |
| Terms: deposit, payment timing, cancellation, who pays | Every term the contract will carry | Each missing term is a separate unconfirmed assumption |
| Who signs and who pays, when they differ | Both parties named | Register; this is a legal-regulatory question too |

## Section 5: Economics (`docs/canon/economics.md`)

Unit economics, budget, burn, runway. The critic treats vagueness here as its own smell.

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| Revenue per unit, cost per unit, margin per unit | Three numbers and the assumptions under each | Register each number separately as unconfirmed |
| Fixed costs per month, listed | A list with amounts (rent, software, insurance, the operator's time) | List the categories; amounts unconfirmed |
| The operator's hourly rate for burn | A rate, agreed with the mentor and investor | Default to a named placeholder; flag as unconfirmed in the thesis |
| Expected operator hours per week | A number per phase | Register unconfirmed |
| Budget for Phase 0 and who funds it | Amount, source, and what it buys | Cannot finish the investment thesis without it; flag to investor |
| Runway: how many months before the plan runs out of money at current burn | A month count with the arithmetic shown | Compute from the numbers above; if inputs are unconfirmed, runway is unconfirmed |
| Payback: when does the first unit return its cost? | A date or unit count | Register unconfirmed |

## Section 6: Operations (`docs/canon/operations.md`)

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| Walk me through one customer from first contact to final payment | Every handoff, every tool, every wait | Record the gaps as "operations unknown at step X" |
| What is done by hand today, by whom? | Named people, named tasks | Register; feeds the RACI |
| What tools are in use or intended (CRM, books, calendar, site)? | Named products and who administers each | Default to none; a Setup epic picks them |
| What breaks first when volume doubles? | A named bottleneck | Leave blank; closeout look-forward asks again |

## Section 7: Legal and regulatory (`docs/canon/legal-regulatory.md`)

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| Entity: what is it, where, who owns what percent? | Entity type, state, cap table | Register unconfirmed; Finance/Legal epic in Phase 0 |
| Contracts: which ones exist, which are needed, who drafts? | A list with status each | Every missing contract is a pending action, tracked as an epic or task |
| Local rules: licenses, permits, zoning, registration, tax | Each named with status and source | Register each as unconfirmed; Research epic with a named jurisdiction |
| Insurance: what coverage, what is required vs prudent | Policy types with carrier or "none" | Register unconfirmed; this is often a kill-criteria input |
| Worker status: employees, contractors, the operator themself | Classification per person and the basis | Register; flag to mentor (misclassification is a real liability) |

## Section 8: Investment thesis (`docs/canon/investment-thesis.md`)

Addressed to the operator, but the investor is asked to confirm the deal terms before canon
is final.

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| What is the proof point Phase 0 must produce? | One observable result | Cannot finish; the phase plan depends on it |
| Why will it repeat? The repeatability claim. | A mechanism, not a hope | Register unconfirmed; critic targets this on every thesis spar |
| Deal terms: loan or equity, rate or percent, repayment trigger | Every term named; who signs | Flag to investor by name; thesis is `draft` until confirmed |
| What happens if Phase 0 fails? | Who loses what, and whether the investor is made whole | Register; this is the investor's kill criterion |
| What would later capital buy, and how much? | A use and an amount per later phase | Leave as "not yet scoped"; acceptable for v0 |

## Section 9: Assumptions (`docs/canon/assumptions.md`)

Not a question set; the skill builds this from every "I don't know" above and from every
number the operator gave without a source. Each entry: claim, status
(`unconfirmed | confirmed | refuted`), evidence that would settle it, owner, and the canon
doc that leans on it. Ask the operator to read the register back before canon is
generated: "Kira, these are the things the plan is betting on without proof."

## Section 10: KPIs with source (`docs/canon/kpis.md`)

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| Which five numbers tell you the business is working? | Five named metrics, each with a target | Propose five from economics and market; mark them agent-proposed |
| Where does each number come from? | A source per metric: `agent-observed` (CRM count, books actual, a page is live) or `operator-reported` (a verbal yes, how a meeting went) | The skill assigns `operator-reported` by default; an agent never promises to observe what it cannot |
| How often is each one read? | A cadence matching the operating rhythm | Default to weekly |

## Section 11: Target dates, contingencies, kill criteria (`docs/phase-plan.md`)

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| When must Phase 0 be done, and why that date? | A date and the external reason (season, lease, investor deadline) | Default to 90 days from kickoff; record the default as the skill's |
| What is the critical path? What waits on someone outside the team? | Named external waits with expected durations | Register each as unconfirmed duration |
| Contingency: if the main plan stalls, what is plan B? | One alternative per major bet | Record "no contingency"; critic will REVISE the phase PRD for it |
| Kill criteria: what result, by when, means stop? | A measurable result and a date | Cannot finish the phase plan without it; ask the investor too |

## Section 12: Team roles (`docs/governance/raci.md`)

Discovery cannot finish without this.

| Ask | Strong answer contains | If "I don't know" |
|---|---|---|
| For each domain (lead gen, partner relationships, property/product ops, finance and books, websites/tech, legal, investor relations), who is Responsible, Accountable, Consulted, Informed? | A name in R and A for every domain | Operator is R and A by default; the default is recorded and flagged |
| Who holds each decision tier? | Operator, mentor, investor named per tier | Use the config roles; record that no override was given |
| Who is missing? Which role has no human? | A named gap | Record as a hiring or partnering assumption |

## Kind: what changes for a mission

The checklist is the same for `kind: mission` (brief section 4d); the words change in
sections 5, 8, and 10. Revenue per unit reads outcome volume and cost per outcome; section
8 is the impact thesis (`docs/canon/impact-thesis.md`): the theory of change, the outcome
and for whom, cost per outcome, who pays and why they keep paying, funding terms instead of
deal terms, sustainability instead of payback. The third person asked to confirm terms is
the funder. `references/kind-profiles.md` has the full mapping.

## Coaching track variant (standalone tracks; ledger-coach)

A standalone coaching track (brief section 4e) runs a short discovery, not this whole
checklist. The items that apply, in the mentee's terms, with the mentee answering by name:

| Checklist item | Applies | In a track it means |
|---|---|---|
| Section 1, venture in one sentence and the personal why | yes | the mentee's one-line "what I am working toward" and why it matters to them; feeds `growth-thesis.md` |
| Section 2, goals by horizon, financial AND anecdotal | yes, in full | `docs/tracks/<slug>/goals.md`; horizons may be renamed (pre-season / season / off-season) |
| Section 2, the real goal | yes | the one horizon the mentee would trade the others for |
| Section 5, budget, who funds it, operator rate | yes, reduced | gear, fees, the mentor's time if a rate is agreed; who pays; `unconfirmed` if unknown |
| Section 6, walk me through one cycle | yes | a week in the mentee's life for this goal: where the time comes from, what breaks first |
| Section 9, assumptions | yes | every "I think I can" without evidence is a register row |
| Section 10, KPIs with source | yes | who measures what: a stopwatch or a count is agent-observed when logged somewhere the agent reads; confidence and effort are mentee-reported |
| Section 11, target dates, contingencies, kill criteria | yes | a real date per goal; the plan if injury, a lost job, or a schedule collapse; the result that ends the track (may be "none", said out loud) |
| Section 12, roles | yes, reduced | mentee, mentor, observer (optional, no gate); no RACI domains |
| Sections 3, 4, 7 (market, offer, legal) | no | a person is not a market; skip unless the track's goal is itself a business, in which case it is a venture and the track attaches to it |
| Section 8 (investment thesis) | replaced | the growth thesis: where they are, where they are going, why this path |

An attached track skips the checklist entirely: its goals sit beside the venture's, its
thesis is the venture's, and its discovery is the ledger-coach short path (referenced venture
epics, watched decision categories, the folded check-in).

## Worked example: Harbor Lane (midterm rentals)

Operator Kira, mentor Avery driving the session, investor Sam.

- **Venture.** "Furnished 30-to-180-day rentals for families displaced by an insured loss,
  placed through the contractors and adjusters already handling their claim." Answered by
  Kira. Not: short-term vacation rentals, unfurnished leases.
- **Goals.** 90-day financial: one unit occupied at a direct-bill rate. 90-day anecdotal:
  "a restoration contractor texted us before the family asked." Answered by Kira.
- **Market.** ICP: a household of four with an open insurance claim and an ALE (additional
  living expense) allowance. Referrers: disaster-recovery contractors, adjusters, realtors.
  Competitor rates: **unconfirmed**, Kira did not know; Research epic 0.2.
- **Offer.** One furnished unit, monthly, direct-billed to the carrier where possible.
  Price: Kira gave $4,200/month with no basis; recorded as `unconfirmed`, evidence =
  three competitor quotes plus one adjuster conversation.
- **Economics.** Fixed costs listed (mortgage, utilities, furnishing amortization,
  insurance). Operator rate: Avery proposed $40/hour; answered by Avery (for Kira), Kira
  confirmed. Runway computed at 7 months on Phase 0 budget; inputs partly unconfirmed so
  runway is marked unconfirmed.
- **Legal.** Entity: none yet; Finance/Legal epic 0.1. Local rules: midterm-rental
  registration in the city **unconfirmed**; Research epic. Insurance: landlord policy
  needed, carrier unknown. Worker status: Kira is the sole operator, no contractors.
- **Investment thesis.** Proof point: one direct-bill placement sourced from a referral
  partner. Deal terms: Sam proposed a loan, rate and repayment trigger **pending Sam**;
  thesis stays `draft`.
- **Kill criteria.** Zero referral-sourced placements by day 120, or city registration
  refused. Answered by Kira, confirmed by Sam.
- **RACI.** Kira R/A on every domain except finance and books (Avery Consulted) and
  investor relations (Sam Consulted). Gap: websites/tech has no named Responsible;
  recorded as an assumption that Build epics run agent-drafts/operator-approves.

The register after this interview carried nine unconfirmed entries. That is a normal count
and a healthier outcome than nine invented numbers.
