# Ledger design brief (the source of truth for every skill, reference, and template)

Ledger = **Business Development Life Cycle**. The sibling of NDLC (the agentic *software*
development methodology, plugin `ndlc-v2`, repo `acevans82/ndlc-v2`). Same bones: canon
docs, phases, a PRD per phase, epic prompts, an adversarial critic loop with a hard cycle
cap, human acceptance, closeout with look-back/look-forward, replan with pushback. Different
machinery: a business is executed by people making calls, signing partners, and spending
money, not by a builder routine merging code. Where NDLC's state machine is GitHub PR
labels and its human inbox is Linear, Ledger's state and human surface are **Notion**.

Born 2026-08-22. First venture: "Harbor Lane", a midterm-rental business (insurance-displaced
families via disaster-recovery contractors, adjusters, realtors). Operator Kira, mentor Avery,
investor Sam.

## 1. The one-line relationship to NDLC

Ledger owns the *why and when*; NDLC owns the *how* for anything that is software. A Ledger
epic of type **Build** does not build - it hands a fully-scoped brief to NDLC (`start
discovery` or `run a solo` in that product's own repo) and accepts the merged result.
Ledger never duplicates NDLC's git/PR/test machinery. See `references/ndlc-integration.md`.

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
11. **Reconcile on claim** (owner ruling 2026-08-24). Notion is where operators execute
    between sessions, so every skill, on claiming a venture, FIRST reads the Notion
    deltas since the last session (task states, epic states, dates, operator notes),
    folds them into its picture, and flags anything that looks like a replan trigger (a
    gate metric moved, a time-box blown, an epic killed by hand) before doing its own
    work. Notion stays authoritative for state, the repo for content. No standing
    listener exists or is needed: sessions and routines are the only writers of record,
    and the watchdog covers the in-between.

## 3. People and roles (config)

`.ledger/config.md` in the venture repo names each person and role. Roles:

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
  gate (all three, per closeout). Missed readouts are flagged by ledger-reporting.
- **Roles & Decisions** (`docs/governance/raci.md`; the filename never changes): per
  domain (lead gen, partner relationships, property/product ops, finance & books,
  websites/tech, legal, investor relations, ...), in the shape `decision_model` in
  `.ledger/config.md` picks: a DIC table (Decide / Inform / Consult, the default, for the
  common case where the doer and the owner are the same person) or a full RACI (real
  teams only). Mapping and doctrine: `references/governance.md`, "The decision model".
  Epic owners come from here; discovery cannot finish without it.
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
   ledger-reporting shows "stage: X (earned at phase N closeout)" on every status line and
   groups the portfolio by stage.

Harbor Lane's expected mapping: discovery lands the venture at Hypothesis; Phase 0 (first
placement, repeated) earns Proof; Phase 1 earns Repeatable; Phase 2 earns Scalable; Phase 3
earns Investable. A venture may take two phases to earn one stage, or insert a hardening
phase that earns none; the mapping is a plan, the closeouts are the record.

## 4c. Linear: deliberately not used (owner ruling 2026-08-23)

Ledger has no Linear integration, not even an optional mirror. Considered and declined:
Notion already holds state, the roadmap views, and push notifications; a second store
would reintroduce the drift NDLC's doctor exists to police, and the operator should face
exactly one truth. The macro roadmap across ventures (and across NDLC products) is a
REPORTING job: ledger-reporting stitches Notion, the venture repos, and - read-only - any
NDLC Linear projects that Build epics spawned. Linear appears in Ledger only where software
exists, via NDLC, and Ledger never writes to it.

## 4d. Venture kind (owner ruling 2026-08-23)

Every venture has `kind: business | mission`. A kind is a vocabulary profile and nothing
else: the machinery in every other section of this brief is identical for both. `business`
(the default) sells something and keeps the margin. `mission` (a philanthropy, a
non-profit, a cause: openharbor.example, an IVF foundation) delivers an outcome and
must keep being funded to do it. Money stays first-class for a mission: budget, burn,
runway, and SUSTAINABILITY (does funding cover operations) are canon and the critic
attacks them. The full profiles, the token list skills substitute, and the mission
ladder's rungs are in `references/kind-profiles.md`.

What swaps, per role and per object:

| Slot | business | mission |
|---|---|---|
| Third role | Investor | Funder (a donor, a grant, a board, or the founder's own money) |
| What the third role gates | phases and capital | phases and funding |
| Thesis doc | investment thesis (`docs/canon/investment-thesis.md`) | impact thesis (`docs/canon/impact-thesis.md`): theory of change, the outcome and for whom, cost per outcome, who pays and why they keep paying, sustainability |
| Gate-metric vocabulary | revenue, volume, margin, payback | outcomes delivered, cost per outcome, funding coverage |
| Stage ladder top | Scalable -> Investable | Scalable -> Sustainable (optional sixth rung: Endowed) |
| Third readout | investor readout | funder readout |
| Critic money check | cost, burn, who pays, what if it fails; deal terms | the same four questions; "who pays" adds "and why they keep paying"; funding terms |
| Operator, mentor, tiers, graduation, critic checks 1-4 and 6-10, epic types, states | shared | shared |

`kind` lives in `.ledger/config.md` and Notion `Ventures.kind`. ledger-discovery asks it
first, before the route, and loads the profile; every other skill reads it and speaks the
profile's words. Changing a venture's kind later is an `escalate` decision with a reviewed
canon patch that adds the other thesis doc; the old one is kept and marked superseded.

## 4e. Coaching tracks (owner ruling 2026-08-23)

A **coaching track** is a first-class sibling of a venture, NOT a venture kind. It is a
mentor-to-mentee relationship with its own canon (goals by horizon, decision rights, an
operating rhythm, a decision log), its own epics, and its own graduation report, living in
the `Coaching Tracks` database (an attached track in the venture's workspace, a standalone
track in the mentee's personal workspace with the mentor as guest; section 6) and in a
`docs/tracks/<slug>/` folder. Skill: `ledger-coach`. Roles: mentee (the operator seat), mentor, optional observer.
Decision rights and graduation work exactly as for a venture and are the primary report
for every track.

Two modes:

| | Attached (`attached_to: <venture>`) | Standalone |
|---|---|---|
| Example | Kira coached on Harbor Lane | a son through a football season; Kira on life goals |
| What is canonical | the venture; the track is a lens | the track is the thing |
| Thesis | none of its own; points at the venture's | a short growth thesis (where they are, where they are going, why this path) |
| Goals | the mentee's, beside the venture's, never restating them | the mentee's goals by horizon, financial AND anecdotal |
| Epics | coaching epics REFERENCE venture epics (Notion `references_epic`); the venture epic is untouched | the mentee's own, through the normal typed-epic flow |
| Phases | mirror the venture's one-to-one | flexible (pre-season / season / off-season) |
| Stage ladder | the venture's; the track has none | none by default; optional, defined per track |
| Headline metric | the venture's decision-rights graduation at closeout | the track's own graduation report |
| Readout | folded into the venture's operator check-in (no duplicate meeting) | the check-in cadence, plus an optional observer readout |
| Third seat | the venture's investor or funder, unchanged | none, or an observer with no gate |
| Where it lives | `docs/tracks/<slug>/` inside the venture repo | `docs/tracks/<slug>/` inside the mentee's own coaching repo (`<mentee>-coaching`) |
| Closeout | run by the venture's ledger-closeout, which writes the graduation review to the track | run by ledger-coach per phase: CONTINUE / ADJUST / END THE TRACK |

The attachment contract: attaching an existing standalone track keeps its goals, decision
history, readouts, and graduation reports, and adds the venture lens (referenced epics,
the folded check-in, the pointer to the venture's thesis; the growth thesis is marked
superseded, not deleted). Detaching keeps history (referenced epics freeze with a text
note naming the venture epic) and restores a growth thesis. A track attaches to at most
one venture at a time; a venture may have many tracks; a person may be the mentee in
several tracks at once, and tracks never pollute each other or the venture. A coaching
epic never appears in the venture's epic list, burn, or gate metrics.

**Tracks are pairwise, and pairs compose** (owner ruling 2026-08-24). A track is one
mentor and one mentee; a person may be the mentee in one track and the mentor in
another, and chains emerge from the pairs with no hierarchy object anywhere. The worked
chain: Avery mentors Kira on Harbor Lane (attached) while Kira mentors Atlas in a
standalone track of her own; neither track knows about the other, each keeps its own
goals, decision log, and graduation report, and nothing rolls up. "The mentee now
mentors someone" is a legitimate top rung of a track's ladder, and the strongest
graduation evidence there is.

**And pairs are directional** (owner ruling 2026-08-24, second feedback sitting): a
track runs one way, so two people can hold two opposite-direction tracks simultaneously,
each with its own canon, rhythm, and graduation ladder, and roles in one track have zero
bearing on the other. Avery mentors Sam on Claude mastery in one track. Sam mentors Avery
on buying and selling cars in the other.

The critic spars a plan for a person the way it spars a plan for a business: a real date,
a contingency, who measures (a stopwatch time is agent-observed; "confidence" is reported).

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
    inventory.md          # what existed before Ledger, where it went
  tracks/                 # coaching tracks (section 4e); same shape in a standalone coaching repo
    <slug>/
      track-config.md, goals.md, decision-rights.md, operating-rhythm.md, decision-log.md
      growth-thesis.md    # standalone only; attached tracks point at ../../canon/<thesis doc>
      phase-plan.md, phase-N/..., readouts/, graduation/
```

A mission-kind venture (section 4d) writes `docs/canon/impact-thesis.md` in place of
`investment-thesis.md`.

Critic passes append to the document they review (`## Critic Pass N` headings), exactly
as NDLC does in plan.md. The file is the cycle counter.

## 6. Notion (the state store and human surface)

**Houses, not rooms** (owner ruling 2026-08-23; the full doctrine is
`references/information-architecture.md`). A shared venture (two or more humans) lives in
its OWN Notion workspace, owned by the backstop, everyone else a member; the boundary is
always a whole workspace, never a section inside one. A solo venture lives as a page tree in the owner's personal
workspace, isolated by the one-link rule (Avery's Recall system stays unpolluted; the only
inbound link is one from Recall's Ventures database to the venture's Ledger page). Nothing
about a venture is ever stored in anyone's personal workspace, and nothing personal is
ever visible in a venture workspace.

Two Notion modes, recorded as `notion_mode` in `.ledger/config.md`:

- **bridge** (default for shared ventures): sessions reach the venture workspace through
  the repo bridge, an `.mcp.json` in the venture repo declaring Notion's official MCP
  server keyed by an internal integration token in each person's local environment
  (template: `templates/repo/mcp.json.md`). Each person's official Notion connector stays
  pointed at their personal workspace, permanently.
- **connector** (solo ventures): sessions use the official Notion connector against the
  personal workspace.

Bridge mode has a second layout, the **owner-hosted bridge** (`workspace_owner:
operator` in config): when the operator also OWNS the business (a mentored
solopreneur), the venture lives as a Ledger page tree in that operator-owner's personal
workspace, every other human a page-level guest on the Ledger page, the integration
minted in the owner's workspace and shared only that page. Same repo-bridge plumbing;
the tradeoff (the backstop does not own the Notion state; git carries content
continuity) and the full doctrine are in `references/information-architecture.md`,
"The owner-hosted bridge". Houses-not-rooms stays the default for backstop-owned
ventures.

The hosted bridge, for claude.ai chat and Cowork, comes later: a small MCP server on the
owner's Vercel with one token per venture workspace and per-person auth, built and
hardened as its own NDLC project (`notion-bridge`) before Ledger leverages it (decided
2026-08-23). Until then, shared ventures are Claude Code only.

**Plumbing first** (owner ruling 2026-08-23): the workspace and everyone's access are
created and verified BEFORE any venture content is built; the 15-minute test is in
`references/information-architecture.md`.

Databases, all per-venture-tagged: Ventures, Phases, Epics, Tasks, Decisions, Assumptions,
Metrics, Readouts, Partners/People, Intake. Schema in `references/notion-schema.md`.
Notion holds STATE and human-readable mirrors; the venture repo holds the authoritative
markdown CONTENT (this is Linear's role in NDLC, widened to also be the reading surface).
Skills write Notion through the mode's path; a venture with no Notion reachable degrades
to repo-only with a loud warning.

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

## 8. The critic (ledger-critic) and the Board

Runs in-session by default ("spar the Phase 0 PRD") and optionally as a scheduled cloud
routine. Reviews canon, the investment thesis, each phase PRD, each epic plan. Ruleset in
`references/critic-ruleset.md`; verdicts APPROVED / REVISE / ESCALATE (spoken: the Board
approved it, sent it back, escalated); cycle cap from config; passes appended to the
reviewed file; verdicts written for a learner. On top of the ruleset it convenes the
Board per document kind: six named members in fixed seats (defaults June (Customer),
Marcus (Competitor), Priya (Regulator), Marge (CFO), Sterling (Skeptical Investor), Dee
(Operator's Advocate); names in config's `board:` section, knob `critic_panel`, roster
and subsets in `references/critic-ruleset.md`, "The Board"). Findings are voiced as the
member, written name plus seat on every mention and signed with the name; the checks
stay the spine, the verdict stays single.

The flow around a plan: the CONSULTATION first (the convened members question the humans
before anything is drafted, unbounded and non-binding, each closing with a 2-to-4-item
WATCHLIST) -> the watchlist rides in the draft's header, every item addressed or flagged
-> the BOARD REVIEW passes (pass 1 starts from the watchlist; every later pass opens
with the prior-findings disposition ledger: resolved / partial / unaddressed /
overruled-standing, each member dispositioning its own findings in voice) -> one
verdict per pass. An overruled finding (human decision, mentor or investor tier, logged)
always carries a revisit trigger and returns once at the closeout's overrule docket:
re-affirmed with a new trigger, or conceded and reopened into the next phase's planning.
Consult mode (@<name>) is available any time and binds nothing.

Checks, in order: canon change proposed? unconfirmed assumption the plan leans on?
untracked pending action? every PRD criterion addressed? money (cost, burn, who pays,
what if it fails)? time (date, critical path, external waits, time-box)? owner and
decision tier named? measurability (every criterion AUTOMATED or REPORTED, no agent
pretending to measure)? kill criteria and contingency? what the operator learns?
Fake-precision and one-anecdote-as-proof are named smells.

## 9. Skills (v0.1)

| Skill | Role |
|---|---|
| ledger-setup | Walk the human through the venture workspace and integration (shared ventures), write the repo bridge (`.mcp.json`), create the Ledger page + databases, scaffold the venture repo (`docs/`, `.ledger/config.md`, CLAUDE block), register the venture, wire connectors |
| ledger-intake | Comb pre-existing folders/docs/spreadsheets: inventory -> classify -> keep/merge/archive -> land in repo + Notion, and pre-answer the interview |
| ledger-discovery | Once per venture: route (Fresh Idea / Existing Business / Takeover / Turnaround), Stage 0 thesis sniff test, Stage 1 deep interview (the checklist), Stage 2 canon + governance docs, critic spar on canon, Stage 3 phase plan + Phase 0 PRD + epic prompts (critic spar), Notion sync, kickoff |
| ledger-scoping | Once per phase N>0, and mid-phase gaps: PRD, typed epics with owners/dates, critic spar, Notion sync, NDLC handoff for Build epics |
| ledger-critic | The adversarial review, any document, any time |
| ledger-acceptance | Per-epic-type acceptance; scored vs reported; approver per tier; live small fixes to documents; "accept" closes the epic |
| ledger-readout | Drafts each Operating Rhythm readout from Notion + CRM + books; operator annotates; logs it; flags misses |
| ledger-closeout | Phase gate: gate metrics vs targets, investor brief, canon patches, decision-rights graduation, look-back/look-forward |
| ledger-reporting | Status, blocked, waiting-external, burn vs budget, missed readouts, portfolio across ventures; read-only |
| ledger-replan | Roadmap surgery with hard pushback, renumber-and-reconcile, Notion sync |
| ledger-solo | One epic outside a phase (a one-off deal, a quick setup task) through the same critic + acceptance gates |
| ledger-doctor | Preflight: config, the Notion path per mode (bridge or connector), workspace/databases, optional connectors (Pipedrive/QuickBooks/Calendar/Drive), repo scaffold |
| ledger-coach | Coaching tracks (section 4e): discovery, epics through the normal flow, readouts, the graduation report, closeout per phase, attach/detach |
| ledger-inbox | Gate tasks (0.12.0): what is waiting on a person, answering approvals, votes, rulings, and confirmations from their own machine, snooze, reassign, who is blocking whom; the create-gate helper every other skill calls when the person who must act is not in the session |

## 10. Trigger vocabulary

"start the ledger", "new venture", "begin business discovery", "run intake", "spar the PRD",
"critique the thesis", "plan phase N", "accept epic N.M", "draft the investor readout",
"close out phase N", "venture status", "replan", "run a solo", "coach <name> on <venture>",
"coach <name>", "attach this track to <venture>", "graduation report".

## 11. Versioning

Same rule as NDLC: every change bumps `.claude-plugin/plugin.json` and lands a CHANGELOG
entry with the decision behind it. v0.1.0 is the scaffold.
