---
name: migrate-indirect
tags: [routing, migrate, 1x]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

We are still on the old BDLC layout. Move us onto the new one.
