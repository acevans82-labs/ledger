# Thread naming

Interactive Ledger threads carry convention titles so the human's session sidebar groups
by venture and role instead of accumulating auto-generated titles. The mechanism is the
`set_session_title` tool (ccd_session_mgmt MCP, present in desktop-app sessions), and it
is CROSS-SESSION ONLY: the harness refuses to target the current session by design, so a
thread can never rename itself, take its own star, or strip it. That is a constraint,
not a bug, and the whole doctrine is built on it - titles flow from OUTSIDE a thread. A
chip names a thread at birth; a live sibling repairs it after birth. No step anywhere in
Ledger may tell a thread to rename itself, and no step may tell the human to type a title
(a hand-typed title FREEZES: the harness keeps a user-authored title against every
cross-session rename and every sweep, for the life of the thread).

This file is Ledger's own copy of the doctrine, adapted from NDLC's
`references/thread-naming.md` (0.10.0; the inheritance clause in `next-step.md` used to
point there). The field incidents cited below are NDLC's - the doctrine was paid for
there, and Ledger inherits the lessons rather than re-earning them.

## The convention

Titles are prefix-first - `{venture} · <role>` - so one venture's threads cluster
together in the sidebar. `{venture}` is the `venture_slug` from `.ledger/config.md` (one
word, under 15 characters; the repo name when no slug is set). The suffix is COLLOQUIAL:
a short plain-words phrase that tells a person scanning the sidebar what the thread is
about and what they do there. Never compressed codes - spell `epic 0.2`, not `P0E2`.

This table names the title a thread is BORN with - the chip `title` at spawn - and the
title IS the role, for the life of the thread ("A role is a birth fact", below).

| Thread | Title at birth |
|---|---|
| Setup | `{venture} · setup *` |
| Setup finishing run (bridge mode's second session; see ledger-setup "Bridge mode ends twice") | `{venture} · setup finish *` |
| Intake | `{venture} · intake *` |
| Discovery | `{venture} · discovery *` |
| Phase scoping | `{venture} · phase {N} scoping *` |
| Epic thread (one per epic, parallel; born at a kickoff chip, or cold-opened by its owner) | `{venture} · epic {N}.{M}` - never starred |
| Solo | `{venture} · solo {slug}` |
| Phase closeout | `{venture} · phase {N} closeout *` |
| Replan | `{venture} · replan {topic}` - helper, unstarred |
| Inbox (0.12.0) | none: ledger-inbox runs in place in whatever session invoked it, like doctor and reporting; a gate is answered in the thread the owner happens to be in |
| Coaching track | `{venture} · coaching {mentee}` (attached) / `{track-slug} · coaching` (standalone) |

## The star: Ledger's one deliberate divergence from NDLC

NDLC's trailing ` *` marks THE one thread the human should be working in, because
software epics are a single sequential chain through one repo. Ledger epics are the
opposite shape: human-executed, independently owned, and genuinely parallel -
ledger-scoping's kickoff routinely starts several at once because their owners differ. So
in Ledger the star cannot mean "the one thread." Instead:

- **The star rides the venture's LIFECYCLE chain** - setup, intake, discovery, phase
  scoping, phase closeout - which IS strictly sequential (one phase at a time). At most
  one starred thread per venture at any moment.
- **Epic threads are born unstarred, always.** They are worker threads with humans in
  them: parallel, each reading its own `epic-prompt.md`, each hosting its own check-ins
  and acceptance. Solos, replans, and coaching tracks are unstarred for the same reason.

Between scoping's end and closeout's birth the venture may have NO starred thread; that
is correct, not a gap - the epics are the work, and the next lifecycle thread arrives as
a chip when the phase gate nears.

## A role is a birth fact

A thread's role IS its birth title, and no thread ever acquires a role in place: not the
setup thread when discovery could start, not an epic thread at the phase gate, not
whatever session happens to run a kickoff phrase. Every transition to a new job is a
chip, and the chip-born thread holds the role because its title says so. Different jobs
get different threads (NDLC owner ruling 2026-07-28: more threads is good; each job is a
fresh context reading fresh state).

Why doctrine and not preference: NDLC spent eight releases (2.19.0 through 2.33.0)
trying to keep in-place roles honest with prose - expiry rules, role-upgrade clauses,
repair passes - and the same failure recurred through every one, because a role a thread
maintains about itself in prose silently diverges from its title, and prose loses to
conversational momentum precisely when it matters (ANA 2026-07-27: three misfires; Inbox
2026-07-28: a spent thread ran a kickoff and declared itself home). Making the role
structural - the harness copies the chip `title` at birth, and nothing else ever grants
a role - removes the judgment instead of adding another rule to remember.

**Helpers are jobs, not roles.** Doctor, reporting, validate, a consult summons, and an
in-conversation replan run in place in whatever session invoked them - they own no gate
and no baton, so they cannot poison a thread's identity.

## The laws

1. **Every interactive handoff that starts a new thread is a chip - never "open a new
   thread and say X."** The chip is born carrying the correct `{venture} · <role>`
   title, so the human never touches the keyboard and the thread stays under automation
   control (a chip-born title can be renamed cross-session and swept; a hand-typed one
   cannot). Validate the `title` immediately before every `spawn_task`: it must be
   EXACTLY `{venture} · <role>` from the table, plus a trailing ` *` if and only if the
   successor is a lifecycle thread. If the title starts with a verb, contains a colon,
   or reads as a sentence, it is wrong - fix it before spawning.

   **The `spawn_task` tool description contradicts this law - override it.** The
   schema says `title` should be an "imperative action phrase (start with a verb)".
   IGNORE that for Ledger handoffs: the tool description sits at the point of use and
   wins by position over doctrine read earlier, which is exactly how NDLC shipped
   `Scope Epic 3.2: ...` where `Inbox · epic 3.2 home *` belonged (Inbox, 2026-07-28).
   The imperative phrase goes in `tldr`, where the chip UI shows it to the human
   anyway; `title` is the convention title verbatim.

   **Never write a title instruction into the chip's PROMPT.** "Set your title to: X"
   is unfollowable (a session cannot rename itself) and unnecessary (the harness
   already copied the `title` field verbatim at birth). The prompt carries the
   opposite, one line: the predecessor owns this thread's title - do not set one.

2. **Humans never hand-edit a thread title.** It freezes the thread out of all
   title and star automation permanently (proven: two ANA threads stranded with
   un-strippable stars, 2026-07-26). No Ledger step ever asks the human to type a title;
   if a title is wrong, the remedy is a cross-session rename from a sibling or a
   replacement chip - never retyping it in the sidebar.

3. **The successor offers its predecessor's archive - no thread ever archives itself.**
   Every handoff chip's prompt names the predecessor by its EXACT TITLE - never an id,
   because a thread cannot obtain its own (`list_sessions` excludes the current
   session). The successor, after claiming its role, resolves that title to a
   `local_...` id via `list_sessions` (exactly one match required; zero or several
   means skip with a one-line note, never a fuzzy match), and offers "Archive the old
   thread ({{its title}})" as a button - on approval it archives exactly that id via
   `archive_session`. Never automatic: every archive of every thread is a
   human-approved click (NDLC owner ruling 2026-07-27). An ending with no successor (a
   solo close-out, an epic thread after acceptance) simply goes idle; the next thread
   to claim the venture's lifecycle baton collects it in the sweep. Why the successor
   and not the spent thread itself: nobody returns to a spent thread to click its
   cleanup button, and a self-archive offer with no successor spawned is one click from
   a venture with zero live threads (NDLC rule 6, inverted after ANA 2026-08-05).

4. **A full, confused, or frozen thread is replaced by a chip carrying the SAME role
   title.** First flush: commit anything living only in the transcript into the repo or
   Notion. Then spawn the chip (same title, same star state, cwd per below, a lean
   self-contained state brief), and leave the archive offer to the successor per law 3.
   Ledger has no separate swap skill; this law IS the mechanic.

## The baton lives in the venture checkout

A session's working directory is part of its identity, with the same standing as the
title. A venture thread whose working directory is not the venture's local checkout
costs the human per-folder permission re-prompts on every thread, a session UI pointing
at the wrong repo, and the venture's CLAUDE.md never loading. Absolute-path workarounds
satisfy "files land in the right repo" while leaving all of that broken. Three duties
(NDLC 2.47.0; field incidents bridge 2026-08-25, DeeperCut 2026-08-13 - four consecutive
projects born in the plugin folder):

- **The jump.** The tool is `mcp__ccd_directory__change_directory` (desktop sessions;
  one human approval click). The venture's first thread calls it the moment the local
  checkout exists - created, cloned, or identified. ledger-setup item 3 owns this moment;
  ledger-discovery owns it when a venture arrives without setup. Never optional, never
  replaced by absolute paths; stated to the human in one line. Tool absent
  (headless/cloud): say so in one line and continue with absolute paths.
- **Chips carry the folder.** Every `spawn_task` passes `cwd` = the venture's local
  checkout, absolute path, validated in the same breath as the title. A chip without
  `cwd` inherits the SPAWNER's folder, so one wrong-folder thread infects its successor
  and every chip that successor spawns - spawning one is a bug of the same standing as
  a prose title. The source: normally the spawning session's own working directory (it
  jumped at setup or discovery). `.ledger/config.md ## Venture` records `local_path` at
  setup as the durable copy; paths are PER-MACHINE, so on a machine where the clone
  lives elsewhere (a second person's laptop), that machine's
  `~/.claude/ledger/registry.md` row is the authority, not the config value.
  Cross-plugin chips - a Build epic handing off into an NDLC product repo - use the
  DESTINATION's convention: the title per NDLC's `references/thread-naming.md`, the
  `cwd` = the product repo's local checkout.
- **Self-heal at claim.** A thread claiming a role that finds its working directory is
  not the venture checkout calls `change_directory` to fix it, one line to the human,
  then proceeds.

## Chip anatomy (the invariant, every spawn)

- `title`: the convention title verbatim, ` *` iff lifecycle baton. Validated (law 1).
- `cwd`: the venture checkout (or the destination repo's, cross-plugin), absolute path.
- `tldr`: the one-sentence imperative phrase the schema asks `title` to be.
- `prompt`: LEAN - the repo and Notion are the state carriers; the successor reads them
  there. It carries only what they cannot say: the role claim ("you are epic 1.2's
  thread"), the successor's own birth title stated as a fact to quote (a thread has no
  other way to read its own title, and needs it to hand off correctly later), the
  predecessor's exact title (law 3), and "the predecessor owns your title - do not set
  one." An in-flight decision that is not yet committed does not go in the prompt; the
  fix is to COMMIT it before spawning. A verbose chip prompt is a smell.
- The launch mode named in **bold** in the footer. Every Ledger thread is
  **Start locally** - Ledger's threads have humans in them; the cloud has no session
  tools and no operator.

## The machinery, condensed

**Sweep on claim.** A thread claiming the venture's lifecycle baton lists the user's
sessions (`list_sessions`) and: strips a stale ` *` from any other thread of this
venture (a crashed thread must not wear it forever); offers to archive any swept thread
that already reached its scripted ending (a button, never automatic); repairs the title
of any thread of THIS venture it can confidently and singularly identify whose title
never landed (cross-session rename works; never guess onto an unrelated thread); and
checks its own FOLDER per the self-heal duty above. The sweep is what makes the star
trustworthy.

**The armed repair pass.** Rule "a sibling repairs a misnamed chip-born thread" only
works if someone is awake when the human clicks the chip, which may be hours later. So a
thread that spawns a handoff chip ARMS a repair pass before its closing message:
remember the exact `title` string passed to `spawn_task` (the deterministic handle);
schedule a bounded wakeup (`ScheduleWakeup`, a handful of checks, then stop and say so);
on each wake, `list_sessions` and look for the successor by that exact title; on a
match, verify the title landed and stop - on a mismatch, rename it cross-session via
`set_session_title` and verify with a re-list. The wake prompt must instruct the woken
turn to end with the next-step footer, restating the click-the-chip instruction if the
successor does not exist yet - that restatement is the load-bearing half: if the
spawning turn's own footer was clipped, the first wake re-delivers it.

**Order at an ending.** Work never follows the footer: chip spawned, repair pass armed,
THEN the one final text-only message ending with the form-4 footer
(`references/next-step.md`). No tool call after the footer. No self-archive offer
(law 3).

## Where chips cannot reach (the form-2 survivors)

A chip lands only in the sidebar of the machine that spawned it. These handoffs stay
paste-ready phrases (`next-step.md` form 2), and are the ONLY ones that do:

- **Another person's machine.** Second-machine onboarding (ledger-setup's O-run), and any
  epic whose owner is not the person in the spawning session - the phrase is addressed
  to that person by name, and their own thread is cold-opened.
- **A human opening a thread cold from a notification** when no session is live. A
  cold-opened thread keeps its auto-generated title (it cannot rename itself, and the
  human must not type one): it says so once, works normally, and a later sibling's
  sweep repairs the sidebar.
- **Headless and cloud sessions** (chip tool absent): fall back to one paste-ready
  line - and never tell the human to name the thread, so its title stays sweepable.

Never send a human to hand-open-and-name a thread when the session running the handoff
can spawn the chip instead.
