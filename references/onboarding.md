# Onboarding: the 2.0 choices

Asked by ledger-setup on a new 2.0 venture (item 0b) and by ledger-migrate on a 1.x
venture. Plan decisions 16, 21, 23, amendments 33, 39. Answers land in `.ledger/config.md`,
`## Ledger 2.0`; vault answers land only on the person's machine.

## Solo asks nothing

If config `## People` has exactly one operator, choices 1 to 7 and 9 take their defaults
in one line: "Solo venture: using the defaults (helpers, Notion, Granola if connected, no
CRM, no vaults). Say `change my ledger setup` any time." Choice 8 (the convene day) is
still asked with a proposed day, because the Ledger proposes the rhythm
(`references/journey.md`, J9; 2.0.7). Mentor and investor seats on other people do not
change this (amendment 33).

## The choices, in order (multi-operator)

One question per turn, with buttons. Defaults first and marked.

| # | Question | Options (default first) | Writes |
|---|---|---|---|
| 1 | What should we call the agents that keep the plan honest? | helpers; agents; keepers; your own word | `helper_word` |
| 2 | Where does the plan live? | Notion; ClickUp (listed, not built: we will use Notion until it is) | `state_store` |
| 3 | Which Notion workspace holds the Ledger? | the person's own; someone else's (name it) | `workspace`; someone else's sets `notion_mode: hosted-bridge` (`references/information-architecture.md`, "The hosted bridge") |
| 4 | What records your meetings? | Granola (if connected); Avoma (listed, not built); both; none | `recorder` |
| 5 | Where do accounts and deals live? | Attio (if connected); a CRM in the Ledger's Notion; none; Salesforce or other (listed, not built) | `crm` |
| 6 | Which Claude surfaces do you use? | detected: Claude Chat, Claude Code, Duet, shown in that order; the person confirms | `surfaces` |
| 7 | Whose cloud account runs the venture helpers? | the person running setup; another operator (name) | `host_account` |
| 8 | When do you convene to replan? | weekly, pick a day; every two weeks | `convene` |
| 9 | Which vaults do you want to start with? | none; one or more, each with its members | nothing in the venture; ledger-vault creates each (below) |

**Detecting surfaces (question 6).** Claude Code is present because this skill is running.
Claude Chat: the person says yes. Duet: present if the person's setup has a Duet
connector or skill; otherwise ask. Never install anything to satisfy this question.

**Listed, not built.** Choosing ClickUp, Avoma, Salesforce or other records the choice in
a comment beside the knob, sets the built default, and says one sentence: "Listed, not
built yet; the Ledger keeps a seam for it (`references/contracts.md`)."

## Vaults at onboarding (question 9)

For each vault the person names: run ledger-vault "Create a vault" on this person's
machine, owned by this person. Each member's GitHub username is asked then; a missing one
is a to-do in the final report, never a guess. Nothing about the vault is written to the
venture (amendment 39): not the config, not the setup log, not the final report that is
committed. The final report printed to the person (not committed) lists the vaults made.

Anyone can add a vault later with "create a vault".

## The first convene

When onboarding finishes on a multi-operator venture, setup creates one gate row per
operator: "Attend the first convene: fill the DCI table", Phrase `convene the ledger`.
The DCI table stays at its default tier rows until that convene runs (`references/dci.md`,
"The convene script").

## Each other person

Every other operator runs the onboarding phrase on their own machine
(`ledger-setup`, "Onboarding another person (second machine)"). On a 2.0 venture that
path also asks this person questions 6 and 9 (their surfaces, their vaults) and turns on
their personal helpers (`skills/ledger-helpers`, "Turning helpers on").
