# The Ledger

**One canonical plan, from a solo idea to a 100+ person organization.** Goals, bets,
money and people, kept live by the people who own them and by helpers that check on it.
The Ledger 2.0 is BDLC (the Business Development Life Cycle) renamed and grown: people
and seats, a goal tree with milestones and forecasts, scenarios, DCI (decider, consulted,
informed), helpers with a register and a log, private vaults, and a tether to the council.
A solo venture works exactly as before. It remains the agentic methodology for taking a business from
idea (or hobby) to a real, operating venture - planned, adversarially reviewed, executed by
people, scored by agents, and run entirely from Claude Code. The sibling of
[NDLC v2](https://github.com/acevans82/ndlc-v2), the software methodology: same bones,
different machinery.

**The operating principle (inherited):** the human never leaves Claude Code. Every gesture
is a word or a button. Notion holds the state and is what people read; the venture repo
holds the canon and the plans; agents write both. Nobody hand-edits a database.

**The five things Ledger adds that NDLC never needed:**

1. **Three humans, three gates.** An *operator* runs the business and accepts epics, a
   *mentor* reviews the critic's verdicts and approves with-review decisions, an
   *investor* gates phases and capital. One person can hold all three; the gates still run.
2. **Money and time are first-class.** Budget, burn, runway, the investor's deal terms,
   target dates, and the critical path are canon, and the critic attacks them.
3. **Agents score, humans report.** An agent computes what it can observe (CRM counts,
   books, a live site). It never fills in what it cannot (a handshake, how a call went).
4. **Done is not worked.** Epics close on acceptance; phases advance only on gate
   metrics, decided by the people who hold that tier.
5. **Agents challenge before humans decide.** When a plan leans on a claim nobody has
   proven, the plugin does not hand the mentor a homework list. `ledger-validate`
   researches comparables, competitors, pricing, regulations, demand signals, and cost
   benchmarks itself, with dated sources, and comes back with confirmed, narrowed to a
   range, or refuted. When a desk cannot answer (what a contractor will actually do),
   it designs the cheapest field test with a pass/fail threshold and hands that to the
   operator as the epic. Humans still decide; agents do the legwork.

And the one thing carried over as the heart of it: **the adversarial critic loop runs on
everything** - canon, the investment thesis, every phase PRD, every epic plan - with a
hard cycle cap and escalation to a human.

## How the loop works

1. **Intake** (optional, first): `run intake` combs the folders, spreadsheets, and docs
   that already exist, inventories them, lands the keepers in the venture repo and
   Notion, and pre-answers the interview so discovery never asks what you already wrote.
2. **Discovery** (once per venture): route detection (Fresh Idea / Existing Business /
   Takeover / Turnaround), a thesis sniff test, then the deep interview - goals by
   horizon (financial *and* anecdotal), market, offer, economics, operations,
   legal, roles, target dates, contingencies, kill criteria. Canon and the governance
   docs get generated (Investment Thesis, Decision Rights, Operating Rhythm, RACI,
   Assumptions Register, Decision Log), the critic spars them, then the phase plan,
   Phase 0 PRD, and typed epic prompts land - critic-sparred again - and the first epic
   kicks off with the operator told exactly what to do Monday morning.
3. **Execution** (people, with agents): each epic has a type (Build, Outreach, Research,
   Setup, Content, Finance/Legal), an owner, a decision tier, a target date, a time-box,
   a done-enough rule, and a *what the operator learns here*. Agents draft, research,
   prep lists and scripts, and score; the operator makes the calls. Build epics hand a
   brief to NDLC in the product's own repo and wait for "commit" there.
4. **Readouts** (on a cadence): `draft the investor readout` pulls the observed numbers,
   asks the operator for the reported ones, and produces the one-pager. Misses get
   flagged.
5. **Acceptance** (per epic): observed criteria scored with evidence, reported criteria
   asked one at a time with buttons, the named approver for the epic's tier says yes,
   `accept` closes it.
6. **Closeout** (per phase): gate metrics vs targets, kill-criteria check, investor brief,
   the three go/no-go buttons, canon patches, decision-rights graduation (what the
   operator now decides alone), look-back / look-forward into the next phase's scoping.

Every venture has a **kind**: `business` (the default: sells something, keeps the margin,
an investor in the third seat, an investment thesis) or `mission` (a philanthropy,
non-profit, or cause: delivers an outcome, a funder in the third seat, an impact thesis
with a theory of change, cost per outcome, and who pays and why they keep paying). A kind
swaps vocabulary only; the machinery is identical, and money stays first-class for a
mission (budget, burn, runway, sustainability). Profiles: `references/kind-profiles.md`.

Across all of it the venture carries a **maturity stage**: hobby, Hypothesis, Proof,
Repeatable, Scalable, then Investable (business) or Sustainable (mission; Endowed is an
optional rung above it). The words are fixed for every venture (like alpha /
beta / GA); the phases are not. Each phase declares the stage it earns (or none), only a
closeout promotes it, only on gate metrics, and a fired kill criterion or a refuted
assumption can demote it. The investor confirms Scalable and Investable. Status lines
and the portfolio view lead with it.

Beside the ventures sit **coaching tracks**: a mentor coaching one person, run with the
same machinery (goals by horizon, a decision-rights ladder, typed epics with the critic,
check-ins, closeout) and measured by the graduation report: what the mentee now decides
alone, since when, on what evidence. A track is not a venture kind. It either **attaches**
to a venture (Kira coached on Harbor Lane: the venture stays canonical, coaching epics
reference venture epics, the check-in folds into the operator check-in, the venture's
graduation review is the track's headline) or stands **alone** (a son through a football
season: the track is the thing, with its own goals, a short growth thesis, flexible
phases, and an optional observer). One person can be the mentee in several tracks; tracks
never pollute each other or a venture. Skill: `ledger-coach`.

Not everything built belongs here. **The belongs-in-the-Ledger gate**
(`references/belongs-in-the-ledger.md`) runs before discovery's Stage 0: software built for
yourself or a friendly, with no intent to make it a business or mission, is an NDLC
project and is politely declined ("this is an NDLC project, not a venture"). A venture
needs someone besides you depending on it AND your decision to invest in growing it;
then the intent (profit or outcome) picks the kind, and an existing proof point picks
the Existing Business route with the proof point riding along. An NDLC product graduates
into Ledger only when it shows a spark the owner decides to invest in.

```mermaid
stateDiagram-v2
    [*] --> scoped: scoping writes the epic prompt
    scoped --> planned: operator + agent write the plan
    planned --> in_review: "spar epic N.M"
    in_review --> approved: critic APPROVED
    in_review --> planned: critic REVISE (cap 6)
    in_review --> in_review: critic ESCALATE (Needs human, an escalation-door gate to the mentor)
    in_review --> planned: mentor resolves the escalation (ledger-inbox, from any machine)
    approved --> in_progress: kickoff
    in_progress --> waiting_external: a stranger has the ball (or NDLC has it)
    waiting_external --> in_progress
    in_progress --> accepted: "accept" (approver per tier)
    in_progress --> parked: replan
    in_progress --> killed: kill criteria / replan
    accepted --> [*]
```

## Who does what

| Moment | Who | You say |
|---|---|---|
| Wire the venture (once) | mentor or operator | "set up the ledger for Harbor Lane" |
| Comb the old folders | operator, mentor coaching | "run intake" |
| Discovery | operator answers, mentor may drive | "start business discovery" |
| Attack a document | anyone | "spar the Phase 0 PRD", "critique the thesis" |
| Scope a phase | operator + mentor | "plan phase 1" |
| Accept an epic | operator (+ approver per tier) | "accept epic 0.3" |
| Readout | operator | "draft the pipeline readout", "what readout is due" |
| Phase gate | all three | "close out phase 0" |
| Status | anyone | "venture status", "what's blocked", "burn" |
| Change the plan | mentor (investor for gate metrics) | "replan", "pull epic 0.4 forward" |
| Coach someone | mentor | "coach Kira on Harbor Lane", "coach Mason", "graduation report" |
| Answer what is owed to you | whoever owes it, on their own machine | "what's waiting on me", "approve epic 0.3", "cast my gate vote for phase 0" |

**Any number of people, each on their own machine (0.12.0).** Every approval, vote, ruling, or confirmation owed by someone not in the session is a Notion Tasks row of kind gate, owned by that person, pushed to their Notion mobile at once, listed as `waiting on you` at their next session, chased by the shared watchdog on an escalation ladder (Notion bumps, then a text, then back to the requester), and answered with a phrase from their own machine. Nobody texts anybody by hand. Doctrine: `references/alerts.md`.

**Driver ≠ operator.** The mentor can drive the session while the operator answers. The
skills address questions to the operator by name and record who actually answered, so
the canon reflects the operator's thinking.

## Skills

| Skill | Purpose |
|---|---|
| `ledger-setup` | Venture repo scaffold, `.ledger/config.md`, the venture's Notion workspace and bridge (shared ventures), the Ledger page and databases, registry |
| `ledger-doctor` | Preflight: config, Notion, connectors, stale state, origin sync (unpushed commits, behind, iCloud checkouts), plugin freshness with the changelog; auto-fixes plain state |
| `ledger-intake` | Inventory, classify, keep/merge/archive pre-existing content; pre-answer the interview |
| `ledger-discovery` | Route, sniff test, deep interview, canon + governance docs, critic spar, phase plan, Phase 0 PRD + epics, kickoff |
| `ledger-scoping` | Phase N PRD, typed epics with owners/dates/tiers, critic spar, Notion sync, NDLC handoff for Build epics, mid-phase gaps |
| `ledger-critic` | The adversarial review of any document: canon, thesis, PRD, epic plan; dispatches validate before escalating an assumption |
| `ledger-validate` | Researches a claim, an assumption, or a whole doc: comparables, competitors, pricing, regs, demand, benchmarks; verdicts with dated sources; designs the field test when a desk cannot answer |
| `ledger-acceptance` | Per-type acceptance; scored vs reported; approver per tier; "accept" |
| `ledger-readout` | Drafts every Operating Rhythm readout; flags misses |
| `ledger-closeout` | Phase gate, investor brief, canon patches, decision-rights graduation, look-back/forward |
| `ledger-reporting` | Read-only status, blocked, waiting-external, burn, readouts due, portfolio |
| `ledger-replan` | Roadmap surgery with hard pushback and renumber-and-reconcile |
| `ledger-solo` | One epic outside a phase through the same gates |
| `ledger-coach` | Coaching tracks, attached or standalone: short discovery, epics through the normal flow, check-ins, the graduation report, closeout per phase, attach/detach |
| `ledger-inbox` | Gate tasks: what is waiting on you, answering approvals, votes, rulings, and confirmations from your own machine; snooze, reassign, who is blocking whom |
| `ledger-helpers` | 2.0. The day-one helpers (My Ledger check, meeting intake, text digest, convene prep), turning them on per person, the register and the log |
| `ledger-convene` | 2.0. The first convene's DCI table, and the regular convene that revisits and relocks the plan |
| `ledger-scenarios` | 2.0. Base, up and down cases with triggers and responses; the critic attacks each |
| `ledger-vault` | 2.0. Private vaults beside a venture, and the promotion interview |
| `ledger-council` | 2.0. Convene the council on any node; findings return as evidence |
| `ledger-migrate` | 2.0. Move a 1.x venture onto the 2.0 layout, only when its operator asks |
| `bdlc-*` | Old names, kept as aliases for the 2.0 release only |

## Where things live

- **Venture repo** - `docs/canon/*`, `docs/governance/*`, `docs/phase-plan.md`,
  `docs/phase-N/...`, `.ledger/config.md`. Authoritative *content*. Critic passes append
  to the document they reviewed; the file is the cycle counter.
- **Notion, houses not rooms** - each person keeps one personal workspace (nobody else
  inside); each shared venture gets its OWN workspace, owned by the backstop, everyone
  else a member; a solo venture may live as a page tree in the owner's personal
  workspace. Inside the venture's workspace: a Ledger page holding Ventures, Phases, Epics,
  Tasks, Decisions, Assumptions, Metrics, Readouts, Partners/People, Intake, Coaching
  Tracks. Authoritative *state* and the human reading surface. Isolated from every other
  Notion system the owner runs; one link in, nothing out. Architecture:
  `references/information-architecture.md`. Schema: `references/notion-schema.md`.
- **Product repos** - wherever a Build epic's software lives, under NDLC.
  `references/ndlc-integration.md` is the contract.

## Getting started

1. Install this plugin (it lives in the same local marketplace as `ndlc-v2`).
2. In a new or existing venture repo: **"set up the ledger for <venture>."**
3. **"run intake"** if there is prior material, then **"start business discovery."**
4. Onboard each other person onto their own machine: **"onboard Kira's machine for Harbor Lane."** Setup runs once on the mentor's machine (the accounts are the mentor's); discovery and everything after run from the operator's keyboard. A fresh laptop has no plugin, so that phrase means nothing until the person has run the four-step bootstrap block: setup's final report prints it, and every venture repo's `README.md` carries it under "Working on this venture from a new machine" (`templates/repo/README-ledger-block.md`). The plugin repo is private, in the `acevans82-labs` organization; collaborators get read access and never edit it. The install path on every machine is unchanged.
5. Pull at session start, push after every commit. Every skill step that commits pushes to `origin/main` in the same step, and the doctor's check 15 fails a shared venture with unpushed commits. Doctrine: `references/sync-discipline.md`. Keep venture clones at `~/Ventures/<slug>`, never under `~/Documents` or `~/Desktop` on a Mac with iCloud Desktop and Documents sync.

## Requirements

- Claude Code with the Notion connector authorized (required - state lives there); a
  shared venture also needs the repo bridge: the venture workspace's integration token in
  each person's local env, named by the venture repo's `.mcp.json` (written by
  `ledger-setup` from `templates/repo/mcp.json.md`)
- Optional connectors that make agents able to *observe* more: Pipedrive (or your CRM),
  QuickBooks, Google Calendar, Google Drive
- `gh` CLI if any Build epic will hand off to NDLC, and the `ndlc-v2` plugin for those repos

## Reference docs

2.0 doctrine: `references/structure.md` (people, seats, goal tree, milestones, scenarios),
`references/dci.md`, `references/helpers.md` (register, log, confidence rule, forecast
ladder), `references/vaults.md`, `references/contracts.md` (state store, recorder, CRM),
`references/onboarding.md`, `references/council-tether.md`, `references/layout.md` (what
a 1.x venture keeps doing until it migrates). `scripts/ledger_check.py` runs the doctor's
file checks and the plugin's own release checks.


- `references/diagrams.md` - the whole methodology in fourteen Mermaid diagrams: venture lifecycle, discovery, one epic, the three gates, decision rights, the NDLC handoff, where things live, the readout rhythm, the critic, validation, the stage ladder with its two tops, coaching tracks, the houses, the belongs-in-the-Ledger gate
- `references/belongs-in-the-ledger.md` - the front-door decision tree: NDLC only, or a venture, and how a product graduates
- `references/kind-profiles.md` - business and mission: what swaps per role, the impact thesis, the mission ladder
- `references/design-brief.md` - the spec every skill is written against
- `references/ndlc-integration.md` - the Ledger/NDLC contract
- `references/business-plan-checklist.md` - everything the interview must pull out
- `references/governance.md` - decision rights, operating rhythm, RACI, registers, scored-vs-reported
- `references/epic-types.md` - the six types and their acceptance shapes
- `references/critic-ruleset.md` - the adversarial checks
- `references/information-architecture.md` - houses not rooms: accounts, workspaces, the bridge, the three hosting shapes, who sees what
- `references/alerts.md` - the escalation ladder for human gates: Notion bumps, the text rung, back to the requester, the heartbeat, and why there is no on-call switch
- `references/sync-discipline.md` - nothing is real until it is on origin: pull first, push after every commit, mirror Notion in the same step, the iCloud guard
- `references/notion-schema.md` - the databases
- `references/plain-english.md` - the operator's answer bank
- `references/cite-and-define.md` - no bare IDs, ever
- `templates/` - everything `ledger-setup` installs into a venture

## Versioning + changelog

Every change bumps the version in `.claude-plugin/plugin.json` and lands an entry in
`CHANGELOG.md` in the same edit - what shipped, and the decision behind it. The full
ritual, propagation model, and the one-session rule: `RELEASING.md`.
