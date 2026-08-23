# The next-step footer

Every BDLC skill ends every human-facing turn with a next-step footer: the single
thing the human should do next, as the ABSOLUTE LAST content of the message.
Nothing after it - no sign-off, no "let me know", no trailing context. The reason
is ergonomic and hard-won: BDLC reports carry a lot of intel, and when the one
required action sits at the top or middle of a wall of status, the human starts
inferring extra obligations that do not exist. The last thing they read must be
the one thing they actually need to do.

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

**4. A handoff to a NEW thread - a chip, not a phrase (2.20.0).** When the next step is
"work continues in a new thread," an interactive skill emits a `spawn_task` chip whose
title is the next thread's `{proj} · <role>` name (the chip also sets the ` *` star when
that thread carries the baton - the human never types either). The footer points at the
chip and names the launch mode in bold (thread-naming doctrine is inherited from NDLC's `references/thread-naming.md`; a BDLC copy lands when the first venture needs it):

```
**Next:** click the new **epic 2.1 acceptance** chip below and choose **Start locally**.
```

Scoping's ending is form 4 since 2.46.0: full Phase scoping, discovery, and solo kick off
their first epic themselves and end pointing at the **epic N.1 home** (or **solo slug**)
chip. Form 2 with `kick off epic 1` / `ready` in the fence appears at that ending ONLY
when the infra-check gate blocked the epic or `auto_kickoff: off` is set in
`.bdlc/config.md`.

Form 2 (a phrase to paste into a thread you open by hand) is now ONLY for where a chip
cannot reach: a cloud routine's Linear/PR comment, and a human opening a thread cold from
a notification when no session is live. Never send a human to hand-open-and-name a thread
when the skill running the handoff can spawn the chip instead.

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
   checklist's BDLC GATE block, escalation option lists): those are
   machine-readable or PR-facing artifacts. The footer is ADDITIONAL - the
   in-session message that delivers such a block still ends with the footer,
   restating the human step in footer form.
7. **Stay in your remit.** A helper skill's footer names only actions within
   its own remit; it never relays another thread's next step, because the
   owning thread's instructions are the correct ones and a second voice
   confuses the developer.
