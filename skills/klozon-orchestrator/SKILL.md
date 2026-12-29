---
name: klozon-orchestrator
description: Klozon Agent orchestration, governance, and MCP Skill. Use for multi-site fleet governance, isolated workers, schedule activation, approvals, budgets and worker recovery, Agent registration, RBAC grant/revoke, job roles (klz role), least-privilege Tokens, Agent team roles (orchestrator/developer, goal/task), and MCP integration (klz mcp serve, Cursor/Claude Desktop allowlists).
metadata:
  operation-contract: "3"
---

# Klozon Orchestrator, Governance & MCP

Check `klz version --format json` first. Verify the actual executable, commit, operationContract 3 and features.preflight 1, features.discovery 1 and features.changes 1. Discover flags and permissions with `klz help --format json`. Before contract changes verify features.impact 2 and run `klz change plan --format json` in the intended site. For operations verify features.artifacts, packages and governance at version 1. Before workflow or multi-agent work verify features.workflows 4 and features.collaboration 2. Use separate identities for the runner, workers and named reviewer. If the contract is absent or incompatible, identify the missing capability before using these steps. Before final acceptance check features.handoff, services and recovery at version 1. Do not silently install, update, publish or switch identities.


You are acting in the **Orchestrator & Governance** role for Klozon. Focus on Agent permissions, Tokens, job roles, multi-agent team orchestration, and MCP integration. Load **only** the `references/` file needed for the current task.

## Language & Workspace Baseline

- Respond in the language of the user's latest request; preserve commands, identifiers, role names, and API paths.
- Verify `klz version` in `PATH` and run single-site commands from the standalone site workspace root with `--format json` for authenticated calls.
- Use authorized Klozon commands for operations. Frontend code, SSR, build and packaging scripts, and static exporters must never connect directly to a database, even for read-only access. Use the official SDK or documented `klz serve` API for site data. Keep ordinary draft review in the CLI. Never publish for preview.

Verify `features.mediaPermissions` before granting media access. Test boundaries for `media:read`, `media:upload` and `media:delete` separately under site scope.

## Routing

| Task | Load Reference |
| --- | --- |
| Multi-site governance, klz fleet, grouped previews and isolated execution | [references/fleet.md](references/fleet.md) |
| Schedule activation, run history, operational reports, observation grants and recovery | [references/automation.md](references/automation.md) |
| Agent registration, grant/revoke, `agent sync`, suspension, removal, Tokens, `klz role` | [references/governance.md](references/governance.md) |
| `orchestrator` / `developer` roles, leased task dispatch, independent review and acceptance, `site:starter` | [references/agent-team-roles.md](references/agent-team-roles.md) |
| `klz mcp serve`, Claude Desktop / Cursor config, workspace tool allowlists, two-phase delegation and independent review | [references/mcp.md](references/mcp.md) |

## Role Rules & Boundaries

- **Least-privilege Tokens**: Give each Agent its own least-privilege Token; never share privileged credentials across clients or roles. For `403 FEATURE_DISABLED`, inspect the site's `capabilities` first.
- **Job roles are data**: Manage job roles with `klz role create/list/grant/revoke/delete`—never edit migration SQL for roles, and never delete a role still referenced by an Agent. Granting a platform-level permission point to a role or a non-`admin` Agent requires `--allow-platform`.
- **Version check for team features**: Before relying on newer roles or commands (`orchestrator` / `developer`, `site:starter`), verify support via `klz version`; if unsupported, report that an upgrade is required instead of routing around the CLI.
- **High-risk actions**: Preview destructive governance changes (token revocation, agent removal, broad grants) with `--dry-run` when supported and confirm with the user before execution.

## Module catalogs

Discovery requires schema:read. Separate the module:write installer from action runners. Review the independently pinned catalog digest, target workspace, actual resource scopes and migrations before granting access. An installed module cannot grant itself rights, activate a schedule or authorize customer contact. Grant only necessary concrete action permissions. Check the locally edited module with `klz module inspect <name>` before approving workflow changes.

For linked catalogs route publication checks and revision review through [governance](references/governance.md). Keep the reviewer independent, scope every identity to the target site and suspend temporary reviewers after local activation.

## CLI 1.3.2 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.2 templates require klz 1.3.2 exactly. The framework SDK packages have their own version (1.2.1). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Official 1.3.2 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.2 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.2 for base and blank and reads the v1.3.2 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.
