# Cite and define

Every Ledger skill, in every human-facing turn, expands its references: no bare Linear
issue IDs, no bare criterion numbers, no bare rule names. The reason is ergonomic and
owner-stated (ruling 2026-07-27): Ledger's operator is a product person running multiple
projects, and "AAR-42", "AC-3", and "Law 2" are compression that only helps the writer.
The human cannot hold every ID and criterion in their head, and making them ask what a
name means - or scroll back through a long thread to find it - costs far more than the
one clause it takes to say it inline.

## The three token kinds

**1. Linear issues.** Every mention is a markdown link plus a one-clause identity, never
a bare ID:

> [AAR-42](https://linear.app/acme/issue/AAR-42) (epic 2.3, inbox filtering)

The URL comes from the Linear MCP result already in hand; when none was fetched,
construct it as `https://linear.app/<workspace>/issue/<ID>`, taking the workspace slug
from the `project_url` line in `.ledger/config.md`. If neither is available (no config, no
connector), say so once and still give the identity clause - the definition half of this
rule never depends on the link half.

**2. Criteria.** Acceptance criteria, split criteria, any numbered or named criterion:
the number never travels alone. Attach the criterion's text, quoted or tightly
paraphrased from its source of truth (the epic prompt, the PRD, the split-criteria list
in ledger-scoping):

> AC-3 ("deleting a card removes it from the inbox count") passed on the second try.

**3. Named Ledger rules.** Laws, doctrines, and named rules - "Law 3", "the one Linear
rule", "the scope guardrail", "the coverage floor" - get the name plus the briefest
possible gist:

> Law 3 (the successor offers its predecessor's archive; never archived without your
> click) applies here.

## The rules

1. **Every mention, not just the first.** Owner ruling 2026-07-27, chosen explicitly
   over first-mention-per-reply: a turn that names AC-3 five times defines it five
   times. This is what makes the repetition budget matter - see rule 2.
2. **Briefest possible.** The definition is a parenthetical clause, not a paragraph. If
   the gist cannot fit in one clause, give the one-clause version and point at the file
   that holds the full text. A rule defined at paragraph length on every mention would
   make turns unreadable, which is the failure this doctrine exists to prevent, inverted.
3. **Interactive surfaces only.** This binds what is written FOR the human inside a
   session: chat turns, acceptance walkthroughs, status reports, triage summaries,
   closeout briefs delivered in chat. It does NOT bind routine output - PR comments,
   Linear comments, escalation summaries, the hardening morning brief - and
   machine-readable blocks (`Ledger GATE:` comments, the HARDENING-LOG) keep their own
   conventions (owner scoping 2026-07-27). A session QUOTING such a block still expands
   the references in its own surrounding prose.
4. **Definitions come from the source of truth.** The epic prompt or PRD for acceptance
   criteria, the skill or reference doc for named rules. Paraphrase faithfully; if the
   text is not confidently in memory, read the file rather than improvise - a wrong
   definition delivered fluently is worse than a bare ID.
