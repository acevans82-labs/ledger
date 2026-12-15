# Governance: decision rights, operating rhythm, RACI, logs, and metric sources

The four governance docs NDLC does not have (decision rights, operating rhythm, RACI, the
investment thesis) plus the two registers the critic attacks. This reference defines the
formats; ledger-discovery writes the first versions, ledger-closeout patches them, ledger-critic
attacks them.

## Decision Rights (`docs/governance/decision-rights.md`)

### The three tiers

| Tier | Who | When it applies | What happens |
|---|---|---|---|
| `decide-and-inform` | Operator alone | Routine execution inside an approved epic | Operator acts, logs it in the Decision Log, mentor reads the log |
| `decide-with-review` | Operator proposes, mentor approves | Anything that changes how the business presents itself or commits money above the operator's threshold | Nothing goes live until the mentor says so; ledger-acceptance routes the approval. The mentor's yes is a gate task the mentor answers (ledger-inbox), in the session or from their own machine; never a message the operator relays (0.12.0) |
| `escalate` | Mentor and investor together | Capital, deal terms, phase gates, kill criteria, canon changes | Decision recorded with both names; investor readout references it |

The investor seat is the third seat, whatever the venture's kind (brief section 4d). For
`kind: mission` that seat is the **Funder** (a donor, a grant, a board, or the founder's own
money): same tier, same gates, same button at closeout; "deal terms" read "funding terms",
"capital" reads "funding". Skills say the profile's word; `references/kind-profiles.md`
holds the mapping.

### Spend thresholds (defaults, overridden in config)

| Tier | Single spend | Monthly recurring | Commitments |
|---|---|---|---|
| `decide-and-inform` | under $250 | under $100/month | no contract longer than 30 days |
| `decide-with-review` | $250 to $2,500 | $100 to $500/month | any contract up to 12 months |
| `escalate` | over $2,500 | over $500/month | any contract over 12 months, any equity, any debt |

Thresholds are amounts per decision, not per month; splitting a spend to stay under a
threshold is itself an `escalate` decision the critic will name.

### Categories (which tier a category lands in by default)

| Category | Default tier | Notes |
|---|---|---|
| Pricing changes | with-review | Graduates early for an operator who has run two pricing tests |
| New partner agreement (verbal) | decide-and-inform | The written contract is with-review |
| New partner agreement (signed) | with-review | Legal reads it first |
| Public content (site copy, listings, the event) | with-review | Graduates after the first phase |
| Tool purchases (CRM, books, domains) | decide-and-inform under threshold | |
| Hiring or contracting a person | escalate | Worker status is a legal question |
| Canon changes | escalate | Same as NDLC: canon is the expensive exit |
| Spending the phase budget past 80 percent | escalate | ledger-reporting flags it before it happens |

### Graduation at closeout

ledger-closeout asks one question per with-review category: "Did the operator make this call
correctly, unprompted, at least twice this phase?" A yes moves the category to
`decide-and-inform` with a dated entry in the Decision Log. This is the mentorship progress
bar; the count of graduated categories per phase appears in the investor readout.
Graduation can reverse: a with-review category that produced a refuted assumption or a
kill-criteria miss returns to with-review at the next closeout.

## The Board

The six named review personas the critic convenes (full doctrine:
`references/critic-ruleset.md`, "The Board"). Six seats in a fixed outside-in order,
each with a display name from the `board:` section of `.ledger/config.md` (shipped
defaults; renameable at setup with "name your board"): June (Customer), Marcus
(Competitor), Priya (Regulator), Marge (CFO), Sterling (Skeptical Investor), Dee
(Operator's Advocate). A member is always written name plus seat, on every mention
(owner ruling 2026-08-24, matching `references/cite-and-define.md`). The Board is
played by the agent; it advises and attacks, and the three humans remain the only
deciders.

Two sittings, one boundary:

- **The consultation** happens BEFORE a plan is drafted: the convened members question
  the humans colloquially, unbounded rounds, non-binding, and each closes with a
  watchlist of 2 to 4 concerns the draft must address or flag. Output:
  `docs/phase-N/consultation.md` plus the watchlist in the draft's header.
- **The board review** is the formal adversarial sitting on the finished draft: one
  critic pass, the ordered checks as the spine, one verdict ("the Board approved it /
  sent it back / escalated"). Pass 1 starts from the watchlist; every later pass opens
  with the prior-findings disposition ledger. Consult mode (@<name>, "talk to the CFO")
  is available any time and moves nothing; only a minuted board review moves state.

**Overrule sunsets.** A human (mentor or investor tier) may overrule a member's
standing finding; the overrule is a decision-log entry and ALWAYS carries a revisit
trigger (default the next phase closeout, or a date or metric condition). At
ledger-closeout's overrule docket, each arrived trigger brings the finding back once, in
the member's voice with new evidence; the human re-affirms with a new trigger or
concedes, and a concession reopens the finding into the next phase's planning. No
overrule is ever buried by silence.

## Maturity stages (brief section 4b)

A venture's maturity stage is a fixed vocabulary, the same for every venture, decoupled from
phase numbers. It is promoted (or demoted) only at a phase closeout, only on gate metrics,
by the tier named below. Stored in Notion `Ventures.stage`; each phase declares the stage
it earns (`earns_stage`, or `none` for a hardening phase) in the phase plan and PRD.

| Stage | What must be true | Typical gate metrics | Who confirms |
|---|---|---|---|
| hobby | Pre-Hypothesis: activity without a thesis or proof point | none; this is the starting state | nobody; discovery graduates out of it |
| Hypothesis | A thesis and one proof point exist; nothing repeated | proof point observed once (agent-observed where possible) | discovery's Stage 0 sniff test, mentor |
| Proof | The core transaction repeated by the operator through the intended channel | transaction count >= N; share sourced through the intended channel; no single source above X percent | gate holders (mentor + investor) at closeout |
| Repeatable | A written playbook someone other than the founder runs; per-transaction unit economics positive | playbook exists and was run by a named non-founder at least once; contribution margin per transaction > 0 from the books | gate holders at closeout |
| Scalable | Growth constrained by capital, not process; the playbook holds under volume | throughput at k times Proof volume with margin held; process bottleneck list empty or costed; capital ask named | investor tier (explicit button) |
| Investable | (business) A returns model and numbers an outsider would fund; deal terms and governance exist | returns model with measured inputs; deal terms signed or termsheet-ready; governance docs current | investor tier (explicit button) |
| Sustainable | (mission, in place of Investable) Recurring funding covers operations at the delivered outcome volume with runway held across a funding cycle; funding terms and governance exist | funding coverage >= 1.0 for two consecutive periods; cost per outcome at or under target; a written recurring commitment | funder tier (explicit button) |
| Endowed | (mission, optional sixth rung) A capital base or multi-year commitment covers operations without an annual ask | endowment or pledged years x annual cost >= the stated horizon | funder tier (explicit button) |

Rules the critic and ledger-closeout enforce:

- A phase whose `earns_stage` names a stage must have gate metrics that cover that stage's
  "what must be true" column. Otherwise the critic's Check 9 returns REVISE.
- Demotion: a fired kill criterion or a refuted assumption that invalidates the earlier gate
  moves the stage down one or more rungs at closeout, with a decision-log entry at
  `escalate` citing the evidence. Promotion and demotion are both recorded; a stage is
  never edited by hand in Notion.
- A phase may earn `none`: a hardening phase (books cleanup, a legal fix, a tooling pass)
  that leaves the stage where it was. This is normal, not a failure.
- The ladder top is the kind's: a business ends at Investable, a mission at Sustainable
  (Endowed opt-in, declared in the phase plan's stage ladder block). A phase that names the
  other kind's top rung is a critic REVISE.

## Coaching tracks (brief section 4e)

A coaching track has its own small governance set in `docs/tracks/<slug>/`: `goals.md`
(by horizon, financial and anecdotal), `decision-rights.md`, `operating-rhythm.md`,
`decision-log.md`, and for a standalone track `growth-thesis.md`. The formats are the
venture's, with the mentee in the operator seat and the mentor in the mentor seat.

- **Decision rights.** The same three tiers. An attached track's file points at the
  venture's decision-rights doc and lists only the categories the track watches; the
  venture's doc stays canonical and the track never edits it. A standalone track's file is
  its own: categories are the mentee's (a training plan, a schedule, spend from their own
  money, who to ask for help).
- **Graduation is the primary report.** The graduation review (above) runs for every
  track: at the venture's closeout for an attached track (ledger-closeout writes the report
  to the track), at the track's own phase closeout for a standalone one. The report: what
  the mentee now decides alone, since when (the dated entry), on what evidence (the
  with-review decisions approved without changes, cited by id). Regressions are recorded
  with the reason. A graduation in one track is never evidence in another.
- **Operating rhythm.** Attached: one row, "folded into the venture's operator check-in";
  no new meeting. Standalone: a check-in row (default weekly, mentee -> mentor) and an
  optional observer row (monthly; the observer holds no gate).
- **Decision log.** Append-only, the venture's format. Attach, detach, closeout buttons
  (CONTINUE / ADJUST / END THE TRACK), and every graduation are entries at
  `decide-with-review` with the mentor's name.
- **Metric sources.** A stopwatch time, a count, a document's existence, a decision-log
  entry: `agent-observed`. Confidence, effort, how it went, whether a decision came
  unprompted: `mentee-reported` or `mentor-reported`, the track's spelling of
  `operator-reported`. The same rule: the agent never fills a reported value.

## Operating Rhythm (`docs/governance/operating-rhythm.md`)

### Default readout table

| Readout | From | To | Cadence | Purpose | Format |
|---|---|---|---|---|---|
| Operator check-in | Operator | Mentor | Weekly | What was done, what is stuck, what the operator learned | 15 minutes live; agent drafts the agenda from Notion |
| Pipeline readout | Operator | Mentor | Weekly | Lead and partner pipeline vs targets | Agent-drafted from CRM; operator annotates the reported items |
| Investor readout | Operator, mentor present | Investor | Monthly, plus every phase gate | Burn vs budget, gate metrics vs targets, decisions made at escalate tier | Agent-drafted one page; operator presents |
| Phase gate | All three | All three | Per closeout | Advance, extend, or kill the phase | Closeout brief plus a decision |

### What each readout contains

- **Operator check-in:** epics touched this week with state; the Decision Log entries
  since last time; one thing learned; one ask of the mentor.
- **Pipeline readout:** per stage counts (agent-observed from the CRM), conversions vs the
  target in the phase PRD, the operator's read on the three most important conversations
  (operator-reported), the waiting-external list with ages.
- **Investor readout:** burn this month and to date vs budget; runway; each gate metric
  with its current value, target, and source; every escalate-tier decision since the last
  readout; assumptions that moved status; graduation count.
- **Phase gate:** the closeout brief, kill criteria checked line by line, the investor's
  decision recorded in the Decision Log at `escalate`.

### How misses are flagged

A readout is `missed` when its due date passes without a Readouts row in Notion marked
`delivered`. ledger-readout drafts each readout two days before due; ledger-reporting lists
every missed readout by name and days overdue on every status query, and the weekly
operator check-in agenda opens with the list. Two consecutive missed investor readouts
escalate to the mentor as a decision-log entry; the operator is told this rule exists.

## Roles and decisions (`docs/governance/raci.md`)

### The decision model: DIC by default, RACI for real teams

**2.0 layout: DCI replaces both shapes** (plan amendment 34). On a 2.0 venture the doc
holds the DCI table (`references/dci.md`): the three tiers become its default rows, and
more than one decider means all must agree. Spend thresholds and graduation below carry
over unchanged. Everything in this subsection still governs 1.x ventures until they run
ledger-migrate.

The roles doc has two shapes, chosen by `decision_model` in `.ledger/config.md` (owner
ruling 2026-08-24: a full RACI is overkill when the accountable person and the
responsible person are the same person, which is the common case). The filename stays
`raci.md` either way so nothing that cites it breaks; the doc is titled "Roles and
decisions (DIC or RACI)".

**`dic` (the default).** DIC = Decide / Inform / Consult. Per decision area, three
columns answer three questions: who **Decides**, who is **Consulted** before it goes
live, who is **Informed** after. The three decision tiers map onto DIC directly:

| Tier | In DIC terms |
|---|---|
| `decide-and-inform` | the operator Decides; the mentor is Informed (reads the decision log) |
| `decide-with-review` | the operator Decides; the mentor is Consulted before it goes live, with a veto |
| `escalate` | the mentor and the investor Decide together; the operator is Consulted and executes |

**`raci`.** The full Responsible / Accountable / Consulted / Informed table. Pick it
only when the doer and the owner are different people - a real team, where "who does it"
and "who answers for it" genuinely diverge. Switching a venture's model later is a
governance patch at `decide-with-review` with the doc regenerated in the new shape;
history stays in the revision log.

ledger-discovery and ledger-scoping generate and patch the doc in the configured shape.
Epic-owner derivation is shape-neutral: in DIC the epic's owner is the domain's Decides
name (and the acceptance approver is the tier's approver); in RACI the owner is the
domain's R and the approver its A, as below.

### Domains (raci mode; dic mode collapses R and A into Decides)

| Domain | R (does it) | A (answers for it) | C (asked first) | I (told after) |
|---|---|---|---|---|
| Lead generation | Operator | Operator | Mentor | Investor |
| Partner relationships | Operator | Operator | Mentor | Investor |
| Property / product ops | Operator | Operator | | Mentor |
| Finance and books | Operator | Mentor | Investor | |
| Websites / tech | Agent (NDLC) | Operator | Mentor | |
| Legal | Operator | Mentor | Investor | |
| Investor relations | Operator | Mentor | Investor | |

The table above is the Harbor Lane default; discovery fills it per venture and refuses to
finish until every domain has a named R and A. "Agent" may be R on a domain; an agent is
never A.

### How epic owners derive from it

Every epic names a domain in its prompt. The epic's owner is the domain's R; the epic's
acceptance approver is the domain's A (or the tier's approver if higher). A Research epic
in the legal domain is therefore owned by the operator and accepted by the mentor. When an
epic spans domains, the prompt names a primary domain and the critic checks that the
secondary domain's A is at least Consulted in the plan.

## Decision Log (`docs/governance/decision-log.md`)

Append-only. One entry per decision, newest at the bottom. The operator learns from reading
it; the critic reads it for untracked decisions.

```
### D-017 | 2026-09-03 | decide-with-review
What: Set the direct-bill monthly rate at $4,400, up from the $4,200 placeholder.
Why: Three competitor quotes averaged $4,650; two adjusters said $4,400 clears review
     without a call. Assumption A-004 moves to confirmed.
Who decided: Kira (proposed), Avery (approved)
Epic: 0.3 Pricing test
Reversible: yes, before the first lease is signed
```

Fields: id, date, tier, what, why, who decided (every name), epic or phase, reversible.
An entry at `escalate` with one name is a format error ledger-doctor reports.

## Assumptions Register (`docs/canon/assumptions.md`)

Mirrored to Notion's Assumptions database; the repo row is authoritative content.

```
| ID | Claim | Status | Evidence needed / found | Owner | Leaned on by | Updated |
|---|---|---|---|---|---|---|
| A-004 | Carriers accept $4,400/month direct-bill without review | confirmed | 2 adjuster conversations, D-017 | Kira | offer.md, economics.md, phase-0 PRD | 2026-09-03 |
| A-007 | City midterm-rental registration is granted within 30 days | unconfirmed | Registration filed; decision pending | Kira | phase-plan.md kill criteria | 2026-08-29 |
```

Status is one of `unconfirmed | confirmed | refuted`. A refuted assumption is never
deleted; the row stays with its evidence and every doc in "leaned on by" gets a canon patch
at the next closeout (or sooner via ledger-replan if a phase depends on it).

## "Agents score, humans report": the metric-source rule

Every metric in `docs/canon/kpis.md`, every acceptance criterion, and every Notion Metrics
row carries a `source`. There are exactly two values.

| Source | Meaning | Who fills it |
|---|---|---|
| `agent-observed` | The value can be computed from a system the agent can read | The agent, on every readout and acceptance |
| `operator-reported` | The value exists only in a human's head or a conversation | The operator, in a readout or acceptance; the mentor reads it |

### What an agent may observe

- CRM counts: deals per stage, contacts created this week, last activity date per partner
- Books actuals from QuickBooks: revenue, expenses, invoice status, burn from logged hours
- Calendar: a meeting was scheduled, a meeting occurred (not how it went)
- The repo and Notion: a document exists, a Decision Log entry was written, an epic's state
- The web: a site is live, a listing page renders, a form submits
- NDLC: a Build epic's PR merged and its acceptance passed

### What only the operator may report

- A contractor's verbal yes, or the tone of the no
- How a showing, a call, or the partner event went
- Whether the adjuster seemed likely to refer again
- Anything that happened in a room or on a phone with no system of record

The rule the critic enforces: an acceptance criterion that reads "partner agrees to refer"
tagged AUTOMATED is a format error, because no agent can observe agreement. Tag it REPORTED,
or restate it as something observable ("partner record in CRM has stage = Agreed and a
dated note," which is AUTOMATED but measures the record, not the agreement; the plan should
say which it means). An agent that fills a REPORTED value is a bug; ledger-acceptance refuses
to close an epic whose REPORTED criteria have no operator entry.
