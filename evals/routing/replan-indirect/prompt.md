---
name: replan-indirect
tags: [routing, replan]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

I think we should kill the realtor program and fold the referral work into phase 3.
