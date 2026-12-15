# The venture repo's `.gitignore`

The paste-ready `.gitignore` that ledger-setup writes to the venture repo's root (item 4,
the docs scaffold). It exists for one reason: iCloud Desktop and Documents sync, and
every other file-syncing tool, drops duplicate files into a checkout (` 2.md`, ` 2/`,
`(conflicted copy)`), and a skill that stages by pattern would commit them. The
patterns below make that impossible even when a human runs `git add -A`. Doctrine:
`references/sync-discipline.md`, "The iCloud guard".

If a `.gitignore` already exists, ledger-setup appends the block below (append, never
overwrite) when any of its three patterns is missing.

```
# Ledger: sync-tool duplicates are never venture content (references/sync-discipline.md)
* 2.*
* 2/
*conflicted copy*

# OS noise
.DS_Store
```
