# Helpers: the register, the log, the confidence rule, the forecast ladder

Helpers are the agents that keep a venture's plan honest between convenes. Plan
decisions 7 to 12, amendments 35 to 38, 41, 42 and 46. The register and log are copied
from the shape of Avery's Recall Agents database and Agent Log.

## The word

"Helpers" is the default, set by `helper_word` in `.ledger/config.md` at onboarding. A
venture may pick agents, keepers, or its own word; every skill says that word back to the
humans. Never "watchers". (The internal word in files and code stays "helper".)

## Two layers

| Layer | Runs where | Sees | Writes as |
|---|---|---|---|
| Venture helpers | scheduled cloud routines on one host account (`host_account` in config; Avery's for Northfield until Jon is set up) | the venture repo and the venture's state store, nothing else (amendment 40) | the venture integration |
| Personal helpers | each person's own machine (local scheduled tasks, a session-start hook, or by hand), or that person's Duet | whatever that person can see, vaults included | that person |

Isolation for venture helpers is checked, not asserted (amendment 40): the routine uses a
GitHub token granted only the venture repo and a Notion integration shared only with the
venture's Ledger page. ledger-doctor check 24 verifies a known vault returns 404 for the
venture token when the person running the doctor holds the vault list.

Many people will let Duet do most of this. Bigger organizations need managed helpers with
one job each, registered as venture helpers.

## The helper register

One row per helper, in the state store (`Helpers` database) and mirrored in
`docs/canon/helper-register.md`.

| Field | Meaning |
|---|---|
| Name | e.g. "My Ledger check" |
| What it does | one sentence |
| Trigger | schedule, event, or by hand |
| Where it runs | venture (host account routine) or personal (each person's machine) |
| Instructions live in | the skill section or routine template path |
| May write | allow-list of databases and fields; deny by default |
| Needs a yes for | the actions that wait for a human regardless of confidence |
| Status | planned, active, paused, retired |
| Built by | person or agent and the date |

For personal helpers "May write" is an instruction, not a permission (amendment 42):
the person's Notion access is wider. ledger-doctor check 25 reads the helper log and
flags any write outside the allow-list.

## The helper log

One entry per row a helper creates or changes, in the state store (`Helper log`
database).

| Field | Meaning |
|---|---|
| Entry | "<helper>: <action>, <row>" |
| Helper | relation to the register |
| Person | whose machine or whose launch (blank for venture helpers) |
| Model | the model that ran |
| Action | create, update, forecast, nudge, text, warn, escalate, hold, undo |
| Row | link to the row written |
| What changed | exact values for fields |
| Evidence | why, with links; "Review because:" first when confidence is medium |
| Source id | the meeting id, message id, or routine run that produced it |
| Confidence | high, medium |

**One write per source** (amendment 41). Before writing, a helper queries the log for the
source id. If a row exists for that source and venture, it adds to that row; it never
creates a second. This is what lets four people run meeting intake on the same meeting.
The check runs twice, before the write and right after it (amendment 52): if a second row
for the same source appeared in between, the later row is merged into the earlier, the
later one archived, and the merge logged.

## The confidence rule (same as Recall)

| Confidence | What the helper does |
|---|---|
| high | write, cascade (roll-up in `references/structure.md`), log |
| medium | write, set Review, put the evidence on the row, log; no cascade; no ladder |
| low | do nothing; at most one line in the person's next My Ledger check |

Overrides, always:
- A DCI row flagged "always needs explicit human approval" is never decided by a helper.
  A meeting yes counts only under `references/dci.md`, "The flag and the meeting yes".
- Anything that touched a vault, and any intake of a meeting that did not include every
  operator and was not marked, is **held**: written as a pending item into the launching
  person's own vault (one vault: there; several or none: the private pending list at
  `~/.claude/ledger/pending/`, amendment 50), never the venture, until the promotion interview
  (`references/vaults.md`). The confidence rule applies only after promotion (amendment
  38). A scheduled helper has nobody to interview, so it holds and never promotes.

## The forecast ladder

Separate from the 0.12.0 gate ladder (`references/alerts.md`), which is unchanged and
stays the only ladder for Kind = gate rows (amendment 36). This ladder runs on milestone
forecasts of migrated ventures. **The account watchdog runs it** (amendment 49) as a step
after the gate sweep (`templates/routines/routine-watchdog.md`, "Forecast step"), with the
same sender and number rules as gates. Personal helpers set forecasts; they never text
other people. Unmigrated (`.bdlc`) ventures have no forecast ladder (amendment 48). Defaults below; every knob is per helper in `.ledger/config.md`
`## Forecast ladder`.

| Rung | When | What | Knob (default) |
|---|---|---|---|
| 1 nudge | a high-confidence miss forecast, or a confirmed medium one | a comment on the milestone mentioning the owner, with the evidence | none |
| 2 text | the nudge has had no action for 48 hours | a text to the owner's `smsalert` number (skipped when none) | `forecast_text_after_hours` (48) |
| 3 warning | 48 hours before the deadline | comment and text: "I have to escalate this unless you tell me why the context is wrong." The person has 1 day. | `forecast_warn_before_hours` (48), `forecast_warn_grace_hours` (24) |
| 4 escalate | the warning has had no action for the grace period, or at once when the deadline passes with the milestone unmet | comment mentioning the escalation target plus a text, and a gate row for that target | none |

**Action** stops or resets the ladder: the forecast changed (back to on track, or a new
forecast with evidence), the milestone was re-dated by the person DCI allows, or the
owner recorded a reason in a reply. Silence is not action. A reason that the helper
judges does not explain the miss keeps the rung and says why.

**Collisions.** When rungs collide (a miss forecast inside 48 hours of the deadline), the
later rung wins and earlier ones are skipped. A forecast after the deadline goes straight
to rung 4.

**Escalation target.** The decider for "deadline change" on that node under DCI, including
overrides; else the owner of the parent node; else the mentor. Skip any target who is the
person the ladder is already chasing (amendment 51); when every target is that person,
rung 3 is the last rung. Solo (amendment 46): the
ladder still runs for the person's own milestones through rung 3 and stops at the person
when there is no mentor.

**Medium forecasts never ladder** until a human confirms them (amendment 37).

## Day-one helpers (Northfield)

Each is a section of `skills/ledger-helpers/SKILL.md` and a register row with Status
active. Layer and trigger per amendment 42.

| Helper | Layer | Trigger |
|---|---|---|
| My Ledger check | personal | a session-start hook in the venture repo, plus a morning local scheduled task; "my ledger" by hand |
| Meeting intake | personal (whoever holds the recording) | "process the meeting", or a local scheduled poll of the recorder |
| Text digest | personal | an evening local scheduled task; allow-listed threads only |
| Convene prep | venture (host account routine) | the day before the convene; "prep the convene" by hand |

## Backlog (Status planned)

Seeded into every multi-operator venture's register at setup:

- Live DCI monitor: flags a decision taken without its consulted people.
- Numbers helper: reconciles model inputs against the books and the CRM.
- Dependency helper: proposes edges from meeting and message evidence.
- Distillation helper: suggests what could move out of a vault; approval only.
- Scenario trigger watch: checks scenario triggers weekly.
