# The journey: the Ledger leads (2.0.7)

Avery's ruling, 2026-12-15: the Ledger is an agent-first system. People sit back and the Ledger
onboards them, asks their goals, tells them to pull in their contacts and connect their
connectors, sets the goals, works out the milestones and defines the projects. Everything is
an interview. Nobody has to know when to convene, what to say, or what comes next.

This map is shared by ledger-setup, ledger-discovery, ledger-migrate, the second-machine
path and the session-start check in the CLAUDE block.

## The rules every step follows

1. **The Ledger leads.** After the person's first phrase ("set up the ledger", "migrate to
   the ledger", "onboard my machine for <venture>"), they never have to type a skill phrase.
   Every turn ends with ONE question, or the next step offered as buttons, the recommended
   one first and marked.
2. **One question per turn**, with a default wherever one exists.
3. **Later is always a button.** Choosing it creates a gate row owned by this person (Kind
   gate, Gate type other, Phrase = the step's phrase below, Source helper) and says when it
   will come back as a date ("I'll ask again at your next session, or on Monday 2026-12-21 if
   you have not opened one"): the gate's Due is the next convene day, or two days out when
   none is set.
4. **Ask what they have before asking anything else** (J1), read only what they point at,
   then ask what has changed since the newest source (J2), then interview only the gaps.
5. **Dates come from the Ledger.** The convene day, the first convene, readout days and the
   next planning step are proposed with a date; the person accepts or changes it.
6. **Show, then write.** Nothing is written to Notion or the repo before the person's yes on
   what will be written.
7. **Plain English.** Every Ledger word is defined the first time (`references/plain-english.md`).

## The steps

| # | Step | The Ledger asks | Skill | Done when (read from the venture) | Phrase for Later |
|---|---|---|---|---|---|
| J0 | Machine | "Whose machine is this, and which seat do you hold?" | ledger-setup (main run or second machine) | config `machines:` has a line for this person | `onboard my machine for <venture>` |
| J1 | Context | "What do you already have?" (Context first, ledger-discovery) | ledger-discovery, ledger-intake | `docs/intake/inventory.md` exists, or `docs/discovery/venture-config.md` says `context: idea only` | `start the ledger` |
| J2 | What changed | "Your newest source is from <date>. What has changed since?" | ledger-discovery | `docs/discovery/interview-transcript.md` has a `## What changed since <date>` section | `start the ledger` |
| J3 | Gap interview | only the checklist items no source answered | ledger-discovery Stages 0 and 1 | the checklist in the transcript is complete | `start the ledger` |
| J4 | People and contacts | "Who else is involved?" then "Shall I pull your contacts from <source>?" | ledger-setup, ledger-intake | config `## People` confirmed; Partners/People rows exist, or `contacts: declined` in venture-config | `pull in my contacts` |
| J5 | Connectors | "Connect <system> now? It lets me watch <metric> for you." | ledger-setup item 14 | each system in config is `on`, `off` (declined) or `listed` | `connect my systems` |
| J6 | Goals, milestones, projects | proposes the goal tree from the interview; the person edits | ledger-discovery Stages 2 and 3, ledger-migrate Step 4b | Goals rows exist with owners and Due dates | `plan my goals` |
| J7 | Decision rights | proposes a decider for each decision type; the person edits | ledger-migrate Step 4b, ledger-convene | every Decision Types row has a Decider (solo: the three tier rows) | `convene the ledger` |
| J8 | Scenarios | "What is coming in the next 90 days that could change the plan?" | ledger-scenarios | Scenarios has Base plus every named scenario the person gave, or `scenarios: none yet` in venture-config | `plan the scenarios` |
| J9 | Rhythm | proposes the convene day and the first convene date; offers to draft the invite | ledger-setup 5b, ledger-migrate Step 4b | config `convene:` set and a first-convene gate row exists (multi-operator) or the convene day is set (solo) | `set my rhythm` |
| J10 | Helpers | "Turn on your morning check? Which threads should the digest read?" | ledger-helpers | `~/.claude/ledger/helpers.md` lists this venture | `turn on my helpers` |
| J11 | Running | the session-start check | ledger-helpers, ledger-doctor quick | every step above done | none |

## Where you are is read, never stored

Each step's "done when" is read from the venture: files, config and Notion rows. No journey
state file exists, so nothing drifts. At session start (the CLAUDE block), after the doctor's
quick check, the Ledger finds the first step not done for the person at this keyboard and
says it in one line, with **Start now** and **Later**:

```text
Next in your setup: J5 connectors. Connecting QuickBooks lets me track burn for you.
```

A step owed by someone else (J7 waiting on the other operator) is named with that person
and is not offered here.

## Routes through the map

- **New venture, idea only:** J0, J1 (answer "just an idea"), J3, J4, J5, J6, J8, J9, J10.
- **New venture with context or a council run:** J0, J1, J2, J3 (gaps only), then as above.
- **1.x venture migrating:** ledger-migrate Steps 1 to 4 then Step 4b walks J4 to J10; J1 to
  J3 are already done by the venture's 1.x discovery.
- **A second person joining:** J0, then J4 (their contacts), J5 (their connectors), J7 (the
  rows that wait for them), J10.
