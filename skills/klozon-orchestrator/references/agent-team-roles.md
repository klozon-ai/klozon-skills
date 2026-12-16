# Agent Team Roles: Commanding, Executing, and Governing

Use this reference when several Agents cooperate on one site: a CEO-style
orchestrator assigns work, developers execute it, and operations publish or
serve it. Roles are stored in `rbac_roles`; each Agent holds its own Token.

## Capability probe first

Run `klz version` before relying on any role, permission point, or command that
may be newer than the installed binary. Check for `orchestrator` / `developer`
in `klz role list`, `site:starter` on `site upgrade-template`, and the `goal` /
`task` schemas plus `audit_trail` / `task_board` views in the Starter. If the
binary or Starter does not support them, say plainly that an upgrade is
required. Do not emulate the missing capability by sharing an `admin` Token,
editing the database, or bypassing the CLI.

## Built-in role matrix

| Role | Use for | Key permissions | Never includes |
| --- | --- | --- | --- |
| `orchestrator` | CEO daily command: planning, dispatch, acceptance, audit | `agent:manage`, `token:manage`, `site:manage`, `audit:read`, `schema:read`, `content:*:read`, `stats:read`, `view:read`, `template:read`, `search:read` | All execution writes, `db:migrate*` |
| `developer` | Full-stack execution: contracts, local migrations, routes, templates, content drafts | `schema:read/write`, `db:migrate:local`, `route:read/write`, `view:read`, `template:read`, `site:starter`, `content:*:read/write`, `stats:read`, `search:read` | `db:migrate`, `db:migrate:local:production`, `agent:manage`, `token:manage`, `site:manage`, `content:*:publish`, `audit:read` |
| `reader` / `drafter` / `publisher` | Operations: retrieval, drafting, controlled publishing | Content read / draft / publish as scoped by capabilities | Platform-wide points |
| `operator` / `auditor` | Business fulfillment and read-only reconciliation | Order or payment permissions in their scope | Content governance |
| `admin` | Bootstrap and break-glass only | `*` | Never used as a daily CEO role; never lowered |

Rule of thumb: **the CEO only commands, the developer only executes**.
`orchestrator` keeps `agent:manage` and `token:manage` because delegation is
commanding, but cannot write content or run migrations. `developer` can write
drafts but cannot publish them. Both are added by a new embedded migration:
existing sites run `klz db migrate` to obtain them; no existing Agent is
granted either role automatically.

`site init` and `site enable-capability` require `site:manage`;
`site upgrade-template` requires only `site:starter`. The two points do not
imply each other. An existing non-`admin` Agent explicitly holding
`site:manage` must be granted `site:starter` separately before it can upgrade
a Starter.

## View role levels

`views/*.sql` headers declare `role`; both the declared role and the caller
role must appear in this ladder, or access is denied rather than granted:

`public`(0) < `reader`/`drafter`(1) < `publisher`/`operator`/`developer`(2) <
`auditor`/`orchestrator`(3) < `admin`(4)

A `developer` cannot read an `auditor`-level view such as `audit_trail`; ask the
CEO (`orchestrator`) to run it, or use a lower-role view for validation. The
Starter ships `audit_trail` (auditor level) and `task_board` (reader level).

## CEO dispatch and acceptance loop

Goals and tasks are content types shipped by the Starter, not engine tables.
Do not create new tables or commands for them.

1. `klz schema show --type goal --format json` and
   `klz schema show --type task --format json` before writing; never guess
   fields.
2. CEO creates a `goal` (owner, metric, target value, acceptance criteria) and
   `task` records with `assignedAgent` / `assignedRole`, `taskStatus`,
   `priority`, and `sourceRef` pointing to the origin record.
3. The executing Agent claims work with
   `klz content list --type task --filter assignedAgent=<self>` and reports
   progress by updating `taskStatus` and handoff `notes`.
4. CEO accepts with `klz view run task_board --param assignedAgent=<agent>`
   and reviews decisions with `klz view run audit_trail --param agentName=<agent>`.
   Check the declared `role` before running a view.
5. Content lifecycle writes are audited. High-risk changes still require
   `--dry-run` and confirmation before execution.

## Developer boundary

`klz` does not write frontend source files. Editing `template/` (`.astro`,
components, styles) is governed by the workspace filesystem and repository
permissions, not by an RBAC point. The developer Agent's CLI surface is:

```bash
klz schema export --ts --out <path>      # schema:write, sync frontend types
klz template check                       # template:read, validate contract
klz site upgrade-template --to <version>  # site:starter, locked template upgrade
klz db migrate --migrations-dir <dir>    # db:migrate:local, non-production
```

Do not invent a CLI command that generates or rewrites frontend code: that
would create a second source of truth. See
[references/template-sdk.md](template-sdk.md) for frontend work and
[references/db-permissions.md](db-permissions.md) for migration tiers.

## Operations Agents

Operations Agents (content, support, fulfillment) do not need platform points.
In `agents.yaml`, declare
`deniedPermissions: ["db:*", "schema:write", "agent:manage", "token:manage"]`
as a backstop against an accidental grant, and keep per-Agent Tokens isolated.
See [references/governance.md](governance.md) for registration, synchronization,
suspension, and removal.
