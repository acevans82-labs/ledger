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
2. **How the Ledger asks** (Avery, 2026-12-15). Two forms, nothing in between:
   - **Multiple choice** for anything with a short answer: the recommended option first and
     marked "(Recommended)", the rest after. Several questions may go in one turn when each
     has an ID and each option a letter, so a person dictating can answer "1A, 2C, 3B":

     ```text
     1. What is it today?
        A. An idea, nothing sold yet
        B. Early: some market feedback or first sales
        ...
     ```
     In Claude Code the ask tool (buttons) is used when it is available; the ID'd text form
     is the same questions where it is not.
   - **One open question** when the Ledger needs a story, reasons or context: "Dictate this as
     long as you like; the more detail the better. Cover: <three to five points>." Never
     several open questions in one turn.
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
| J0b | Profile | stage, years, people, revenue, anything unusual (below), multiple choice | ledger-setup config interview (or discovery when setup did not ask) | `profile:` lines in `docs/discovery/venture-config.md` | `start the ledger` |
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
| J10 | Helpers (last; one a week through the enablement project, `references/enablement.md`) | at each helper milestone: two sentences on what it does, then **Turn it on** / **Not now** | ledger-helpers | every helper milestone of `Stand up the Ledger` is met or dropped | `turn on my helpers` |
| J11 | Running | the session-start check | ledger-helpers, ledger-doctor quick | every step above done | none |

## The profile comes first (J0b)

Asked right after the venture's name, before anything about plans, so the Ledger never talks
to a business ten years in as if it were an idea. One multiple-choice batch:

1. **What is it today?** A. An idea, nothing sold yet. B. Early: some market feedback or
   first sales. C. A one-person business that pays (solopreneur). D. A small business with a
   team. E. An established operation, several years in, growing or scaling.
2. **How long has it been running?** A. Not started. B. Under a year. C. 1 to 3 years. D. 3 to
   10 years. E. More than 10 years.
3. **How many people work in it, you included?** A. Just me. B. 2 to 5. C. 6 to 20. D. 21 to
   100. E. More than 100.
4. **Revenue in the last 12 months?** A. None yet. B. Under $100k. C. $100k to $1M. D. $1M
   to $10M. E. Over $10M. F. Rather not say.
5. **Anything unusual about where it stands?** A. No (Recommended). B. I am buying it or
   taking it over. C. It is losing money or has stalled. D. It is a non-profit or a cause.

Questions 2 to 4 are skipped when 1 is A. The answers set:
- **The route** (ledger-discovery): 1A Fresh Idea; 1B to 1E Existing Business; 5B Takeover;
  5C Turnaround; 5D sets the kind to mission.
- **The voice:** "your idea" for 1A; "your business" otherwise; for 1D and 1E the interview
  asks about the team, the books and the systems before the offer, and never asks "what
  would make you stop".
- **What the Ledger asks for next** (J1): 1A offers "Just an idea" first; 1D and 1E offer
  books, a client list and project plans first.
- **Default spend tiers:** scaled to revenue (4C: $1k / $10k; 4D: $5k / $50k; 4E: $25k /
  $250k), shown for **Keep** / **Change**.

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
