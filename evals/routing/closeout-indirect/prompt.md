---
name: closeout-indirect
tags: [routing, closeout]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

Every epic in phase 2 is accepted or parked now. Are we through the gate?
