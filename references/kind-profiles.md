# Kind profiles: business and mission (brief section 4d)

Every venture has a `kind`. A kind is a vocabulary profile, nothing more: the machinery
(discovery, canon, the critic, typed epics, acceptance, readouts, closeout, the stage
ladder, decision rights, money as first-class) is identical for both. Skills read
`kind:` from `.ledger/config.md` (mirrored to Notion `Ventures.kind`), load the matching
profile below, and use its words everywhere a human reads. Owner ruling 2026-08-23: a
philanthropy is not a different process; it is the same process with a funder in the
investor seat and outcomes where revenue sits.

Default is `business`. ledger-discovery asks for the kind before the route; nothing else
in Ledger asks again.

## The two profiles side by side

| Slot | business (default) | mission |
|---|---|---|
| What it is | A venture that sells something and keeps the margin | A philanthropy, non-profit, or cause: a venture that delivers an outcome and must keep being funded to do it |
| Third role label | Investor | Funder (a donor, a grant, a board, or the founder's own money) |
| Third role owns | phase gates, capital commitments, the investor readout | phase gates, funding commitments, the funder readout |
| Thesis document | `docs/canon/investment-thesis.md` (template `templates/canon/investment-thesis.md`) | `docs/canon/impact-thesis.md` (template `templates/canon/impact-thesis.md`) |
| Thesis content | proof point, repeatability claim, unit economics, payback per phase, deal terms, if Phase 0 fails, what later capital buys | theory of change, the outcome and for whom, cost per outcome, who pays and why they keep paying, sustainability per phase, if Phase 0 fails, what later funding buys |
| Gate-metric vocabulary | revenue, volume (units, placements, customers), margin, payback | outcomes delivered, cost per outcome, funding coverage (funding secured / cost of operations) |
| Money words | budget, burn, runway, payback, deal terms | budget, burn, runway, sustainability (does funding cover ops), funding terms |
| Stage ladder | hobby -> Hypothesis -> Proof -> Repeatable -> Scalable -> Investable | hobby -> Hypothesis -> Proof -> Repeatable -> Scalable -> Sustainable (optional sixth rung: Endowed) |
| Top rung means | a returns model an outsider would fund; deal terms and governance exist | recurring funding covers operations at the delivered volume with runway held; funding terms and governance exist |
| Optional rung above | none | Endowed: a capital base or multi-year commitment covers operations without annual asks |
| Readout labels | operator check-in, pipeline readout, investor readout, phase gate | operator check-in, pipeline readout, funder readout, phase gate |
| Pipeline means | leads, partners, deals | beneficiaries reached, referral sources, funders in conversation |
| Critic Check 5 wording | cost, burn, who pays, what the money is lost on if it fails; deal terms | cost, burn, who pays and why they keep paying, what the money is lost on if it fails; funding terms |
| Epic type examples | Outreach = partners and sales; Finance/Legal = investor agreement, entity, P&L | Outreach = beneficiaries, referral sources, funders; Finance/Legal = grant agreement, entity (501c3 or equivalent), restricted-fund accounting |
| Notion `Ventures.kind` | business | mission |
| Plain-English entries to lead with | venture, investor, investment thesis, Investable | mission, funder, impact thesis, Sustainable |

Everything not in this table is shared: the four governance docs, the assumptions
register, the decision log, kill criteria, the three tiers, graduation, the critic's
other nine checks, `agents score, humans report`, the epic states, the phase states.

## How a skill loads a profile

1. Read `kind:` from `.ledger/config.md`. Missing means `business` (and ledger-doctor reports
   the missing knob with its default; it never silently adds it).
2. Substitute the profile's words for the following tokens wherever a skill or template
   uses them: `{{third_role}}` (Investor | Funder), `{{thesis_doc}}`
   (investment-thesis.md | impact-thesis.md), `{{thesis_name}}` (investment thesis |
   impact thesis), `{{top_stage}}` (Investable | Sustainable), `{{third_readout}}`
   (investor readout | funder readout), `{{gate_vocab}}` (the gate-metric column).
3. Never change a file path that already exists in a venture. A business venture that
   later becomes a mission (or the reverse) changes `kind:` through a decision-log entry
   at `escalate` and a reviewed canon patch that adds the other thesis doc; the old one is
   kept and marked superseded. The stage name is re-labelled at the next closeout, not by
   hand.

## The mission profile in detail

### Who the funder is

The funder seat is whoever the venture answers to for money: a single donor, a grant
maker, a board that approves budgets, or the founder funding it personally. One person
may hold operator, mentor, and funder (a founder-funded foundation); every gate still
runs. `.ledger/config.md` People lines use the role word `funder`; skills accept `investor`
as an alias for the same seat so a config copied from a business venture still parses,
and they say the profile's word back to the human.

### The impact thesis

The document the funder reads before committing. Five claims, each attacked by the
critic:

1. **Theory of change.** If we do X for Y, Z happens, because of this mechanism.
2. **The outcome and for whom.** One observable outcome, one named population, a count.
3. **Cost per outcome.** Fully loaded (cash plus operator hours x rate), with the arithmetic.
4. **Who pays and why they keep paying.** The funding source per phase and the reason it
   recurs (a grant cycle, a donor base with a retention rate, a board commitment, earned
   revenue that offsets cost). "We will fundraise" is the mission version of "we will
   figure out money later" and the critic names it.
5. **Sustainability.** Funding coverage = funding secured for the period / cost of
   operations for the period. Below 1.0 is burn; runway is months of coverage.

### Gate metrics

A mission phase advances on the same three families every time, in the profile's words:

| Family | business word | mission word | Typical source |
|---|---|---|---|
| Volume | units, placements, customers | outcomes delivered (count, for whom) | agent-observed from a case system or CRM; operator-reported otherwise |
| Unit economics | margin per unit, payback | cost per outcome | computed from QuickBooks actuals plus hours x rate |
| Capital | revenue, deal terms, runway | funding coverage, runway | QuickBooks or the funder's written commitment |

Outcome counts are the mission's revenue line for every health color and every readout.
An outcome the agent cannot observe (a person got housed, a patient finished a cycle) is
operator-reported, with the same rule as everywhere else: the agent never fills it.

### The ladder top: Sustainable, then optionally Endowed

| Stage | What must be true | Typical gate metrics | Who confirms |
|---|---|---|---|
| Sustainable | Recurring funding covers operations at the delivered outcome volume, with runway held across at least one funding cycle; funding terms and governance exist | funding coverage >= 1.0 for two consecutive periods; cost per outcome at or under target; a written recurring commitment | funder tier (explicit button) |
| Endowed (optional) | A capital base or multi-year commitment covers operations without an annual ask | endowment or pledged years x annual cost >= the stated horizon | funder tier (explicit button) |

A venture that never needs Endowed declares its ladder ends at Sustainable in the phase
plan's stage ladder block; the rung is opt-in per venture, never assumed.

### Readouts

The readout table keeps its four rows; the third is the **funder readout** (operator ->
funder with mentor present, monthly plus every phase gate). Its one page, in order: burn
vs budget and funding coverage; outcomes delivered vs gate targets with cost per outcome;
decisions needing the funder; asks. `templates/canon/readout-investor.md` is reused with
the profile's labels; no separate template.

### The critic

Check 5 (money) asks the same four questions. In the mission profile, (c) "who pays"
becomes "who pays, and why do they keep paying"; deal terms become funding terms
(restricted or unrestricted, period, reporting the funder requires, what happens to the
money if Phase 0 fails). Check 9 (kill criteria and the stage) reads the mission ladder:
a phase claiming Sustainable with no funding-coverage metric is a "stage without a gate".
Named smells gain one: "we will fundraise" (no named funder, no reason it recurs).

### Examples

- openharbor.example: outcome = a recovery resource translated and in the hands of a
  named population; funder = grants plus the founder; Sustainable = grant cycles cover
  translation and hosting.
- An IVF foundation: outcome = a funded treatment cycle for a qualifying family; cost per
  outcome = the cycle cost plus administration; funder = a donor base; Sustainable = donor
  retention covers the yearly cycle count.

## The business profile in detail

Everything in the design brief sections 3, 4, 4b, 7, and 8 is written in the business
profile already. Nothing to add here; this file exists so the mission profile has a peer
and so a skill loads one table, not two documents.
