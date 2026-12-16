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
2. **How the Ledger asks** (Avery, 2026-12-15). Three kinds of question, nothing in between:
   - **One choice.** A single multiple-choice question in ask mode (the ask tool's buttons in
     Claude Code; lettered options where there are no buttons), the recommended option first
     and marked "(Recommended)". Used when one decision matters right now ("Write it?",
     "Start discovery now?", "Which route fits?").
   - **Quick batch.** Several quick-hit questions in one turn, each with an ID, so a person
     dictating answers them all in one reply ("1A, 2C, 3: Dana Ruiz, 4B"). A question with
     options gives letters and marks the recommended one; a question with a short answer
     says how short ("a few words", "a number"). Never a story question inside a batch.

     ```text
     1. What is it today?
        A. An idea, nothing sold yet
        B. Early: some market feedback or first sales
        ...
     2. Your name, as people should see it? (a few words)
     ```
   - **Story.** One open question, essay format, alone in its turn, when the Ledger needs
     reasons, history or context: "Dictate this; be as verbose as you like, the more detail
     the better. Cover: <three to five points>." Never two story questions in one turn.
   Choose the lightest kind that gets the answer: one choice before a batch, a batch before a
   story. Every kind offers **I don't know** where a fact may be unknown, and every turn that
   asks anything ends with the Later line and its date ("Or say **Later**: I'll ask again at
   your next session, or on Sunday 2026-12-20"), every batch included, not only the first.
   Defaults are offered as a lettered option ("Z. Use the recommended answers for 2 to 5"),
   never as a word to type.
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
| J1b | First goals and scenarios | a quick batch: the six-month goal and the three-year goal; then one or two things that could realistically happen in the next six months (below) | ledger-setup config interview (idea, or nothing written); ledger-discovery Context first step 6 (sources, confirming what they say); ledger-migrate Step 4b | `first_goals:` and `first_scenarios:` lines in `docs/discovery/venture-config.md`, with the Goals and Scenarios rows written on yes | `set my first goals` |
| J3 | Gap interview | only the checklist items no source answered | ledger-discovery Stages 0 and 1 | the checklist in the transcript is complete | `start the ledger` |
| J4 | People and contacts | "Who else is involved?" then "Shall I pull your contacts from <source>?" | ledger-setup, ledger-intake | config `## People` confirmed; Partners/People rows exist, or `contacts: declined` in venture-config | `pull in my contacts` |
| J5 | Connectors | "Connect <system> now? It lets me watch <metric> for you." | ledger-setup item 14 | each system in config is `on`, `off` (declined) or `listed` | `connect my systems` |
| J6 | Goals, milestones, projects | proposes the goal tree from the interview; the person edits | ledger-discovery Stages 2 and 3, ledger-migrate Step 4b | Goals rows exist with owners and Due dates | `plan my goals` |
| J7 | Decision rights | proposes a decider for each decision type; the person edits | ledger-migrate Step 4b, ledger-convene | every Decision Types row has a Decider (solo: the three tier rows) | `convene the ledger` |
| J8 | Scenarios | builds on J1b's scenarios: sharpens each trigger, adds a Down and an Up case, offers the full pass | ledger-scenarios, ledger-discovery Stage 3b | Scenarios has Base plus every J1b scenario with a dated trigger, and Up and Down (multi-operator) | `plan the scenarios` |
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

## First goals and scenarios (J1b)

Avery's ruling, 2026-12-15: during onboarding every person answers at least a short-term goal,
a long-term goal, and one or two tangible scenarios for the next six months, so goal and
scenario planning are seeded before discovery's full interview. Asked once, early; refined
later by discovery's goal tree (Stage 3b) and ledger-scenarios. When the person's sources
already say it, the Ledger proposes their wording as the recommended option and asks only
"Still right?".

**Goals, one quick batch.** Options are tailored to the profile; the recommended one is the
likeliest for this stage. For an idea (1A):

```text
1. Six months from now, what has to be true for you to say this is working?
   A. A first paying customer (Recommended)
   B. Proof people want it: sign-ups, letters of intent or a waiting list
   C. Launched and covering its own costs
   D. Something else (say it in a few words)
2. The number that proves it? (a number and a date, for example "3 families by June 30";
   I don't know is fine)
3. Three years from now, what does it look like? (a sentence: size, who it serves, what it
   pays you)
```

For a running business (1B to 1E) question 1 offers growth, margin, a new line, a hire or a
sale, and question 3 asks where the business is in three years against today's numbers.

**Scenarios, one choice then one quick batch.** "What could realistically happen in the next
six months that would change the plan? Pick one or two; one that hurts and one that helps is
best." A multi-select tailored to the profile; for an idea: A. Nobody pays at the price you
need. B. A license, rule or partner takes longer than planned. C. Your own time or money runs
short. D. It takes off faster than you can handle. E. Something else (say it). For a running
business: a key customer leaves; a big contract lands; costs jump; a key person leaves; a
competitor or a rule changes. Then, for each one picked, a quick batch:

```text
1. How would you know it is happening? (the sign, and where you would see it)
2. By when would you know? (a month)
3. What would you do first? (a few words; I don't know is fine)
```

At least one scenario is required to leave onboarding; the Ledger recommends a second.
A person who cannot name one picks from the menu; **Later** is allowed only after one is
named.

**Played back in full before the write.** The setup playback (or discovery's, or migrate's)
shows the goals and each scenario as written, not only a file name: the six-month goal with
its number and date, the three-year goal, and per scenario the sign, the month and the first
move. The yes covers what the person read.

**Never asked again.** Discovery's checklist section 2 (goals by horizon) starts from these
rows: the six-month and three-year lines and the success picture are proposed from them as
the recommended options ("A. Three families book a second weekend by 2027-06-15, from your
first goals (Recommended)"), and only the horizons not yet recorded (30 days, 90 days, one
year) are asked. "Which is the real goal" recommends the six-month goal.

**What is written (shown first, on yes):** `first_goals:` and `first_scenarios:` lines in
`docs/discovery/venture-config.md`; Notion Goals rows (Level goal, the six-month goal due on
its date, the three-year goal due three years out, Owner seat the person's) and one Scenarios
row per scenario (Name, Triggers = the sign and the month, Effect on goals = the goal it
moves, Response = the first move, or "to decide at the first convene"), beside the Base row.
Rows the person answered with I don't know carry Review checked. Discovery's goal tree and
ledger-scenarios build on these rows; they never ask the same question again.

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

- **New venture, idea only:** J0, J1 (answer "just an idea"), J1b, J3, J4, J5, J6, J8, J9, J10.
- **New venture with context or a council run:** J0, J1, J2, J1b (confirming what the sources say), J3 (gaps only), then as above.
- **1.x venture migrating:** ledger-migrate Steps 1 to 4 then Step 4b walks J4 to J10; J1 to
  J3 are already done by the venture's 1.x discovery; J1b's scenarios are asked in Step 4b.
- **A second person joining:** J0, then J4 (their contacts), J5 (their connectors), J7 (the
  rows that wait for them), J10.
