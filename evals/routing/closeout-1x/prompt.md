---
name: closeout-1x
tags: [routing, closeout, 1x]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

Phase 0 is done. Wrap it up and run the go/no-go.
