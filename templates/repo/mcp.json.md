# The repo bridge: `.mcp.json` for a shared venture repo

The paste-ready `.mcp.json` that ledger-setup writes to the venture repo's root when
`.ledger/config.md` says `notion_mode: bridge`. It declares the venture workspace's MCP
server so any Claude Code session opened in this repo reaches the venture's own Notion
workspace, keyed by the internal integration token in each person's local environment.
Doctrine: `references/information-architecture.md`.

Replace `NOTION_TOKEN_HARBOR_LANE` with the venture's `integration_env_var` from
`.ledger/config.md`. Everything else is literal.

```json
{
  "mcpServers": {
    "notion-venture": {
      "command": "npx",
      "args": ["-y", "@notionhq/notion-mcp-server"],
      "env": {
        "NOTION_TOKEN": "${NOTION_TOKEN_HARBOR_LANE}"
      }
    }
  }
}
```

## The rules

1. **The token never enters the repo.** `.mcp.json` contains only the env var NAME. The
   token itself (the robot key minted in the venture workspace's integration settings)
   lives in each person's shell env or `~/.claude` env config. One line per person, on
   their own machine:

   ```
   export NOTION_TOKEN_HARBOR_LANE=ntn_xxxxxxxxxxxx
   ```

   The workspace owner shares the token via a password manager or in person, never
   through chat, the repo, or Notion.

2. **Verify the invocation at setup time.** `npx -y @notionhq/notion-mcp-server` with
   `NOTION_TOKEN` in env is the shape of Notion's official open-source MCP server as of
   this template's writing; ledger-setup checks Notion's current docs for the exact package
   name, env var, and any required flags before writing the file, and writes what the
   docs say.

3. **One bridge per venture repo.** The server name stays `notion-venture` so skills can
   address it uniformly; the env var name is per-venture so two ventures' tokens never
   collide in one person's environment.

4. **A restart makes it real.** Claude Code reads `.mcp.json` at session start. After
   writing the file or setting the env var, start a new session in the repo and probe
   (search for the Ledger page) before declaring the bridge up.
