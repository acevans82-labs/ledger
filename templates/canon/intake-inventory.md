# Intake inventory: {{venture_name}}

<!-- docs/intake/inventory.md. Written by ledger-intake. What existed before Ledger and where
it went. Sources: the folders, docs, spreadsheets, CRM exports, and notes the operator
points at (config `drive`, local paths, pasted text). Each item is classified, then
kept / merged / archived, and the interview is PRE-ANSWERED from it so discovery asks
the operator to confirm rather than answer cold. Mirrored to the Notion Intake database. -->

- Run: {{date}} by {{skill}} with {{operator}} | Route: {{existing-business | takeover | ...}}
- Sources scanned: {{n}} | Items: {{n}} | Kept {{n}} | Merged {{n}} | Archived {{n}}

## Sources

| Source | Location | Type | Items | Access |
|---|---|---|---|---|
| {{e.g. "Harbor Lane planning" folder}} | {{drive folder id / path}} | {{folder}} | {{n}} | {{drive connector | pasted}} |

## Items

| # | Item | Found at | Classified as | Decision | Landed at | Pre-answers |
|---|---|---|---|---|---|---|
| 1 | {{e.g. pricing sheet}} | {{path}} | {{offer / economics}} | {{keep | merge | archive}} | {{docs/canon/offer.md "Price" | docs/intake/archive/...}} | {{checklist section 4, price = $...}} |
| 2 | {{e.g. contractor contact list}} | {{...}} | {{market: referrers}} | merge | {{Notion Partners rows}} | {{section 3, referrers}} |
| 3 | {{e.g. old business plan}} | {{...}} | {{multiple}} | merge | {{split across canon}} | {{sections 1, 2, 5}} |

<!-- Classification targets: one of the canon docs, a governance doc, Partners/People,
a procedure (operations.md), or "unrelated". Archive = kept in place, linked, not
imported. Nothing is deleted by intake. -->

## Pre-answers for the interview

<!-- One line per checklist section; the interview shows these to the operator as
"here is what your documents say - confirm or correct." -->

| Checklist section | Pre-answer | From item | Confidence |
|---|---|---|---|
| 1 Venture | {{...}} | {{#}} | {{high | medium | low}} |
| 4 Offer | {{...}} | {{#}} | {{...}} |
| 5 Economics | {{...}} | {{#}} | {{...}} |

## Conflicts found

<!-- Two documents disagreeing. Recorded, never resolved by the agent. -->

- {{item #a says X; item #b says Y}} -> operator to confirm in interview; interim: A-{{nn}}

## Assumptions seeded

- A-{{nn}} - {{claim from a document with no stated basis}}

## Not imported (and why)

- {{item}} - {{unrelated | duplicate of # | operator declined}}
