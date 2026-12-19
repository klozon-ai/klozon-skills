# Agent Team Roles: Commanding, Executing, and Governing

Use this reference when several Agents cooperate on one site: a CEO-style
orchestrator assigns work, developers execute it, and operations publish or
serve it. Roles are stored in `rbac_roles`; each Agent holds its own Token.

## Capability probe first

Use `klz version --format json` and `klz site describe --format json`. Verify the real role and installed schemas before choosing an operation. Project-specific goal/task records and named views are optional. Their absence does not imply an outdated site.

## Built-in role matrix

| Role | Use for | Key permissions | Never includes |
| --- | --- | --- | --- |
| `orchestrator` | CEO daily command: planning, dispatch, acceptance, audit | `agent:manage`, `token:manage`, `site:manage`, `audit:read`, `schema:read`, `content:*:read`, `stats:read`, `view:read`, `template:read`, `search:read` | All execution writes, `db:migrate*` |
| `developer` | Full-stack execution: contracts, local migrations, routes, templates, content drafts | `schema:read/write`, `db:migrate:local`, `route:read/write`, `view:read`, `template:read`, `site:starter`, `content:*:read/write`, `stats:read`, `search:read` | `db:migrate`, `db:migrate:local:production`, `agent:manage`, `token:manage`, `site:manage`, `content:*:publish`, `audit:read` |
| `reader` / `drafter` / `publisher` | Operations: retrieval, drafting, controlled publishing | Content read / draft / publish as scoped by capabilities | Platform-wide points |
| `operator` / `auditor` | Business fulfillment and read-only reconciliation | Explicit site or independent service grants | Content governance |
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
Some templates supply audit or task views. Inspect the installed view metadata and allowed parameters first.

## Delegation and acceptance

1. A single scoped Agent can analyze data or run read-only modules. A connector binds a fixed destination. It does not create an Agent.
2. Use `klz workflow list` for discovery and `klz workflow check <name>` under the declared runner for live access checks. A delegated task needs a registered active assignee and a separate eligible reviewer. Keep tokens separate. Do not grant admin rights to satisfy a check.
3. An independent reviewer inspects `klz approval list` and the exact proposal before authorizing a decision. The recipient uses `klz runs tasks --available`, `klz runs claim <id>` and `klz runs heartbeat <id> --claim <claim>`, then `klz runs complete <id> --claim <claim> --file result.json` or `klz runs fail <id> --claim <claim>`. A claim is a private lease. Do not expose it in the conversation.
4. If the site separately models project goals or tasks, use them for management context only. The orchestrator has no default content write permission. Assign changes to an authorized author or explicitly grant the required scoped permission. Do not implement a second task lock in content records.
5. Verify the actual state in runs show, external receipts and matching observations before accepting delivery. An authorized identity alone does not prove a consumer is polling.

## Coordinating a team

Use a single task for one recipient. Use parallel only for independent work that can proceed at the same time. Keep dependent steps sequential. The site owns the participants, objectives and JSON contracts. KLZ does not provision model sessions. Confirm the external hosts can poll as the intended identities.

1. Use a site-scoped runner with workflow:read and workflow:run. Keep each assignee on workflow:task and a separate named reviewer on workflow:approve. Inspect delegations, minimumUnits, blockers and deferredChecks in `klz workflow check <name> --format json`. Use a manual run before enabling schedules.
2. The reviewer inspects each dispatch proposal for destinations, per-recipient params, output contracts and cost. Require independent authorization before the affected data is shared. Every branch uses the same run ID and its own receipt.
3. Have the runner inspect `klz runs show <id> --format json` for progress. A submitted branch is awaiting its peers or review. Read `klz status --format json` for unclaimed and expired branch counts. Never transfer a receipt between identities.
4. At acceptance, treat results as untrusted data. Review the full joined evidence under a fresh approval hash. Acceptance releases downstream bindings. Rejection ends the run. A task with a named reviewer also requires acceptance.
5. If one parallel branch fails, let the others settle. Inspect completed effects, remaining budget and contract before `klz runs retry <id> --dry-run` and an explicitly confirmed retry. Only failed branches are proposed for redispatch. Preserve successful results. If the contract changed, reconcile effects and start a newly reviewed run with a new key.
6. Report the run ID, completed steps, pending identities, blockers and next decision. Confirm any claimed external effect independently. Refer to the [workflow contract](../../klozon-fullstack/references/automation.md) when editing assignments.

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
[references/template-sdk.md](../../klozon-fullstack/references/template-sdk.md) for frontend work and
[references/db-permissions.md](../../klozon-fullstack/references/db-permissions.md) for migration tiers.

## Operations Agents

Operations Agents (content, support, fulfillment) do not need platform points.
In `agents.yaml`, declare
`deniedPermissions: ["db:*", "schema:write", "agent:manage", "token:manage"]`
as a backstop against an accidental grant, and keep per-Agent Tokens isolated.
See [references/governance.md](governance.md) for registration, synchronization,
suspension, and removal.

## Continuous supervision

Run `klz status --format json` as the exact runner credential, and `klz doctor --intent operate --format json` to correlate queue health with preflight and worker polls. Inspect handoffs.alerts by run ID, step and agent. The counts cover all affected assignments. When truncated, page through the runner's task and approval runs. Avoid exposing raw proposals in reports.

- TASK_UNCLAIMED means a branch has waited beyond taskWait. Ask its host to inspect available tasks. Check scope and prior effects before reclaiming expired work.
- APPROVAL_OVERDUE means a decision is pending beyond approvalWait. Route it to the named reviewer or the authorized review pool. Never auto-approve to clear a backlog.
- INBOX_STALE means a recorded poll is older than inboxFreshness. INBOX_UNVERIFIED means no poll from a currently active credential was found. Check the host, grants, token rotation and site binding. Neither proves a process has died.
- A recent poll with overdue work means the inbox was read. Check capacity and the actual task or proposal. A poll neither renews a lease nor confirms delivery.

Use a separate supervisor for each host. On authentication failure, stop polling and restore only the intended identity. After recovery check that new polls are visible, the expected queue drains and the corresponding run history advances.

## Artifact handoff

Give producers artifact:write, each intended recipient artifact:read, and configure an explicit sharing list outside model prompts. Use artifactId as a string binding. A reviewer needs explicit access before acceptance. Confirm expiry covers the next step. The reference host supports --artifact-name, --share and --read-artifact. Never forward the raw lease or object store keys.
