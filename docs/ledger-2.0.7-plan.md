# Ledger 2.0.7 plan: the Ledger leads

Owner: Avery. Written 2026-12-15 from the full doctor run on the Harbor Lane test copy and Avery's
ruling the same evening. Target: real users on Thursday 2026-12-17; Paul (SP Cylinders, the
1.x port with two operators) and Avery (Ridgeline, a new venture) test first.

## The ruling (Avery, 2026-12-15, verbatim in substance)

The Ledger is an agent-first, L4 system. People sit back and the Ledger onboards them, asks
their goals, tells them to pull in their contacts and connect their connectors, sets the
goals, works out the milestones and defines the projects that get them there. Everything is
an interview. Nobody has to know when to convene, what to say, or what comes next: the
Ledger tells them what to do, when and how, or offers it ahead of time. Paint by numbers.

People arrive two ways: with a lot of context (a client list, QuickBooks, project plans, a
business plan, council runs) or with just an idea and a council run. Either way the Ledger
asks what they have, goes and gets it, asks what has changed since, closes the gaps by
interview, and then steps them through planning.

On Ridgeline (his words): "It should say, 'What context do you have? Do you have any business
plans? Have you run any councils?' Then I'll tell it where to get all this stuff. It should
then ask me what's changed since the council run, ask me clarifying questions, interview me,
just like it would do if I uploaded any other business plan or any other context." The
Ledger never goes looking for a council run on its own; it asks, and the person says where.

On SP Cylinders: the migration interviews Paul to fill the 2.0 gaps: who the other operators
are, the decision rights (DCI), the scenarios that are coming, the council tether, and the
rest of what 2.0 adds.

## What "done" means (the L4 test)

1. After the first phrase ("set up the ledger", "migrate to the ledger", "onboard my machine
   for <venture>"), the person never has to type a skill phrase. Every turn ends with one
   question, or the next step offered as buttons with the recommended one first.
2. One question per turn. A default is offered wherever one exists.
3. "Later" is always allowed, and the Ledger says when it will ask again (a gate row owned by
   that person, or the session-start check).
4. The Ledger asks what the person has before it interviews, reads what they point it at, and
   asks only what the sources do not answer, then asks what has changed since the newest
   source.
5. Convene timing, readouts and the next planning step are proposed by the Ledger with a date,
   never left for the person to remember.
6. Nothing is written to Notion or the repo before the person's yes on the plan shown.

Proved by the journey tests in Part F, not by reading the skills.

## Part A: the journey (new reference, `references/journey.md`)

One map from install to running, shared by setup, discovery, migrate and the session-start
check. Each step: when it applies, the question the Ledger asks, the skill that runs it, done
when, and the next offer.

| # | Step | Ledger asks | Skill | Done when |
|---|---|---|---|---|
| J0 | Machine | "Whose machine is this?" | setup (second machine) | `machines:` line |
| J1 | Context | "What do you already have?" (below) | discovery, Context first | each named source read or deferred |
| J2 | What changed | "Your newest source is <date>. What has changed since?" | discovery | answer recorded |
| J3 | Gap interview | only the checklist items no source answered | discovery Stage 0/1 | checklist complete |
| J4 | People and contacts | "Who else is involved? Shall I pull your contacts from <source>?" | setup, intake | People and Partners rows |
| J5 | Connectors | "Connect <x> now? It lets me watch <metric>." | setup item 14 | each connected or declined |
| J6 | Goals, milestones, projects | proposes the goal tree from the interview, person edits | discovery Stage 2/3, structure | goal tree seeded |
| J7 | Decision rights | proposes a decider per decision type, person edits | convene or migrate | DCI rows filled |
| J8 | Scenarios | "What is coming in the next 90 days that could change the plan?" | scenarios | Base plus named scenarios |
| J9 | Rhythm | proposes convene day and readout days, books the first convene | setup 5b, onboarding | `convene:` set, first convene date on a gate |
| J10 | Helpers | "Turn on your morning check? Which threads should the digest read?" | helpers | helpers on or declined |
| J11 | Running | session-start check: what moved, what you owe, next journey step | helpers, doctor quick | every step done |

**Position is derived, never stored:** each step's done-when is read from the venture (files,
config, Notion rows). The session-start check (CLAUDE block) computes the first unfinished
step and offers it in one line with **Start now** / **Later**. "Later" on a step creates a
gate row owned by this person with the step's phrase, so the watchdog and the inbox carry it.

## Part B: context first (new ventures; ledger-discovery)

A new section **Context first** runs right after the belongs-in-the-Ledger gate and the kind,
before the route. The route is then inferred from what came back, and confirmed.

1. Ask, as a multi-select with "Just an idea" as its own button: **What do you already have?**
   A business plan or deck; council runs; a customer or client list; books (QuickBooks or a
   spreadsheet); contacts; project plans or a task list; meeting recordings; a website or
   listings; contracts or leases; just an idea.
2. For each one picked, ask **where it is**, one per turn: a file path or folder, a connector
   (QuickBooks, Drive, Granola, Attio, Calendar, Contacts), a URL, or a council workspace.
   Never search for it unasked. A council run: the person names the workspace and the effort
   (or picks from the efforts listed in the workspace they named; `references/council-tether.md`).
3. Read each source. ledger-intake inventories it (`docs/intake/inventory.md`, Intake rows).
   A council effort is read as evidence: brief, each round's ledger and dashboard, consults;
   its verdicts are claims to confirm, never facts.
4. Play it back in one screen: what each source says about the checklist, with a citation per
   line, and the date of the newest source.
5. Ask **What has changed since <date>?** Record the answer as the freshest source.
6. The interview (Stage 0 and Stage 1) skips every checklist item a source answered; those
   are confirmed in batches ("These eight came from the council run of 2026-10-24. Still
   true?" Yes / Edit some), and only the rest are asked.

## Part C: the migration interview (ledger-migrate Step 4b, new)

Runs after the Notion seeds (Step 4) and before the docs (Step 5), on solo and multi-operator
ventures alike. One question per turn; every question has **Later**, which records a gate row
owned by the operator with the step's phrase.

1. **People.** "Here is who the Ledger knows: <People>. Who else operates <venture> with you?"
   For each new person: name, role (operator, mentor, investor or funder, observer), email
   (to find their Notion user), GitHub login (for the repo invite, which the owner sends).
   Writes `## People`, recomputes `operators:`, adds seats. Adding a person never invites
   anyone; the report lists the invites the owner sends.
2. **The 2.0 choices** (`references/onboarding.md`), now asked on every venture that has two
   or more operators after step 1.
3. **Decision rights.** Show the decision types from `templates/canon/dci.md` with a proposed
   decider for each (from the tiers and the seats). Buttons: **Fill them now**, **At the first
   convene with <other operators>**. Now: one type per turn, accept or change. Rows the other
   operators must agree to are marked for the convene.
4. **The goal tree.** Show the seeded goals, projects and milestones with owners and dates.
   "Anything wrong or missing?" Edits are applied and logged.
5. **Scenarios.** "What is coming in the next 90 days that could change the plan?" Each
   answer becomes a named scenario (trigger, what it changes, the response), seeded through
   ledger-scenarios. Then offers Up and Down.
6. **Council.** "Do you use a council for big calls?" Yes: the person names the workspace,
   and ledger-council records the tether. No: nothing.
7. **Helpers.** Offers the morning check, meeting intake (when a recorder is connected) and the
   text digest (asks which threads). Each on or off.
8. **Connectors and contacts.** Part B's connector and contacts questions.
9. **Rhythm.** Proposes the convene day and the first convene date with the operators named;
   creates the first-convene gate rows; offers to draft the calendar invite (sending is the
   person's yes).

Step 7's close then prints the schedule: what happens next, when, and who.

Also:
- **D-row mirror.** The Step 5 decision log entry "Migrated to the Ledger 2.0" is mirrored to
  a Decisions row in the same step (the 2.0.6 doctor run found D-022 in the log with no row).
- **Second operator.** The second-machine path (ledger-setup) on a 2.0 venture runs the same
  journey from the new person's seat: their surfaces, vaults and helpers, their contacts, and
  the DCI rows still waiting for them.

## Part D: fixes from the 2.0.6 doctor run

1. **Setup item 16 (0.12.0 gate schema) adds Epics `Needs human` (checkbox) and `Escalation
   reason` (text).** Both were missing on Harbor Lane.
2. **`escalated` epics are converted.** Item 16 (and the doctor) finds any epic whose State
   is `escalated`, a state removed in 0.12.0, and offers the conversion with the operator's
   yes: State in-review, Needs human ticked, Escalation reason from the last `## Critic Pass`
   heading's ESCALATE text, and an escalation-door gate owned by the mentor with the phrase
   `resolve the escalation on epic <name>`. Never silent.
3. **Doctor: state values.** Check 5 also flags any row whose State or Status value is not in
   `references/notion-schema.md`'s list (RED for an escalated epic with no gate, naming the
   epic, the date and who it waits on).
4. **Doctor check 21: Watchdog row** matches a Helpers row whose name starts with "Watchdog";
   a longer name is offered a rename to "Watchdog" (plain state).
5. **Doctor check 21: Readouts kind** also offers coaching-check-in and observer.
6. **Doctor check 11: readouts are owed from Phase 0 kickoff**, not from setup; before
   kickoff the check reports "not started (discovery)" and green.
7. **Doctor check 1:** a `crm:` choice that conflicts with the connected-systems list (crm
   none, pipedrive on) is flagged with both lines; tiers written inline are accepted when
   `docs/governance/decision-rights.md` exists and matches.
8. **Doctor check 8 on a machine with no registry at all:** says so plainly and offers to
   create `~/.claude/ledger/registry.md` with this venture's row (plain state, shown).

## Part E: repair the test copy

On "Harbor Lane COPY (migration test, safe to delete)" only, after the release: run the
doctor and apply its fixes: add the two Epics properties, convert the Chesterfield epic (Avery's
yes is given for the copy), rename the Watchdog row, add the Readouts options, mirror D-022,
sync the CLAUDE block, stamp the machines line. Re-run the doctor; the target is READY WITH
WARNINGS (the watchdog routine and the registry stay owed on the live side). The live Almost
Home is not touched.

## Part F: tests

1. **Unit tests** (`tests/test_ledger_check.py`): each Part A to D rule is present in the
   files that carry it (the 2.0.x pattern).
2. **Routing eval** once after the descriptions change (93 cases plus new ones for "what's
   next", "I have a business plan", "add an operator").
3. **Journey sims** (multi-turn): a harness in which a persona model plays the person,
   answers only what it is asked, and knows no Ledger phrases; a turn cap per journey.
   - J-new-council: a new venture whose person has a council run (a fixture council
     workspace with one effort, rounds and consults).
   - J-new-idea: one sentence, nothing else.
   - J-new-heavy: a business plan file, a client list CSV, a project plan.
   - J-port-multi: a 1.x venture, one operator, a second operator to add (SP Cylinders shape).
   - J-second-operator: the added operator onboarding their machine.
   Graded by script plus a rubric judge against the L4 test above. Pass: every journey
   meets all six points. Notion is not reachable in sims; the skills' degraded mode is used
   and Notion writes are checked by plan, not by effect.
4. Budget: up to $300 of Claude runs (Avery, 2026-12-15).

## Part G: Paul's steps for SP Cylinders (rewritten for 2.0.7)

`for-paul-sp-cylinders-ledger-2.md` in my-council, replaced: Part 1 backup by hand
(unchanged), Part 2 update and restart, Part 3 "migrate to the ledger" and answer its
interview (what it will ask: other operators, Avery's details, decision rights, the goal tree,
scenarios, the council, helpers, connectors, the first convene), Part 4 what Avery does on his
machine. Sent to Avery to forward; nothing is sent to Paul by Claude.

## Release

2.0.7: CHANGELOG, plugin.json, CLAUDE block stamp, ledger_check, pytest, smoke, `claude
plugin validate`, no em dashes, tag, push, `claude plugin update ledger@ledger`, iCloud BDLC
folder pulled. Then Part E.
