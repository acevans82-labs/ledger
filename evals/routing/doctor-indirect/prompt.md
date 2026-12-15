---
name: doctor-indirect
tags: [routing, doctor]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

Notion looks out of sync with the repo and something feels stuck. Can you check the venture?
