# Ledger 2.0.1 test day: Kira and Paul

A script for one sitting. Each block says who does it, the exact phrase to type, what
should happen, and what counts as a failure. Write failures in the table at the bottom.

## Before anyone starts (Avery, 5 minutes)

1. Sign the Claude CLI back in on this Mac so the routing evals can run (`claude auth login`
   in a terminal), then run the eval suite once:

   ```bash
   cd "/Users/ac/Library/Mobile Documents/com~apple~CloudDocs/Documents/Programming/BDLC" && claude plugin eval . --tag routing -j 4 --ablation none --scaffold --trust-plugin
   ```

2. Repo access (checked 2026-12-15): `kira-morgan`, `operator-two`, `operator-three` and `operator-four`
   can read `acevans82-labs/ledger`. Invites still pending: `AsyncScripter`, `Kallin1421`.
   Confirm which login is Paul's.

## Kira: the update must change nothing (Harbor Lane stays 1.x)

Kira's laptop has the plugin installed under its old name (`bdlc`). Harbor Lane is a
1.x venture (`.bdlc/config.md`). After the update, everything she does today must work
exactly as before until she chooses to migrate.

| Step | Kira types | Expect | Failure looks like |
|---|---|---|---|
| K1 | "run the doctor" in the Harbor Lane repo | the doctor runs; plugin freshness says BEHIND and shows the 2.0.0 and 2.0.1 change notes; she picks "Pull it now" | an error that the plugin repo cannot be found (access), or no update offered |
| K2 | quit and reopen the Claude app, then "run the doctor" again | freshness GREEN; one INFO line: layout 1.x, say "migrate to the ledger" when ready; no other new errors | any ERROR about missing 2.0 files on a 1.x venture |
| K3 | "venture status" | the same status she got last week | a 2.0 section, or a request to set up seats or helpers |
| K4 | "what's on my plate" or "what's waiting on me" | her open tasks and gates from the Tasks database | nothing, or an error reading Notion |
| K5 | "set up bdlc" (old phrase, deliberately) | it recognizes the venture is already set up and says so | it starts a fresh setup |

## Kira and Avery together: migrate Harbor Lane (optional, only if K1 to K5 pass)

Migration runs only with the operator at the keyboard (Kira). It was rehearsed tonight
on a full copy of Harbor Lane (repo copy plus a duplicated Notion tree); the fixes it found
are in 2.0.1.

| Step | Who types | Expect |
|---|---|---|
| M1 | Kira: "migrate to the ledger" | one screen listing every change and what does not change; buttons Migrate now / Not yet |
| M2 | Kira: Migrate now | solo venture: no questions; repo commit 1 (layout) pushed |
| M3 | (automatic) | seven new Ledger databases beside the old ones; seats (Kira root, Avery mentor and investor); ten decision-type rows; goals, projects, bets and milestones from goals.md and phase-plan.md; helpers register with the Watchdog row |
| M4 | (automatic) | commit 2 (docs: raci.md as the DCI table, org, goal tree, scenarios, helper register, decision log entry); `layout: 2.0` written last; the venture check passes |
| M5 | Kira: "run the doctor" | GREEN or named, fixable items only |
| M6 | Avery: open the Harbor Lane page in Notion and look at Ledger Goals and Ledger Milestones | the tree reads right; anything marked Review is a real question |
| M7 | Kira: "my ledger" | her items, plus anything marked Review |

Undo if needed: before the Notion step, revert the layout commit; after it, revert both
commits; the new databases stay in Notion, unused (never deleted by the skill).

## Paul: a fresh two-operator venture from nothing

Tests setup, seats, DCI, the meeting yes and the helpers with two real people. Needs Paul
to have read access to `acevans82-labs/ledger` and his own Claude app.

| Step | Who types | Expect |
|---|---|---|
| P1 | Paul, on his laptop: follow the README block install (clone into the local marketplace path, register, relaunch) | the ledger plugin loads; "run the doctor" outside a venture says there is no venture here |
| P2 | Avery: "set up the ledger" in a new empty folder, two operators (Avery and Paul) | the onboarding questions from references/onboarding.md (helper word, recorder, CRM, convene day); the seven 2.0 databases and the eleven core ones |
| P3 | Avery: invite Paul to the test venture repo and share its Notion page | (by hand; nothing automated invites anyone) |
| P4 | Paul: "onboard my machine" in his clone | second-machine path: his machines line, his Notion path probe, GREEN doctor |
| P5 | Avery and Paul: hold a 10-minute recorded call in Granola with both on the invite; agree one spend decision out loud, each saying yes | Avery: "process the meeting": the decision closes only if both deciders' yeses are attributed to labelled speakers; otherwise a gate row with the passage |
| P6 | Paul: "my ledger" | the gate or decision from P5, and anything waiting on him |
| P7 | Avery: "prep the convene" | a prep page in Notion linked from the invite; Granola private notes for the convener only |
| P8 | Avery: "plan our scenarios" | base, up and down cases with triggers, each attacked by the critic |

## What tonight could not prove (watch for these)

- A real two-person venture end to end (Paul block).
- The hosted bridge for a workspace that is not Avery's (needs Jon's integration token).
- A text message rung (no test phone numbers in the copy).
- The routing evals on the real router (CLI was signed out; see the first block).

## Failures found today

| Step | What happened | Screenshot or words |
|---|---|---|
| | | |
