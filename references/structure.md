# Structure: people and seats, the goal tree, milestones, dependencies, scenarios

The Ledger 2.0 keeps one canonical plan for a venture of any size: who is in it, what it
is trying to do, what it is betting on, and how each piece is tracked. This file is the
doctrine. The Notion shapes are in `references/notion-schema.md` ("2.0 databases"); the
canon files are in `templates/canon/` (`org.md`, `goal-tree.md`, `scenarios.md`,
`dci.md`, `helper-register.md`). Source: plan decisions 1 to 4, amendment 33.

## One scale, solo to 100+

A solo venture and a 100-person organization use the same objects. Solo is not a mode
that turns things off; it is a tree with one node.

- **Solo** means exactly one operator (amendment 33). A solo venture has one operator seat (the
  root), every goal owned by that person; a mentor or investor on someone else gets a seat
  of their own reporting to the root (2.0.1) so DCI rows can name them, without making
  the venture multi-operator. It asks none of the multi-operator questions,
  gets the default DCI tier rows silently (`references/dci.md`), and has no convene to
  fill them. Mentor and investor seats held by
  other people do not make a venture multi-operator.
- **Multi-operator** means two or more people hold the operator role. The DCI table,
  groups, vaults and the convene appear only then.

Nothing a solo person did in 1.x gains a step in 2.0. ledger-doctor treats a venture
with one operator and no `org.md` as a one-node tree.

## People and seats

**A seat** is a node in the org tree: a job with a scope ("Northfield sales", "Harbor Lane
operations"). **A person** holds one or more seats. **A role** is assigned per seat, not
per person: operator, mentor, investor (funder for kind: mission), and any custom role a
venture adds. The same person can be operator on one seat and mentor on another.

| Field | Meaning |
|---|---|
| Seat | name of the node |
| Reports to | the parent seat (blank at the root) |
| Held by | one or more people |
| Roles | operator, mentor, investor, or a custom word, per holder |
| Scope | one sentence: what this seat owns |
| Groups | named lists this seat's holders belong to (see `references/vaults.md`) |

The root seat is the venture. In a solo venture the root is the only operator seat and its holder
carries every operator role (today's 1.x shape); mentor and investor seats on other people
report to it. `.ledger/config.md` `## People` stays the
machine-readable list of people and their notify channels; `docs/canon/org.md` is the
tree. When they disagree, the doctor flags it and `org.md` wins for structure, config
wins for contact details.

## The goal tree

Five levels. Each node has exactly one owning seat.

| Level | What it is | Required fields |
|---|---|---|
| Goal | an outcome by horizon (1 year, 3 years, 10 years) | horizon, measure, owner seat |
| Branch goal | a goal owned by a seat below the root, serving a parent goal | parent goal, owner seat, measure |
| Bet | a claim the plan depends on | claim, metric, kill line, owner seat, linked goal |
| Project | a chunk of work that serves one goal or bet | goal or bet, owner seat, milestones |
| Epic | the breakup of a project into executable units (the 1.x epic) | project, type, owner, tier |

Bets are the assumptions register made accountable: every bet is also a row in
`docs/canon/assumptions.md` with the same id, and a bet whose metric crosses its kill
line is a gate for the bet's DCI decider (`references/dci.md`).

1.x ventures already have goals (`docs/canon/goals.md`), phases and epics. Their phases
become projects at migration (`skills/ledger-migrate`); nothing is renumbered.

**Link the lowest node** (2.0.1). A row that links into the tree (a task, a milestone's
`On`, a log row) links the lowest, most specific node its content supports, never a node
together with its own ancestor; roll-up carries it upward. If the content does not settle
which child, ask, or link the parent. Several nodes only when they are genuinely different
branches.

**Status changes** follow `references/helpers.md`, "Status and comments": a helper sets
done or met only when confident; dropped or paused only on the words of the node's DCI
decider; re-dated only by the node's Deadline change decider (`references/dci.md`, "DCI on any node").

## Milestones

A milestone sits on a goal or a project. It is squishy but provable:

| Field | Meaning |
|---|---|
| Measure | a date, or a number by a date |
| Proof source | where the truth comes from (a metric, a document, a CRM count, a person's report) |
| Due | the deadline |
| Forecast | on track, at risk, miss |
| Forecast confidence | high, medium, low (the confidence rule, `references/helpers.md`) |
| Forecast evidence | the one-paragraph reason with links |
| Forecast by | the helper or person who set it, and when |
| Ladder rung | 0 to 4, the forecast ladder position (`references/helpers.md`, "The forecast ladder") |
| Ladder since | when the current rung was reached |
| Review | checked when a medium-confidence write waits for a human |

A forecast is set by a helper with evidence, or by a person. Only a high-confidence miss,
or a medium one a human confirmed, starts the forecast ladder (amendment 37).

## Dependencies and roll-up

A dependency is a recorded edge: "B needs A". Edges run between any two nodes (goal,
bet, project, epic, milestone), across seats. The Ledger never infers an edge; a person
or a helper with evidence records it.

Roll-up rules, applied by any skill or helper that changes a forecast:

1. **Up.** A child's miss sets its parent's forecast to at least at risk, with the child
   cited as evidence. Two misses under one parent, or one miss on the parent's critical
   path, sets the parent to miss.
2. **Across.** A node that depends on a missed node becomes at least at risk.
3. **Never down.** A parent's change never edits a child. It nudges the child's owner.
4. **Cascade writes follow the confidence rule.** A cascade inherits the lowest
   confidence along its path.

## Scenarios

Scenario planning is never cut. A scenario is a named case over the money model and the
bets:

| Field | Meaning |
|---|---|
| Name | base, up, down (and any named extra case) |
| Assumptions | the values each bet and model input take in this case |
| Triggers | the observable signals that say the venture is now living in this case |
| Effect on goals | which goals and milestones move, and by how much |
| Response | what the venture does if the trigger fires |
| Critic verdict | the latest critic attack on this case, with the pass number |

Base is the plan of record. Up and down are required for every multi-operator venture and
offered to solo ventures. ledger-critic attacks each case separately (a case is a
document for the ruleset; `references/critic-ruleset.md`, "Scenarios"). A trigger that
fires is a convene agenda item. Canon file: `docs/canon/scenarios.md`.

## Review state

Every row a helper writes with medium confidence carries Review = checked and its
evidence. A person clears it by confirming, correcting or rejecting. Rejecting reverses
the write and logs it. The per-person view "Needs my review" lists rows on nodes they
own.
