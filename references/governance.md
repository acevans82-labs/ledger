# Governance: decision rights, operating rhythm, RACI, logs, and metric sources

The four governance docs NDLC does not have (decision rights, operating rhythm, RACI, the
investment thesis) plus the two registers the critic attacks. This reference defines the
formats; bdlc-discovery writes the first versions, bdlc-closeout patches them, bdlc-critic
attacks them.

## Decision Rights (`docs/governance/decision-rights.md`)

### The three tiers

| Tier | Who | When it applies | What happens |
|---|---|---|---|
| `decide-and-inform` | Operator alone | Routine execution inside an approved epic | Operator acts, logs it in the Decision Log, mentor reads the log |
| `decide-with-review` | Operator proposes, mentor approves | Anything that changes how the business presents itself or commits money above the operator's threshold | Nothing goes live until the mentor says so; bdlc-acceptance routes the approval |
| `escalate` | Mentor and investor together | Capital, deal terms, phase gates, kill criteria, canon changes | Decision recorded with both names; investor readout references it |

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
| Spending the phase budget past 80 percent | escalate | bdlc-reporting flags it before it happens |

### Graduation at closeout

bdlc-closeout asks one question per with-review category: "Did the operator make this call
correctly, unprompted, at least twice this phase?" A yes moves the category to
`decide-and-inform` with a dated entry in the Decision Log. This is the mentorship progress
bar; the count of graduated categories per phase appears in the investor readout.
Graduation can reverse: a with-review category that produced a refuted assumption or a
kill-criteria miss returns to with-review at the next closeout.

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
| Investable | A returns model and numbers an outsider would fund; deal terms and governance exist | returns model with measured inputs; deal terms signed or termsheet-ready; governance docs current | investor tier (explicit button) |

Rules the critic and bdlc-closeout enforce:

- A phase whose `earns_stage` names a stage must have gate metrics that cover that stage's
  "what must be true" column. Otherwise the critic's Check 9 returns REVISE.
- Demotion: a fired kill criterion or a refuted assumption that invalidates the earlier gate
  moves the stage down one or more rungs at closeout, with a decision-log entry at
  `escalate` citing the evidence. Promotion and demotion are both recorded; a stage is
  never edited by hand in Notion.
- A phase may earn `none`: a hardening phase (books cleanup, a legal fix, a tooling pass)
  that leaves the stage where it was. This is normal, not a failure.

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
`delivered`. bdlc-readout drafts each readout two days before due; bdlc-reporting lists
every missed readout by name and days overdue on every status query, and the weekly
operator check-in agenda opens with the list. Two consecutive missed investor readouts
escalate to the mentor as a decision-log entry; the operator is told this rule exists.

## Roles and Responsibilities (`docs/governance/raci.md`)

### Domains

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
An entry at `escalate` with one name is a format error bdlc-doctor reports.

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
at the next closeout (or sooner via bdlc-replan if a phase depends on it).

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
say which it means). An agent that fills a REPORTED value is a bug; bdlc-acceptance refuses
to close an epic whose REPORTED criteria have no operator entry.
