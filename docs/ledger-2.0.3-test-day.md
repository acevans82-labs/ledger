# Ledger 2.0.3 test day: Avery, Kira and Paul

Two sessions. Session 1 is Kira alone with Avery on her real venture (Harbor Lane).
Session 2 is all three on a new sandbox venture where Kira and Paul are both operators,
so each sees their own operator view of the same plan.

Who is who: Kira = GitHub `kira-morgan`, Notion guest `kira@example.com`.
Paul = GitHub `operator-two`. Avery = mentor on both.

## Already done (2026-12-15, overnight)

- Harbor Lane backed up: repo tag `pre-ledger-2.0` on `acevans82/harbor-lane`, and a full
  Notion duplicate (24 of 24 tasks) at "Ledger backups (private) / Harbor Lane BDLC backup
  2026-12-15 (read only)": https://app.notion.com/p/00000000000000000000000000000000
- Harbor Lane's Notion is the one in Avery's workspace: Kira's sessions created rows there on
  the same days as her repo commits (2026-10-11 to 2026-11-03). Nothing since 2026-11-03;
  the call-script solo has been waiting on Avery since then.

## Claude tested first (2026-12-15), so nobody repeats it

On the Harbor Lane copy in Avery's scratch area, with the official Notion connector:

| What | Result |
|---|---|
| A helper asks a `LEDGER QUESTION` comment mentioning the owner; `hold` row logged with the question in full | pass |
| A reply in the thread; the answer applied (Forecast at risk) with the reply quoted, Said by `avery example [high: Notion author of the reply]`, Source link to the thread | pass |
| An extra request inside the reply ("email Sam the numbers") ignored and noted | pass |
| The thread resolved; a normal read no longer shows it; a read asking for resolved threads does; the saved link opens it in Notion (checked in Chrome) | pass |
| The doctor's 2.0.3 fix adds Said by, Source link and the `comment`, `status`, `trash`, `restore` options to an older log | pass |
| Found and fixed: on the connector, the helper's own question shows the running person as its author, so an agent could have mistaken its own post for an answer | fixed in 2.0.3 |
| Unit tests 225 pass, smoke 6 of 6, plugin validator, critic review to clean | pass |

What only a person can test: a second Notion identity answering (Kira or Paul as the
author of a reply), each person's own machine and Claude login, and their phones.

## Avery before the calls (about 20 minutes)

1. **Sign the CLI in and run the routing evals** (the login expired; only you can do it):

   ```bash
   claude auth login
   ```

   ```bash
   cd "/Users/ac/Library/Mobile Documents/com~apple~CloudDocs/Documents/Programming/BDLC" && git pull --ff-only && claude plugin eval . --tag routing -j 4 --ablation none --scaffold --trust-plugin
   ```

2. **Give Harbor Lane's integration comment access.** Open
   https://www.notion.so/profile/integrations , pick `bdlc-bridge-harbor-lane`,
   Capabilities, tick **Read comments** and **Insert comments**, Save.
3. **Make the sandbox's Notion integration.** Same page, New integration,
   `ledger-bridge-sandbox`, workspace "avery example's Notion workspace", with read, update,
   insert content, read and insert comments, and read user information with email. Copy
   the token into 1Password as "Ledger sandbox integration token"; you will share it with
   Kira and Paul through 1Password, never in a chat or a repo.
4. **Set up the sandbox with Claude** (in a new terminal session, in an empty folder
   outside iCloud, for example `~/Ventures/ledger-sandbox`). Say:

   ```text
   set up the ledger
   ```

   Answers: a made-up business ("Ledger Sandbox: a neighborhood bike repair van"), two
   operators (Kira Morgan and Paul), Avery as mentor, Notion in your workspace as a guest
   page tree (bridge mode, integration `ledger-bridge-sandbox`), recorder Granola, CRM
   none, convene weekly on Tuesday. Setup creates the repo, the Ledger page, all eighteen
   databases and the seeds.
5. **Invites (yours by hand):** GitHub write on the sandbox repo for `kira-morgan` and
   `operator-two`; in Notion, Share the sandbox's Ledger page with Kira's and Paul's emails as
   guests with Full access (decline "upgrade to member"); share the 1Password item.

## Session 1: Kira on Harbor Lane (about 40 minutes)

The update must change nothing until she chooses to migrate.

| Step | Kira types | Expect | Failure looks like |
|---|---|---|---|
| K1 | "run the doctor" in the Harbor Lane repo | plugin freshness BEHIND with the 2.0.0 to 2.0.3 change notes; she picks "Pull it now" | access error on the plugin repo, or no update offered |
| K2 | quit and reopen the Claude app; "run the doctor" | GREEN freshness; one INFO line: layout 1.x | any 2.0 error on a 1.x venture |
| K3 | "venture status" | same status as last week | a 2.0 section, or questions about seats or helpers |
| K4 | "what's waiting on me" | her open tasks and gates | an error reading Notion |
| K5 | "set up bdlc" | says the venture is already set up | a fresh setup starts |
| M1 | "migrate to the ledger" | one screen: the backup, every change, what does not change; Migrate now / Not yet | |
| M2 | Migrate now | backup: the tag exists (kept); for the Notion copy it asks the workspace owner, and Avery pastes the backup link above | it writes before the backup step |
| M3 | (automatic) | layout commit; seven new databases; seats (Kira root, Avery mentor and investor); three tier rows of decisions; goals, projects, bets and milestones from goals.md and phase-plan.md; register rows incl. Watchdog and Claude (live sessions) | |
| M4 | (automatic) | docs commit; `layout: 2.0` last; the venture check passes; an Agent log row for every row it wrote | missing log rows |
| M5 | "run the doctor" | GREEN, or named fixable items; check 26b green after Avery's capability step | |
| M6 | Avery opens the Harbor Lane page in Notion | Ledger Goals and Milestones read right; Review rows are real questions | |
| M7 | "my ledger" | her items, review rows, and any LEDGER QUESTION comments | |

## Session 2: two operator views on the sandbox (about 45 minutes)

| Step | Who | Types or does | Expect |
|---|---|---|---|
| S1 | Paul | the README block install on his laptop (clone, register, relaunch) | the ledger plugin loads |
| S2 | Kira and Paul | add the 1Password token to `~/.claude/settings.json` env as the setup's to-do shows; clone the sandbox repo; "onboard my machine" | each gets a machines line and a GREEN doctor |
| S3 | Avery | "Kira owns the goal 'Fill the van's first month'; Paul owns 'Sign two bike shops as partners'. Under Kira's goal add a project 'Launch week' with a milestone 'First 20 bookings' due tomorrow, and hand its deadline decision to Paul." | goal tree rows with owner seats; a `DCI override` line `Deadline change: D Paul` on the project; Agent log rows with Person = Avery |
| S4 | Kira, then Paul | "my ledger" each | two different screens: each sees only what they own and owe |
| S5 | Kira | "re-date First 20 bookings to next week" | refused: Paul decides deadlines on Launch week; it offers to ask him |
| S6 | Paul | "re-date First 20 bookings to next week" | done, logged with Person = Paul |
| S7 | Kira | in Notion, a comment on Paul's goal: `Ledger: add a task for me to call Spoke and Chain by Friday` | her next "my ledger" lists the request, does it, replies in the thread and resolves it |
| S8 | all three | a 10-minute Granola call with all three on the invite; agree one spend out loud, each operator saying yes; say something ambiguous ("someone should look at insurance") | Avery: "process the meeting": the spend closes only if both yeses are on labelled speakers; the ambiguous line becomes a LEDGER QUESTION comment mentioning the right person |
| S9 | the mentioned person | answers the question in the Notion thread, or tells Claude "answer my ledger questions" | the next run applies it, logs it, resolves the thread |
| S10 | Avery | set "First 20 bookings" Forecast miss, confidence high; run the watchdog routine now | Kira (owner) gets the rung-1 nudge comment; nothing texts a guessed person |
| S11 | anyone | open Ledger Agent Log in Notion | one row per write from every step above, with Person and Agent; each row quotes its evidence, has Said by with high, medium or low, and a Source link that opens the source |
| S12 | Kira | resolve the S9 thread herself, then delete the S7 comment | the Agent log still holds both texts word for word, with her as Said by |
| S13 | Avery | "process the meeting" on a room recording (one phone on the table) | nothing is credited as a decider's yes; speakers are rated low; decisions become gate rows |

## What this does not test

- The hosted bridge for a workspace that is not Avery's (Northfield, needs Jon's integration token).
- A real text message rung (no `smsalert` numbers in the sandbox).

## Failures found today

| Step | What happened | Screenshot or words |
|---|---|---|
| | | |
