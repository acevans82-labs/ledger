# BDLC design brief (the source of truth for every skill, reference, and template)

BDLC = **Business Development Life Cycle**. The sibling of NDLC (the agentic *software*
development methodology, plugin `ndlc-v2`, repo `acevans82/ndlc-v2`). Same bones: canon
docs, phases, a PRD per phase, epic prompts, an adversarial critic loop with a hard cycle
cap, human acceptance, closeout with look-back/look-forward, replan with pushback. Different
machinery: a business is executed by people making calls, signing partners, and spending
money, not by a builder routine merging code. Where NDLC's state machine is GitHub PR
labels and its human inbox is Linear, BDLC's state and human surface are **Notion**.

Born 2026-08-22. First venture: "Harbor Lane", a midterm-rental business (insurance-displaced
families via disaster-recovery contractors, adjusters, realtors). Operator Kira, mentor Avery,
investor Sam.

## 1. The one-line relationship to NDLC

BDLC owns the *why and when*; NDLC owns the *how* for anything that is software. A BDLC
epic of type **Build** does not build - it hands a fully-scoped brief to NDLC (`start
discovery` or `run a solo` in that product's own repo) and accepts the merged result.
BDLC never duplicates NDLC's git/PR/test machinery. See `references/ndlc-integration.md`.

## 2. Principles (carry NDLC's, add the business ones)

1. **The human never leaves Claude Code.** Every human gesture is a word or a button.
   Notion is written by the session and read by humans; nobody hand-edits state.
2. **Adversarial review on everything that matters.** Canon, the investment thesis, every
   phase PRD, every epic plan gets a critic pass before it is "real." Cycle cap 6
   (configurable), then escalate to a human. This is the load-bearing gate.
3. **Agents score, humans report.** An agent may compute anything it can observe
   (CRM counts, QuickBooks actuals, a doc exists, a site is live). It NEVER fills an
   outcome it cannot observe (a contractor's verbal yes, how a showing went). Every
   metric carries a `source`: `agent-observed` or `operator-reported`.
4. **Done is not worked.** Epics close on acceptance; PHASES advance on *gate metrics*
   (funded stage gates), decided by the people who hold that decision tier.
5. **Three humans, three gates.** Operator accepts epics. Mentor reviews critic verdicts,
   look-backs, and with-review decisions. Investor gates phases and capital.
6. **Money is first-class.** Budget, burn (operator hours x rate), runway, and the
   investor's deal terms are canon, tracked per phase, attacked by the critic.
7. **Teaching is structural.** Every epic prompt carries "what the operator learns here";
   critic verdicts are written to be read by a learner; decision rights graduate over time
   and the graduation is tracked.
8. **Time is real.** Target dates, critical path, external waits. Epics run in parallel
   with different owners; `waiting-external` is a state, and every epic has a time-box
   and a "done enough" rule.
9. **Cite and define** (`references/cite-and-define.md`): no bare IDs, criterion numbers,
   or rule names in human-facing turns.
10. **Plain English.** The operator may be a non-engineer and new to business. Every
    skill answers "what does this word mean" from `references/plain-english.md`.

## 3. People and roles (config)

`.bdlc/config.md` in the venture repo names each person and role. Roles:

| Role | Who (Harbor Lane) | Owns |
|---|---|---|
| Operator | Kira | day-to-day execution, epic acceptance, readouts |
| Mentor | Avery | coaching, critic-verdict review, with-review approvals, look-backs |
| Investor | Sam | phase gates, capital commitments, the investor readout |

A person can hold two roles (a solo founder is operator+mentor+investor; the skills still
run all three gates, they just land on the same person). "Driver ≠ operator": during
discovery the mentor may drive the session while the operator answers - the skill addresses
questions to the operator by name and records who answered.

## 4. Governance canon (the four docs NDLC does not have)

Produced by discovery, patched at closeout, attacked by the critic:

- **Decision Rights** (`docs/governance/decision-rights.md`): three tiers -
  `decide-and-inform` (operator alone), `decide-with-review` (operator proposes, mentor
  approves before live), `escalate` (mentor + investor). Spend thresholds and categories
  per tier. Every epic and every decision-log entry carries a tier. Closeout asks what
  graduated from with-review to decide-and-inform: the mentorship progress bar.
- **Operating Rhythm** (`docs/governance/operating-rhythm.md`): the readout table -
  readout, audience, cadence, purpose, format. Defaults: operator check-in (operator ->
  mentor, weekly), pipeline readout (operator -> mentor, weekly, agent-drafted), investor
  readout (operator -> investor with mentor present, monthly + every phase gate), phase
  gate (all three, per closeout). Missed readouts are flagged by bdlc-reporting.
- **Roles & Responsibilities** (`docs/governance/raci.md`): RACI per domain (lead gen,
  partner relationships, property/product ops, finance & books, websites/tech, legal,
  investor relations, ...). Epic owners come from here; discovery cannot finish without it.
- **Investment Thesis** (`docs/canon/investment-thesis.md`): the proof point, the
  repeatability claim, unit economics, payback per phase, the investor's deal terms
  (loan vs equity, rate, repayment trigger, what happens if Phase 0 fails), what later
  capital would buy.

Plus two registers the critic needs as targets:
- **Assumptions Register** (`docs/canon/assumptions.md`): every claim the plan depends
  on, with status `unconfirmed | confirmed | refuted` and evidence. Mirrored to Notion.
- **Decision Log** (`docs/governance/decision-log.md`): what, why, tier, who decided,
  date. The operator learns from reading it.

And **Kill Criteria** live in the phase plan: the result that makes you stop, and by when.

## 4b. Maturity stages (owner ruling 2026-08-23)

Every venture carries a named **maturity stage**: a fixed release-gate vocabulary, the way
software says alpha / beta / GA, decoupled from phase numbers. Phases stay flexible per
venture (a Turnaround's Phase 0 and a Fresh Idea's Phase 0 are different work); the stage
names are the same for every venture, so "Harbor Lane is at Proof" means one thing to the
operator, the mentor, the investor, and the portfolio view.

The ladder, in order:

| Stage | What must be true |
|---|---|
| hobby | Pre-Hypothesis. Something is happening, but no thesis and no proof point. The thing you graduate from. |
| Hypothesis | A thesis and one proof point exist. Nothing has been repeated yet. |
| Proof | The core transaction has been repeated by the operator through the intended channel (not luck, not a one-off). The count and the channel are the gate metrics. |
| Repeatable | A written playbook that someone other than the founder runs; unit economics positive on a per-transaction basis. |
| Scalable | Growth is constrained by capital, not process; the playbook holds under volume. |
| Investable | A returns model and numbers an outsider would fund; deal terms and governance exist. |

The rules:

1. **Only a phase closeout moves the stage**, and only on the phase's gate metrics. Epics
   accepted, documents written, and effort spent never promote a stage. The gate holders
   (mentor + investor, tier escalate) record the stage decision with the gate vote.
2. **Every phase declares `earns_stage`** in the phase plan and the PRD: the stage the phase
   promotes to when its gate passes, or `none` for a hardening phase that leaves the stage
   unchanged. The critic checks that the earned stage's "what must be true" is actually
   covered by the phase's gate metrics (a phase cannot claim Proof with no repetition count
   and no channel metric).
3. **A stage can be demoted** at closeout when a kill criterion fires or a refuted assumption
   invalidates the earlier gate (the "repeat" turned out to be two referrals from one
   friend). Demotion is recorded like promotion: decision log, tier escalate, with the
   evidence.
4. **The investor tier confirms Scalable and Investable.** Proof and Repeatable are confirmed
   by the gate holders as a normal phase gate; the two capital stages need the investor's
   explicit button.
5. Stage lives in Notion `Ventures.stage` and in the repo phase plan's stage ladder block;
   bdlc-reporting shows "stage: X (earned at phase N closeout)" on every status line and
   groups the portfolio by stage.

Harbor Lane's expected mapping: discovery lands the venture at Hypothesis; Phase 0 (first
placement, repeated) earns Proof; Phase 1 earns Repeatable; Phase 2 earns Scalable; Phase 3
earns Investable. A venture may take two phases to earn one stage, or insert a hardening
phase that earns none; the mapping is a plan, the closeouts are the record.

## 4c. Linear: deliberately not used (owner ruling 2026-08-23)

BDLC has no Linear integration, not even an optional mirror. Considered and declined:
Notion already holds state, the roadmap views, and push notifications; a second store
would reintroduce the drift NDLC's doctor exists to police, and the operator should face
exactly one truth. The macro roadmap across ventures (and across NDLC products) is a
REPORTING job: bdlc-reporting stitches Notion, the venture repos, and - read-only - any
NDLC Linear projects that Build epics spawned. Linear appears in BDLC only where software
exists, via NDLC, and BDLC never writes to it.

## 5. Canon set (venture repo `docs/`)

```
docs/
  canon/
    venture.md            # vision, the personal why, what this is and is not
    goals.md              # by horizon: 30/90 days, 1 yr, 3-5 yrs; financial AND anecdotal
    market.md             # ICP, referral ecosystem, competition, positioning
    offer.md              # the product/service, pricing, terms
    economics.md          # unit economics, budget, burn, runway
    operations.md         # how the thing actually runs day to day
    legal-regulatory.md   # entity, contracts, licenses, local rules, insurance, contractor status
    investment-thesis.md  # see section 4
    assumptions.md        # register
    kpis.md               # the metrics, each with source agent-observed|operator-reported
  governance/
    decision-rights.md, operating-rhythm.md, raci.md, decision-log.md
  discovery/
    venture-config.md     # route, who answered, intake summary
    interview-transcript.md
  phase-plan.md           # phases, gate metrics, kill criteria, target dates
  phase-N/
    prd-phase-N.md
    epic-M/
      epic-prompt.md
      plan.md             # the operator/agent plan, with ## Critic Pass N headings
      acceptance.md
      deviations.md
    closeout.md
  intake/
    inventory.md          # what existed before BDLC, where it went
```

Critic passes append to the document they review (`## Critic Pass N` headings), exactly
as NDLC does in plan.md. The file is the cycle counter.

## 6. Notion (the state store and human surface)

A dedicated **BDLC teamspace** (or top-level page), never inside the owner's other
databases (Avery's Recall system stays unpolluted; the only bridge is one link from
Recall's Ventures database to the venture's BDLC page). Databases, all per-venture-tagged
so one teamspace serves many ventures:

Ventures, Phases, Epics, Tasks, Decisions, Assumptions, Metrics, Readouts, Partners/People,
Intake. Schema in `references/notion-schema.md`. Notion holds STATE and human-readable
mirrors; the venture repo holds the authoritative markdown CONTENT (this is Linear's role
in NDLC, widened to also be the reading surface). Skills write Notion via the Notion MCP
connector; a venture with no Notion connected degrades to repo-only with a loud warning.

Epic states: `scoped -> planned -> in-review -> approved -> in-progress -> waiting-external
-> accepted | parked | killed`. Phase states: `scoped -> active -> gate-pending -> closed`.

## 7. Epic types (each with its own acceptance and critic lens)

| Type | Example | Plan is | Accepted by |
|---|---|---|---|
| Build | property websites, CRM<->Notion wiring | an NDLC brief | NDLC merged + operator walkthrough |
| Outreach | contractor partnerships, realtor program | list, script, cadence, targets | pipeline metrics (agent-observed) + operator report |
| Research | local regs, competitor rates, adjuster landscape | questions + sources | reviewed document (mentor) |
| Setup | Pipedrive, lease templates, direct-bill process | steps + checklist | walkthrough checklist |
| Content | listings, site copy, the partner event | artifact + a metric | artifact review + metric |
| Finance/Legal | investor agreement, entity, P&L | document + terms | mentor + investor sign-off |

Every epic has: type, owner (from RACI), decision tier, target date, time-box, done-enough
rule, gate contribution (which phase metric it moves), "what the operator learns here",
mode (`operator-does/agent-coaches` default for skills the operator must own;
`agent-drafts/operator-approves` for grunt work), and acceptance criteria each tagged
AUTOMATED (agent-observable) or REPORTED (operator reports, mentor reads).

## 8. The critic (bdlc-critic)

Runs in-session by default ("spar the Phase 0 PRD") and optionally as a scheduled cloud
routine. Reviews canon, the investment thesis, each phase PRD, each epic plan. Ruleset in
`references/critic-ruleset.md`; verdicts APPROVED / REVISE / ESCALATE; cycle cap from
config; passes appended to the reviewed file; verdicts written for a learner. Checks, in
order: canon change proposed? unconfirmed assumption the plan leans on? untracked pending
action? every PRD criterion addressed? money (cost, burn, who pays, what if it fails)?
time (date, critical path, external waits, time-box)? owner and decision tier named?
measurability (every criterion AUTOMATED or REPORTED, no agent pretending to measure)?
kill criteria and contingency? what the operator learns? Fake-precision and
one-anecdote-as-proof are named smells.

## 9. Skills (v0.1)

| Skill | Role |
|---|---|
| bdlc-setup | Create the Notion teamspace + databases, scaffold the venture repo (`docs/`, `.bdlc/config.md`, CLAUDE block), register the venture, wire connectors |
| bdlc-intake | Comb pre-existing folders/docs/spreadsheets: inventory -> classify -> keep/merge/archive -> land in repo + Notion, and pre-answer the interview |
| bdlc-discovery | Once per venture: route (Fresh Idea / Existing Business / Takeover / Turnaround), Stage 0 thesis sniff test, Stage 1 deep interview (the checklist), Stage 2 canon + governance docs, critic spar on canon, Stage 3 phase plan + Phase 0 PRD + epic prompts (critic spar), Notion sync, kickoff |
| bdlc-scoping | Once per phase N>0, and mid-phase gaps: PRD, typed epics with owners/dates, critic spar, Notion sync, NDLC handoff for Build epics |
| bdlc-critic | The adversarial review, any document, any time |
| bdlc-acceptance | Per-epic-type acceptance; scored vs reported; approver per tier; live small fixes to documents; "accept" closes the epic |
| bdlc-readout | Drafts each Operating Rhythm readout from Notion + CRM + books; operator annotates; logs it; flags misses |
| bdlc-closeout | Phase gate: gate metrics vs targets, investor brief, canon patches, decision-rights graduation, look-back/look-forward |
| bdlc-reporting | Status, blocked, waiting-external, burn vs budget, missed readouts, portfolio across ventures; read-only |
| bdlc-replan | Roadmap surgery with hard pushback, renumber-and-reconcile, Notion sync |
| bdlc-solo | One epic outside a phase (a one-off deal, a quick setup task) through the same critic + acceptance gates |
| bdlc-doctor | Preflight: config, Notion teamspace/databases, connectors (Notion, and optionally Pipedrive/QuickBooks/Calendar), repo scaffold |

## 10. Trigger vocabulary

"start bdlc", "new venture", "begin business discovery", "run intake", "spar the PRD",
"critique the thesis", "plan phase N", "accept epic N.M", "draft the investor readout",
"close out phase N", "venture status", "replan", "run a solo".

## 11. Versioning

Same rule as NDLC: every change bumps `.claude-plugin/plugin.json` and lands a CHANGELOG
entry with the decision behind it. v0.1.0 is the scaffold.
