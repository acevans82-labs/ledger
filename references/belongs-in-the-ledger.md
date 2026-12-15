# The belongs-in-the-Ledger gate

Not everything someone builds deserves a venture around it, and pretending otherwise is
how a methodology gets ignored. Most of what Avery builds is software for himself or a
friend: DeeperCut, ANA, Inbox-for-Miller. Those are NDLC projects, full stop. They carry
no thesis, no operator, no investor, no gate metrics, and wrapping Ledger machinery around
them would produce paperwork nobody reads about a business nobody intends to run (owner
ruling 2026-08-24).

This gate is the front door. ledger-discovery runs it BEFORE Stage 0, before the kind
question, before the route: a candidate that fails is politely declined with "this is an
NDLC project, not a venture" and pointed at the product's own repo. Nothing about
failing is a demotion; NDLC-only is the right lifecycle for most software, forever.

## The decision tree

Diagram 14 in `references/diagrams.md` draws it. In words:

**Q1. Is this software you are building for yourself or a friendly, with no intent to
make it a business or a mission?**

- YES -> **NDLC only. Stop.** Run it as a product in its own repo with NDLC's discovery,
  phases, and quality loop. No venture, no Notion venture house, no thesis. This is
  DeeperCut, ANA, and Inbox-for-Miller today.
- NO -> Q2.

**Q2. Does someone other than you depend on it, AND do you intend to invest in growing
it - money, a second person, or your own committed time?**

Both halves must be true. A friend using a tool is dependence without investment; a
plan with no user is investment without dependence. Neither is a venture.

- NO -> **NDLC only** (if it is software worth keeping), **or nothing**.
- YES -> Q3.

**Q3. Is the intent profit or outcome?**

- Profit (sells something, keeps the margin) -> **Ledger, kind `business`**.
- Outcome (a philanthropy, a cause; delivers an outcome and must keep being funded) ->
  **Ledger, kind `mission`**. Kinds are vocabulary profiles, brief section 4d.

**Q4. Does it already have a proof point?**

A proof point is something that already happened that makes you believe this works: a
paying customer, a placement, a partner who came back unprompted.

- YES -> the **Existing Business route**, and the proof point rides along into
  discovery: it is what Stage 0's proof-point interview interrogates and what the
  investment (or impact) thesis is built on.
- NO -> the **Fresh Idea route**, where the proof point is a hypothesis Phase 0 exists
  to earn.

## The worked examples

| Thing | Q1 | Verdict |
|---|---|---|
| DeeperCut | built for Avery himself | NDLC only today |
| ANA | a product Avery built; an app in NDLC, a proof of concept, likely never a business. Reid is a person who works on it with Avery, not a stakeholder demanding a venture | NDLC only today |
| Inbox-for-Miller | built for a friendly | NDLC only today |
| Harbor Lane | people depend on it, capital and a second person invested, profit intent, placements already happened | Ledger, business, Existing Business route |
| openharbor.example | outcome intent, Avery invests his own time, solo | Ledger, mission, solo venture in the personal workspace |

Mission-kind examples elsewhere in the plugin stay generic (openharbor.example, an
IVF foundation) and never name partners.

## Graduation: how an NDLC product becomes a venture

An NDLC-only verdict is re-askable, but only on evidence. ANA graduates ONLY if it shows
a spark - strangers asking to use it, someone offering money, a workflow a real customer
would pay for - AND Avery decides to invest in that spark. Then it onboards through this
same gate, answering Q2 yes this time, and enters via the **Existing Business route
carrying the proof point that was the spark**. The spark is not skipped past; it is the
first thing discovery's Stage 0 interrogates, because one spark is one anecdote and the
critic will say so.

The full path, from the NDLC side: `references/ndlc-integration.md`, "The graduation
path: product to venture".

## Where the gate is enforced

- **ledger-discovery** runs it as the first act of route detection, before Stage 0. A
  venture that fails the gate is declined in one short, kind paragraph naming which
  question it failed and what to do instead ("run NDLC in that repo"); nothing is
  created, not even a parked Ventures row.
- **ledger-setup and ledger-solo** do not run it (setup wires what discovery will vet; a
  solo needs an existing venture), but a session asked to "set up the ledger" for something
  that obviously fails Q1 should say so and point here before scaffolding anything.
- The gate is about intent, which only the owner can report. The agent asks the four
  questions plainly and records the answers; it never infers a "no intent to invest"
  from silence, and it never upgrades a hobby to a venture to be encouraging.
