# The next-step footer

Every Ledger skill ends every human-facing turn with a next-step footer: the single
thing the human should do next, as the ABSOLUTE LAST content of the message.
Nothing after it - no sign-off, no "let me know", no trailing context. The reason
is ergonomic and hard-won: Ledger reports carry a lot of intel, and when the one
required action sits at the top or middle of a wall of status, the human starts
inferring extra obligations that do not exist. The last thing they read must be
the one thing they actually need to do.

## The Ledger leads (2.0.7)

During onboarding, migration and setup, the next step is never a phrase for the person to
type: it is the next step of `references/journey.md`, offered as buttons (**Start now**,
**Later**, the recommended one first). A phrase in a fence is for a step that must happen
somewhere else (another machine, another person, a later time). "Next: nothing" is only
correct once every journey step is done for this person.

## The three forms

**1. An action performed here (or anywhere that is not "say a phrase"):**

```
**Next:** click Merge on PR #42 when CI goes green.
```

**2. An action that is a phrase to say to Claude (this thread or a new one).**
One lead-in line stating where and when, then the exact phrase ALONE in a fenced
code block so it is one-click copyable. The fence is the last element:

```
**Next:** when the Linear ping arrives, open one NEW thread and paste:

    triage AAR-21
```

(In real output use a ``` fence, not indentation. The fence contains ONLY the
phrase - no quotes, no punctuation, no explanation inside it.)

**3. Nothing to do.** Say so explicitly, plus one clause naming what will ping
them and roughly when, so "nothing" is load-bearing rather than vague:

```
**Next: nothing** - the loop pings Linear when epic 2.3 needs a human, typically
within the hour.
```

**4. A handoff to a NEW thread - a chip, not a phrase (0.10.0).** When the next step is
"work continues in a new thread," an interactive skill emits a `spawn_task` chip whose
title is the next thread's `{venture} · <role>` name, whose `cwd` is the venture's local
checkout, and whose title carries the ` *` star when that thread rides the lifecycle
baton - the human never types any of it. Doctrine, title table, and chip anatomy:
`references/thread-naming.md` (this repo). The footer points at the chip and names the
launch mode in bold:

```
**Next:** click the new **totalrecall · discovery** chip below and choose **Start locally**.
```

Ledger's form-4 endings (0.10.0): ledger-setup's bridge handoff (the `{venture} · setup
finish` chip - the finishing run MUST be a new session because `.mcp.json` loads at
session start); setup's finishing (the intake or discovery chip); intake into discovery;
closeout into the next phase's scoping; scoping's and discovery's kickoff (one unstarred
`{venture} · epic {N}.{M}` chip per epic starting now whose owner is the person in the
session); and a Build epic's handoff into its NDLC product repo (the chip wears the
DESTINATION's convention title and cwd, per `references/ndlc-integration.md`).

Form 2 (a phrase to paste into a thread you open by hand) is ONLY for where a chip
cannot reach: another person's machine (a chip lands only in the sidebar of the machine
that spawned it - second-machine onboarding, an epic whose owner is not present), a
human opening a thread cold from a notification when no session is live, and headless or
cloud sessions with no chip tool. Never send a human to hand-open-and-name a thread when
the skill running the handoff can spawn the chip instead.

An approval, vote, ruling, or confirmation owed by a person who is not in the session is never a form-2 footer (0.12.0): it is a gate task in Notion (ledger-inbox's create-gate helper), and the footer is form 3, naming the gate and who owes it; the watchdog and the person's own `waiting on you` line carry it from there.

## The rules

1. **Exactly one action.** If several things could plausibly be done, the skill
   picks the doctrinally-next one and puts it in the footer. Alternatives,
   optional chores, and "whenever you feel like it" items live ABOVE the footer,
   never in it. A footer with "and"/"or" in the action clause is wrong.
2. **Last means last.** The footer (and its fence, in form 2) is the final
   content of the message. Anything worth saying after it belongs before it.
3. **However obvious.** "Next: say commit when you are satisfied" is correct
   even when it feels redundant. Obviousness is the point.
4. **Button turns are exempt.** A turn that ends by presenting clickable options
   (AskUserQuestion) needs no footer - the buttons ARE the next step. Every
   other turn that ends a report, a work chunk, a brief, or a handoff gets one.
5. **Copy-paste means copy-paste.** Any next step the human will type or say to
   Claude goes in a fence (form 2), even a single word like `commit` or `go`.
   Never make the human retype a phrase that appears in prose.
6. **Structured blocks keep their own conventions** (the hardening brief's
   `NEXT STEP (human):` line inside the HARDENING-LOG, the acceptance
   checklist's Ledger GATE block, escalation option lists): those are
   machine-readable or PR-facing artifacts. The footer is ADDITIONAL - the
   in-session message that delivers such a block still ends with the footer,
   restating the human step in footer form.
7. **Stay in your remit.** A helper skill's footer names only actions within
   its own remit; it never relays another thread's next step, because the
   owning thread's instructions are the correct ones and a second voice
   confuses the developer.
