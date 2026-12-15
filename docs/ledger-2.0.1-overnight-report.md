# Ledger 2.0.1: overnight test report (2026-12-15)

**Result: 2.0.1 released.** https://github.com/acevans82-labs/ledger/releases/tag/v2.0.1

Every fix below came from running 2.0 for real against a full copy of Harbor Lane.
Kira's live venture, repo and Notion were not touched. Test script for today:
`docs/ledger-2.0.1-test-day.md`.

## What was tested, and how

| Test | How | Result |
|---|---|---|
| Unit and consistency | `tests/test_ledger_check.py`, 223 cases (pytest) | pass; 8 bugs in `ledger_check.py` fixed first |
| Install smoke | fresh config folders: install from the local repo, from `acevans82-labs/ledger`, from the old `acevans82-labs/bdlc` name | 6 of 6 pass, 36 skills each time |
| Plugin validator | `claude plugin validate` | pass (advice only: no LICENSE, README install line) |
| Routing | 93 eval cases in `evals/routing/` | written; the real run needs the CLI signed in (see below). Proxy run (two independent judges per case): 185 of 186, the one split fixed |
| Migration, end to end | full copy of Harbor Lane: repo copy pushing to a local remote, Notion tree duplicated under the scratch page; the migrate skill followed step by step | done; 11 defects found and fixed |
| Watchdog forecast ladder | step 6b run by hand on the copy | found 3 defects (fixed); escalation row, register row and log row written |
| Meeting intake | run on the real 2026-09-15 Harbor Lane call in Granola, writing to the copy only | correctly held; found 2 defects (fixed) |
| My Ledger check | query on the copy | lists gates, milestones and goals needing review |
| Spec critic on the 2.0.1 diff | independent reviewer, three passes | first: 1 blocker, 5 majors; second: 1 major; third: clean |

## What was wrong, now fixed

- **The worst one:** a new owner-matching rule would have changed behavior on unmigrated
  ventures (Harbor Lane included): a fuzzy name match could become a gate's owner, and
  the watchdog texts gate owners. Now 1.x ventures match exactly as before, and on 2.0 a
  guessed person is never written as the owner of anything the watchdog texts.
- **Migration:** wrote `layout: 2.0` before the docs existed (a crash looked broken, not
  half-done); expected phases in Notion (Harbor Lane keeps them only in the repo); goal
  horizons (30 days, 90 days, pivot check) did not fit the Horizon field; did not resolve
  people to Notion users; seeded seats and decision types differently from the docs; no
  Watchdog row in the helper register, so the forecast ladder had nothing to log as.
- **Schema:** Tasks `Source` had no `watchdog` option, so the watchdog's escalation row
  failed outright through the connector; Goals had no `Review` field the migration sets.
- **Watchdog:** a date-only deadline was read as midnight UTC (evening the day before in
  Ohio); a milestone first seen after its date escalated without ever telling its owner;
  the doctrine and the routine disagreed on whether any reply resets the ladder.
- **Meeting intake:** an in-room call lists only the recorder as attendee and has one
  unlabelled microphone, so the operator looks absent and no decision can be attributed.
  Now: asked live, held unattended; decisions close only on labelled speakers.
- **Setup:** its inline config sketch used different key names from the real template.
- **Templates named clients** (Jon, Northfield) in shipped text; now generic.
- **Your Recall rules, generic parts, built in:** a "no helper ever" list; no register row,
  no writes; live vs unattended edit scope (`others:` fields for the three helpers that
  must touch rows they did not create); people matched by email, then phone, then full
  name; duplicate checks; never overwrite with older information; questions parked as
  Helper log rows for the person who must answer; doctor check 25 extended. Gap table:
  `docs/ledger-2.0.1-governance-port.md`.

## Decisions that are yours (defaults applied so testing is not blocked)

1. Notion comments for nudges and chases only, never provenance comments. (Recall bans
   comments outright; the Ledger's chase ladder runs on them.)
2. A name-only match counts as certain only when the name is unique in the venture's
   People list. (On the hosted bridge there is no user list, so names are all it has.)
3. Only a node's DCI decider may drop or pause it (for solo, that is the operator).
4. Not done, needs your yes: new Helper log actions (`status`, `archive`, `restore`) and a
   `stalled` status on Goals and Milestones.

## Found in the live Harbor Lane (read only; nothing changed)

- The Ventures row's **Operator** field is blank; Kira is not set as a Notion person on
  it. Migration will ask, rather than copy the blank.
- **Tasks has two status fields** (`State` and `Status`) with overlapping options. Old drift;
  worth one cleanup with Kira.
- **No Phases rows** in Notion; phases live in `docs/phase-plan.md`.
- The live **90-day goal** (100 Chesterfield calls by 2026-12-15) was due yesterday, and its
  call-script solo is escalated to you, not approved.
- The duplicate under the scratch page, "Harbor Lane COPY (migration test, safe to
  delete)", holds a real copy of the venture's data. Delete it with the scratch page when
  done: https://app.notion.com/p/00000000000000000000000000000000

## Not proven yet

- The routing evals on the real router: the `claude` CLI's login on this Mac expired, and
  I do not sign in for you. Run `claude auth login` once, then:

  ```bash
  cd "/Users/ac/Library/Mobile Documents/com~apple~CloudDocs/Documents/Programming/BDLC" && claude plugin eval . --tag routing -j 4 --ablation none --scaffold --trust-plugin
  ```

- Skills run by Claude as the plugin (tonight I followed each skill's steps myself; the
  headless runs needed the same login).
- Two people on one venture, the hosted bridge, and a real text message rung.
- An existing install upgrading from 0.12.0 in place (fresh installs under the old name
  work; Kira's laptop is the real test, step K1).

## Repo access (checked tonight)

Read access to `acevans82-labs/ledger`: kira-morgan, operator-two, operator-three, operator-four.
Pending invites: AsyncScripter, Kallin1421. Which login is Paul's is yours to confirm.
