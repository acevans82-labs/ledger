# Epic types: six kinds of business work, each with its own plan, critic lens, and acceptance

A Ledger epic is a bounded piece of business work with one owner, one target date, and an
acceptance gate. Unlike NDLC, the work is done by a person (or handed to NDLC), so the plan
describes what the person will do and how anyone will know it was done.

## Fields every epic carries

These live in `docs/phase-N/epic-M/epic-prompt.md` and mirror to the Notion Epics row. The
critic's owner-and-tier check and time check fail on any blank.

| Field | Meaning | Example (Harbor Lane) |
|---|---|---|
| `type` | One of the six below | Outreach |
| `owner` | The R for the epic's domain in `docs/governance/raci.md` | Kira |
| `tier` | Decision tier from `docs/governance/decision-rights.md` | decide-with-review |
| `target date` | The date the epic should be accepted | 2026-10-15 |
| `time-box` | The most calendar time it may consume before the done-enough rule fires | 3 weeks |
| `done-enough rule` | What counts as acceptable if the time-box expires short of the target | 5 of 10 contractors contacted, 1 verbal yes |
| `gate contribution` | The phase gate metric this epic moves, and by how much | Referral partners signed: +2 of 3 |
| `what the operator learns` | The skill the operator should own after this epic | Running a cold outreach cadence without a script in hand |
| `mode` | `operator-does/agent-coaches` (default for skills the operator must own) or `agent-drafts/operator-approves` (grunt work) | operator-does/agent-coaches |
| `domain` | RACI domain | Partner relationships |
| `acceptance criteria` | Each tagged AUTOMATED or REPORTED | see per-type examples |

## States

`scoped -> planned -> in-review -> approved -> in-progress -> waiting-external -> accepted | parked | killed`

- `scoped`: prompt exists, no plan.
- `planned`: plan.md written (by the operator with the agent coaching, or agent-drafted).
- `in-review`: the critic is on it; cycle count is the `## Critic Pass N` headings.
- `approved`: critic said APPROVED or a human cleared an escalation.
- `in-progress`: the owner is working it.
- `waiting-external`: the owner has done everything on their side and is waiting on a
  party outside the team (a carrier, a city office, a contractor's callback). Entering
  this state requires naming the party, the date asked, and the date to chase. The
  time-box keeps running; ledger-reporting lists every waiting-external epic with its age
  and chase date. An epic may enter and leave this state more than once.
- `accepted`: acceptance ran and the approver said "accept."
- `parked`: stopped on purpose with a reason; may resume.
- `killed`: stopped because its kill criterion or the phase's fired; never resumes under
  the same number.

## Time-box and done-enough doctrine

Business work does not finish on its own; a contractor who never calls back can stall an
epic forever. So every epic carries two clocks and a floor:

1. The **target date** is when the epic should be accepted.
2. The **time-box** is the most elapsed time the epic may take. It starts at
   `in-progress` and keeps running through `waiting-external`.
3. The **done-enough rule** is the minimum result that lets the epic be accepted when the
   time-box expires. It must be measurable with the same AUTOMATED/REPORTED tags as the
   full criteria.

When the time-box expires: ledger-reporting flags it; the owner runs acceptance against the
done-enough rule. If it passes, the epic is accepted with `deviations.md` recording the
shortfall and the gate contribution is recalculated. If it fails, the epic is parked or
killed by whoever holds its tier, with a Decision Log entry. A plan with no done-enough
rule fails the critic's time check; a done-enough rule equal to the full criteria is the
"fake floor" smell.

## The six types

### Build

Software. The epic does not build anything; it hands a brief to NDLC.

- **Plan looks like:** an NDLC brief (`start discovery` for a new product repo, `run a
  solo` for a change in an existing one): the user, the outcome, the constraints, the
  acceptance criteria NDLC's scoping will turn into its own PRD. The plan names the target
  repo and whether this is a discovery or a solo.
- **Websites and apps get a design lane first** (owner ruling 2026-08-24): the epic
  produces a BRD from `templates/canon/brd.md` (audience, brand voice, conversion goals,
  content inventory, the owned domain, budget, target date), critic-sparred as business
  questions (Board: the Customer, CFO, and Operator's Advocate seats); Claude Design then
  produces the design system as its own artifact; a human picks the direction (HUMAN
  REVIEW with its own acceptance line, "we picked direction B" - taste is never a critic
  verdict); and the NDLC brief carries BOTH the BRD and the chosen design system, which
  becomes canon in the product repo. Full flow: `references/ndlc-integration.md`, "The
  design flow: BRD, design system, then NDLC".
- **Critic looks for:** a brief NDLC could scope without asking the operator a question;
  no attempt to specify implementation; a stated metric the software moves; who pays for
  hosting and tools; what the operator learns (usually: how to write a brief and accept
  software without reading code).
- **Acceptance looks like:** NDLC reports the PR merged (agent-observed from GitHub), then
  the operator walks the live thing with ledger-acceptance and reports it does the job.
- **Example criteria:**
  - `AUTOMATED` The NDLC phase or solo PR for `harbor-lane-site` is merged to main.
  - `AUTOMATED` `https://harborlane.example` returns 200 and renders a listing page.
  - `REPORTED` Kira completed a test inquiry end to end and the lead appeared in the CRM
    with the right source.

### Outreach

Partnerships, referral programs, sales.

- **Plan looks like:** the list (who, how many, where the names came from), the script or
  talking points, the cadence (touch 1, touch 2, chase), the targets per stage, the CRM
  stages that will record it.
- **Critic looks for:** a list that exists (not "we will find 20 contractors"); targets with
  a conversion assumption the register tracks; a time-box that survives no one calling
  back; criteria that do not ask an agent to measure a verbal yes.
- **Acceptance looks like:** pipeline metrics from the CRM (agent-observed) plus the
  operator's report on the conversations that matter.
- **Example criteria:**
  - `AUTOMATED` 10 contractor records in Pipedrive with stage >= Contacted and a dated note.
  - `AUTOMATED` 3 records at stage Agreed.
  - `REPORTED` Kira names the two contractors most likely to refer first and why.
  - `REPORTED` Kira can run the call without the script open.

### Research

The field test, or a deliverable that needs human relationships: five contractor calls
with a script and a threshold, a listing posted at the proposed price, an adjuster asked
one question in person, a conversation with the city clerk that no web page replaces.

Desk research is not an epic. Looking up competitor rates, comparables, regulations,
demand signals, and cost benchmarks is ledger-validate's job, and it runs inside whichever
skill needs the answer (discovery, scoping, the critic's Check 2). An epic may be typed
Research only when ledger-validate returned UNTESTABLE-NEEDS-FIELD-TEST for the assumption
it targets; the designed test is the plan.

- **Plan looks like:** the assumption id and the validate report that sent it here, the
  field test as designed (the action, the script or the artifact, who does it, by when,
  what is counted, the pass and fail thresholds, what each outcome changes), the sources
  that are people or offices rather than pages, and the form of the output (a document in
  `docs/` plus the register entry moved).
- **Critic looks for:** every question tied to an assumption ID with a validate verdict of
  UNTESTABLE behind it (a Research epic for something a desk could answer is the
  "unresearched claim" smell wearing an epic's clothes); a pass/fail threshold that is a
  number; sources that are people, not pages; a time-box (research expands to fill any
  box); a stated use ("this sets the price" or "this is a kill-criteria input").
- **Acceptance looks like:** the mentor reviews the document and each targeted assumption
  has moved to confirmed or refuted with evidence.
- **Example criteria:**
  - `AUTOMATED` `docs/research/competitor-rates.md` exists and cites at least 3 sources.
  - `AUTOMATED` Assumptions A-004 and A-009 have status != unconfirmed.
  - `REPORTED` Avery read the document and agrees the pricing basis is defensible.

### Setup

Tools and processes: the CRM, lease templates, a direct-bill procedure.

- **Plan looks like:** numbered steps and a checklist, who administers the thing after,
  the cost and the tier that approves it, what data moves in.
- **Critic looks for:** recurring cost named and under the right tier; a walkthrough
  checklist the operator can run without the agent; an owner who is not "the agent."
- **Acceptance looks like:** the operator runs the walkthrough checklist live in
  ledger-acceptance; each item passes or is fixed on the spot.
- **Example criteria:**
  - `AUTOMATED` Pipedrive has the 5 pipeline stages named in the plan.
  - `AUTOMATED` QuickBooks has a customer record for each carrier in the partner list.
  - `REPORTED` Kira created a deal, moved it through every stage, and invoiced it from
    QuickBooks without help.

### Content

Listings, site copy, the partner event, a one-pager.

- **Plan looks like:** the artifact (what, where it lives, who approves it under
  with-review), the audience, and one metric the artifact is supposed to move.
- **Critic looks for:** the metric (content with no metric is the "artifact for its own
  sake" smell); the approval tier (public content defaults to with-review); a date the
  artifact must be live by to matter.
- **Acceptance looks like:** the artifact reviewed by the tier's approver plus the metric
  checked at the time-box.
- **Example criteria:**
  - `AUTOMATED` The listing page is live and linked from the homepage.
  - `AUTOMATED` 12 RSVPs recorded in the event form by 2026-10-01.
  - `REPORTED` Avery approved the copy; Kira reports which three lines she changed and why.

### Finance/Legal

The investor agreement, the entity, the P&L, insurance.

- **Plan looks like:** the document to produce, the terms it must carry (from
  `investment-thesis.md` or `legal-regulatory.md`), who drafts, who reviews (a
  professional, if one is needed, with cost), and the tier (almost always `escalate`).
- **Critic looks for:** every term from canon present; professional review named when the
  document is binding; cost and who pays; the fallback if a term is refused.
- **Acceptance looks like:** mentor and investor both sign off; the signed document is
  stored and linked from the Decisions row.
- **Example criteria:**
  - `AUTOMATED` `docs/legal/operating-agreement.pdf` exists and the Decision Log has an
    `escalate` entry referencing it with both names.
  - `AUTOMATED` QuickBooks shows the entity's bank account connected.
  - `REPORTED` Sam confirms the repayment trigger in the signed note matches the thesis.

## Per-type summary

| Type | Owner (default R) | Default tier | Default mode | Accepted by |
|---|---|---|---|---|
| Build | Agent via NDLC, operator A | with-review | agent-drafts/operator-approves | NDLC merge + operator walkthrough |
| Outreach | Operator | decide-and-inform (signed agreements with-review) | operator-does/agent-coaches | CRM metrics + operator report, mentor reads |
| Research | Operator | decide-and-inform | operator-does/agent-coaches | Mentor document review |
| Setup | Operator | by spend threshold | agent-drafts/operator-approves | Operator walkthrough checklist |
| Content | Operator | with-review | either | Tier approver + metric |
| Finance/Legal | Operator, mentor A | escalate | agent-drafts/operator-approves | Mentor + investor sign-off |

## Mode, in practice

`operator-does/agent-coaches`: the operator writes the plan and does the work; the agent
asks questions, offers structure, and never writes the script or makes the call. Used for
any skill the operator must own to run the business without the agent.

`agent-drafts/operator-approves`: the agent produces the artifact (a checklist, a CRM
config, a document skeleton, an NDLC brief) and the operator approves it. Used for work
whose value is the result, not the skill. The critic checks that a with-review or escalate
epic in this mode still names the human approver; the agent's draft is never the approval.
