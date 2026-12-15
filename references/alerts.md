# Alerts: the escalation ladder for human gates

When a Ledger step needs a person who is not in the session (an approval, a vote, a ruling,
a confirmation), the system must keep asking that person until they act. This file is the
doctrine; the mechanics live in `templates/routines/routine-watchdog.md` and the answering
side in `skills/ledger-inbox/SKILL.md`. Owner decisions 2026-09-28/29.

## A gate is a Tasks row

A gate is a row in the venture's Notion Tasks database with `Kind = gate`. It carries the
three things a chase needs: an **Owner** (who owes the answer), a **Requested by** person
(whose step is waiting, the person in the session that created it), and a **Phrase** (what
the owner says, from their own machine, to answer it: `approve epic 1.2`, `cast my gate
vote for phase 1`). It also carries `Gate type`, `Gate since` (the ladder's T0), `Chase
count`, `Snoozed until`, `Status` (`todo`, `doing`, `waiting`, `done`, `dropped`), and a
relation to the epic or phase it is about. The epic itself stays in its working state;
`waiting-external` is for third parties only.

## The two functions, never conflated

- **The record** is written at event time by the skill that needs the answer, through
  ledger-inbox's create-gate helper: the row, a mention comment on the task page and on the
  epic or phase page (the first Notion mobile push), and the `Needs human` flag on the
  epic. Notion is the spine: first to know, never last.
- **The chase** is an attention problem and runs quiet to loud. Attention cannot be
  observed (no API reports a read, a reply, or an archived notification), only action can,
  so only action stops the chase: the row leaving `todo` or `doing`, or a snooze.

## The ladder

| Rung | When (gate age) | Channel | Who | Config knob (default) |
|---|---|---|---|---|
| 0 | at creation | Notion mention comment | owner | none (the creating skill) |
| 1, 2, 3 | 1h, 2h, 4h | fresh `Ledger CHASE:` comment | owner | `watchdog_ladder_unit` (hours) |
| 4 | 8h | comment plus a text | owner | `sms_after_hours` (8) |
| 5 and on | daily after 8h | comment plus a text | owner | the unit |
| requester | 48h and every rung after | `Ledger STUCK:` comment plus a text | the Requested by person, in addition to the owner | `requester_after_hours` (48) |
| mentor | 96h and every rung after | added to the requester's comment and texted | the mentor, when neither owner nor requester | `mentor_after_hours` (96) |

Each due rung is one sweep of the hourly watchdog; the cron's sleep window is the only
quiet-hours mechanism. When `Requested by` is empty (a routine created the gate), the
mentor is the requester. The requester's own phrases are `assign <name> to <task>`,
`snooze task <task> for <duration>`, or answering it themselves when the tier allows.

## Why N lives in Chase count on the row

The rung number is a `Chase count` property on the gate row, not a count of the watchdog's
own prior comments. Three reasons: counting comments needs the Read comments capability on
the integration and a property does not, so the ladder still advances when the capability
click was missed; a number on the row is visible to every human in the database view; and
a cheap model counts badly across paginated comment threads and cannot miscount a single
integer it reads and increments.

## Why the text rung is late by design

Ledger gates are measured in days, not minutes: an approval owed by a mentor who is at a
showing is answered that evening, and nobody should be texted at 9 AM for a gate created
at 8 AM. So the first four rungs are Notion pushes and the text arrives at 8 hours. The
Notion push is the spine and the guarantee; the text is the louder rung on top of it, sent
only to the number on the person's own People line (`smsalert:<digits>`), and skipped
silently when the line has no number or `SMSALERT_APIKEY` is absent.

## The GSM-7 and 157-character rule

One text is one 160-character GSM-7 segment. A curly quote, a middle dot, or an accented
letter flips the whole message to UCS-2 and cuts the segment to 70 characters, so the
watchdog transliterates every text to plain ASCII with one python line (curly quotes and
the middle dot mapped, accents stripped; `iconv` was tried and behaves differently per
runner) and cuts it to 157 characters, leaving room for the carrier. A text is a
pointer to the Notion row and the Phrase, never the content of the decision.

## Snooze

`snooze task <name> for <duration>: <reason>` (ledger-inbox) sets `Snoozed until` and writes
the reason to Notes; a snooze without a reason is not a snooze. The watchdog filters
snoozed rows out. On expiry the ladder restarts from the expiry moment with `Chase count`
reset to 0, as if the gate had just been created. Snoozes and their reasons stay on the
row on purpose: they are the on-record why.

## The heartbeat

No news is the success state, which makes a dead watchdog indistinguishable from a healthy
venture. So the first write of every run, before any read, is `Watchdog heartbeat` on the
Ventures row (and `Watchdog note` when something needs a human click). ledger-doctor check
18 reads the stamp by subtraction: healthy under 2h in the awake window, under 12h across
the sleep gap; stale means the token is missing from the environment, the repo left the
sources, or the routine is off, and the doctor says which.

## Three limits of the polling design

1. Latency is the cron interval plus the run: a rung due at 14:00 fires at 14:23 at the
   earliest, and rung 0 is the creating skill's own comment, never the watchdog.
2. The routine belongs to one account (the mentor's), so only that person can run it on
   demand (`run the watchdog now`); everyone else waits for the next sweep.
3. Environment variables are set in the claude.ai environment editor by hand; no API sets
   them, so adding a venture's token is always a human step (ledger-setup item 17).

## Why Ledger has no on-call skill, and what comes after

NDLC has an on-call switch because a build gate can block a pipeline within minutes. A
Ledger gate is a business decision owed in days, and the ladder plus the requester rung is
the pager: the owner is bumped, then texted, then the person whose step is waiting is told
to reassign, snooze, or walk over. The successor, when instant paging is ever wanted, is
Notion integration webhooks delivered to a receiver that texts on the event. That receiver
is software, and therefore the notion-bridge NDLC project, never built inside Ledger.

## Two dogs

The Ledger watchdog is separate from NDLC's in every way that matters: its own cloud
environment (`ledger-cheap`), its own sender name (`Ledger`), its own people (a venture's
operator, mentor, and investor), and its own goal (a decision owed, not a PR label). One is
never the other, and neither reads the other's config.
