---
name: bdlc-inbox
description: Old name for ledger-inbox, kept for the 2.0 release only and removed in 2.1. Typed by hand only; never chosen on its own.
disable-model-invocation: true
---

# bdlc-inbox (alias)

BDLC is now the Ledger. This name is an alias for one release.

Do exactly what the `ledger-inbox` skill says, with the same arguments the user gave here. Before you start, tell the user in one line: "bdlc-inbox is now ledger-inbox; the old name goes away in 2.1."

If this venture still has `.bdlc/config.md` and no `.ledger/config.md`, also offer the migration once: "This venture is still on the 1.x layout. Say `migrate to the ledger` when you are ready (ledger-migrate); nothing changes until you do."
