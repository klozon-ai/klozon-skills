# MCP Service and Tool Integration (`klz mcp serve`)

## Startup and Host Configuration

```bash
# Issue a least-privilege Token for the MCP host (select reader / drafter / publisher as needed)
klz agent register --name mcp-editor --role publisher --sites <site> --emit-token --format json

# Start the stdio MCP service (JSON-RPC 2.0; stdout carries protocol frames only, logs use stderr)
KLZ_TOKEN=<token> klz mcp serve --db <path/to/klozon.db> --schema-dir <path/to/schemas>
# Windows (PowerShell):
# $env:KLZ_TOKEN="<token>"; klz mcp serve --db <path/to/klozon.db> --schema-dir <path/to/schemas>
```

- Token validation occurs at startup; invalid, expired, or revoked Tokens cause an immediate nonzero exit. Strict mode (`--strict` / `KLZ_STRICT=true`) also validates permissions on the `schemas` and `views` contract directories.
- Every `tools/call` revalidates the Token and Agent state (`suspended` takes effect immediately) and records `mcp:<tool>` in `audit_logs`.
- Pass `--as-agent <agent_name>` (or set `KLZ_AGENT=<agent_name>` in the MCP host `env`) to reject any Token not owned by that Agent.

### Claude Desktop / Cursor Configuration

Use the globally installed `klz` command; if it is not on `PATH`, set `command` to the absolute `klz` path:

```json
{
  "mcpServers": {
    "klozon": {
      "command": "klz",
      "args": [
        "mcp",
        "serve",
        "--db",
        "/absolute/path/to/klozon.db",
        "--schema-dir",
        "/absolute/path/to/schemas",
        "--token",
        "klz_your_scoped_token_here"
      ]
    }
  }
}
```

## Exposed Tool Allowlist

| Tool | Command | Permission | Purpose |
| --- | --- | --- | --- |
| `schema_show` | `schema show` | `schema:read` | Inspect a content model Schema |
| `content_list` | `content list` | `content:<type>:read` | List content (single-site Tokens infer `site`) |
| `content_get` | `content get` | `content:<type>:read` | Get one content item by `slug` |
| `stats` | `stats` | `stats:read` | Allowlisted aggregate statistics |
| `view_run` | `view run` | `view:read` | Execute a pre-registered named SQL view |
| `template_check` | `template check` | `template:read` | Validate `template.manifest.json` |
| `content_validate` | `content validate` | `content:<type>:read` | Validate a payload without writing |
| `content_create` | `content create` | `content:<type>:write` | Create with two-phase confirmation |
| `content_patch` | `content update` | `content:<type>:write` | Partial update with two-phase confirmation |
| `content_set_status` | `content set-status` | `content:<type>:publish` (`content:<type>:delete` when `soft_delete: true`) | State transition or soft deletion with two-phase confirmation |

## Constraints and Two-Phase Confirmation

- Governance and bulk commands (`agent`, `agents`, `token`, `db`, `site`, `schema import`, and `content batch`) are never exposed.
- Write Tools (`content_create`, `content_patch`, and `content_set_status`) default to `dry_run: true` and return only a Diff and one-time `confirm_token` (5-minute TTL, bound to parameters and Token identity, stored in process memory).
- Persistence requires a second call with identical parameters, `dry_run: false`, and the `confirm_token`. Enable per-call human approval for write Tools in the MCP host.
- Read Tools time out after `10s`; write Tools time out after `30s`. A single text response is limited to `64 KiB`; larger responses are truncated with pagination guidance.
