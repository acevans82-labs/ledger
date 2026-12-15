# DCI: decider, consulted, informed

Who decides what, in one table per venture. Plan decision 5, amendments 33, 34 and 35.
DCI replaces the 1.x DIC and RACI shapes. `docs/governance/raci.md` keeps its filename
for the 2.0 release only (so 1.x citations do not break) and holds the DCI table;
2.1 moves it to `docs/governance/dci.md`.

## The three columns

- **Decider (D).** Who decides. More than one decider means all must agree; one no is a
  no. A decision with two deciders is one gate row per decider, and it closes only when
  every row is answered yes.
- **Consulted (C).** Must be talked to before the deciders decide. Consultation is
  recorded (a comment, a meeting passage, a message) and cited on the decision.
- **Informed (I).** Told after. The decision log entry plus a mention is enough.

## The decision-type table

Filled at the first convene of any venture with more than one operator (the convene
script below). A solo venture gets the default tier rows below silently and skips only
the convene that fills it (amendment 33), so a mentor's review and escalate tiers keep
working exactly as in 1.x. An unmigrated `.bdlc` venture keeps its 1.x DIC or RACI doc
untouched (amendment 48).

| Decision type | Decider | Consulted | Informed | Always needs explicit human approval |
|---|---|---|---|---|
| Budget (above the decide-and-inform cap) | | | | yes |
| Hiring and contractors | | | | yes |
| Pricing | | | | yes |
| Goal change (add, drop, re-measure a goal) | | | | yes |
| Deadline change (re-date a milestone) | | | | no |
| Legal and contracts | | | | yes |
| Partner terms | | | | yes |
| Capital, entity, equity | | | | yes |
| Kill line reached on a bet | | | | yes |
| Phase or project gate | | | | yes |
| Spend under the cap | | | | no |
| Content and outreach | | | | no |

Rows can be added. Every row must name at least one decider before the convene closes.

**The tiers become default rows** (amendment 34). A venture migrating from 1.x starts
with: decide-and-inform = the operator decides, the mentor is informed, no flag;
decide-with-review = the mentor decides, the operator is consulted, flag yes;
escalate = the mentor and the investor decide together, flag yes. Spend thresholds and
graduation at closeout (`references/governance.md`) carry over unchanged: graduation
moves a decision type's decider, it does not create a tier.

## DCI on any node (2.0.2)

DCI is not only a venture-wide table: every node of the goal tree (goal, branch goal, bet,
project, milestone) can carry its own answers, so one goal can give different people
different parts of it ("on the Kiosk project, Paul decides pricing; Jon re-dates its
milestones").

- **Where it lives.** `DCI override` on the Goals or Milestones row, one line per decision
  type: `<decision type>: D <names>; C <names>; I <names>`. Mirrored in
  `docs/canon/goal-tree.md`.
- **Node decision types.** Besides the venture table's types, four belong to every node:
  **Drop or pause**, **Deadline change** (re-date the node or its milestones), **Measure
  change**, and **Reassign** (change the owner or hand a decision type to someone).
- **Resolution, nearest first.** For a decision on a node: the node's own override line for
  that type; else its parent's, walking up to the root goal; else the venture table's row
  for that type (Drop or pause and Measure change read the **Goal change** row, Deadline
  change reads the **Deadline change** row, when the venture table has them); else, for the
  four node types, the **node's owner** decides, consulting
  nobody and informing the venture table's Goal change informed people. So by default the
  owner of a goal drops, pauses, re-dates and re-measures it, until they hand a type to
  someone else.
- **Handing it off.** A node's decider for Reassign (by default its owner) may write an
  override line on that node handing one of the **four node types** to another person; that
  is itself a logged write, and it binds the node and everything under it until changed.
  An override for any other type (spend, pricing, hiring, legal, anything flagged) may be
  written only by that type's own decider as the venture table resolves it, and in a
  multi-operator venture is confirmed at the next convene. Handing off upward
  (to someone above the owner in the org) needs nothing; handing to a peer or below is
  fine too; the doctor lists every override so nobody forgets one exists.
- **Same rule everywhere.** The forecast ladder's rung 4, the helpers' status rules
  (`references/helpers.md`), meeting intake and the convene all resolve a decider this way.

**Who may change a deadline is a DCI answer**, never a hard-coded rule.

## The flag and the meeting yes

A row with the flag always needs a decider's explicit yes; no helper may decide it, at
any confidence. A clear yes in a recorded meeting counts as that approval only when
every decider's yes is in the transcript, attributed to that speaker with a `Said by` rated
high (`references/helpers.md`, "Evidence and citations"; amendment 35, tightened 2.0.3).
Meeting notes and AI summaries never count: they are not anyone's words. The meeting intake then:

1. closes each decider's gate row with the passage cited (meeting id, time, speaker);
2. writes the decision log entry;
3. notifies each decider with a one-step undo ("say `undo <decision id>` within 48 hours
   and it reverts").

A yes from one decider of two, a paraphrase, or a "sounds fine" from someone not named
as decider leaves the gate open, with the passage attached as context.

## The convene script (first multi-operator convene)

Run by `ledger-convene`. About 20 minutes. Every operator present, or the convene waits.

1. Read the decision-type table aloud with the defaults above.
2. For each row: who decides? Write names, not roles. Two names means both must agree;
   say so out loud.
3. For each row: who must be talked to first? Who is told after?
4. For each row: does it always need explicit approval? Default from the table.
5. Ask: "Is there any project where this table is wrong?" Record overrides.
6. Read back the deadline-change row specifically: it decides where every forecast
   escalation lands.
7. Every operator says yes to the table. The table is relocked and committed; the
   decision log records the relock.
