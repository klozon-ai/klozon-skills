# MCP Service and Tool Integration (`klz mcp serve`)

## Workspace MCP operations

Start in a site directory or use `--dir /absolute/site` from the host. Supply a dedicated Agent token in the host process environment using `KLZ_TOKEN`. Workspace .env bootstrap credentials are ignored by MCP. Never put access tokens in repository files or tool arguments. Bind each command to an expected identity using `--as-agent`.

```sh
klz mcp serve --dir /absolute/site --as-agent runner --tools module_list,module_inspect,module_run,workflow_list,workflow_run,status,runs_list,runs_show,runs_budget
klz mcp serve --dir /absolute/site --as-agent reviewer --tools approval_list,approval_approve,approval_reject
klz mcp serve --dir /absolute/site --as-agent helper --tools runs_tasks,runs_claim,runs_heartbeat,runs_complete,runs_fail
```

Use three separate host processes and credentials. A comma-separated allowlist restricts both discovery and calls. Unknown, duplicate or unavailable names fail at startup. Without a workspace only the base tools are registered. In a workspace the following additional tools are selected by startup site scope and permissions. Restart to discover newly granted groups. Each call rechecks the current token. A visible tool grants no additional rights.

| Tools | Authorization and input |
| --- | --- |
| module_list, module_inspect | schema:read. Inspect by name before running |
| module_run | action is module.action, params is an object. Actual module and resource permissions apply at execution |
| workflow_list, schedule_list, runs_budget | workflow:read. The inputs array lists referenced input keys. Inspect inputSchema before sending typed inputs. Undeclared keys are rejected |
| workflow_check | workflow:read. Verify one declared workflow under its runner before enqueueing. Inspect blockers and deferredChecks. |
| workflow_run | workflow:run. Supply name, stable key and optional params. Repeat a key only for the same occurrence. A separate worker processes the queue |
| runs_list, runs_show, status | workflow:run. Filter by phase or ready, inspect by id, monitor the queue |
| runs_history, runs_report, runs_metrics | workflow:observe. Pass id to history, run to report or metrics. Use summary=true for grouped series. |
| runs_record | workflow:measure. Submit id, metric, unit, value, key, at. Use the returned data.digest and confirm_token for the second call after review. |
| runs_tasks, runs_claim, runs_heartbeat, runs_complete, runs_fail | workflow:task. Assigned identity only. Filter tasks with available. Claim with id. Subsequent operations require id and claim. Complete with inline data matching the declared output |
| approval_list, approval_approve, approval_reject | workflow:approve. An independent reviewer uses the proposal id and approval hash |

Lists of runs, tasks and decisions accept limit and offset. Module inputs accept typed JSON. Workflow parameters use the same string encoding as `klz workflow run -p`. Non-string values are JSON encoded. Keep credentials outside parameters and outputs. No tool installs code, enables schedules, runs a worker, transfers ownership, grants privileges or calls arbitrary URLs.

### Example handoff

1. Call `module_inspect` with `{"name":"local-tools"}`, then `module_run` with `{"action":"local-tools.echo","params":{"value":"hello"}}`. A read returns data.output immediately. No confirmation is needed when no token was issued.
2. For a workflow use `{"name":"sample","key":"trial-1","params":{"text":"hello"}}` with workflow_run. Inspect the proposed steps, scope, input and cost. After approval repeat the same request with dry_run=false, confirm_token from the top level and digest from data.digest. Never generate these values yourself. Check the returned run id with runs_show.
3. Start the authorized CLI worker separately. Approval decisions require the proposal hash in the approval field on both calls. The second call also needs dry_run=false and confirm_token. A reviewer must inspect the actual destination and payload. A preview does not deliver a request.
4. The delegate calls runs_tasks and previews runs_claim with the run id. The confirmed call returns the private claim, input, output schema and expiry. Renew before expiry. Submit inline JSON as data with runs_complete or use runs_fail. Keep the receipt private. A heartbeat changes the revision and invalidates earlier completion previews.

Module draft creation, workflow enqueueing and task operations use the same digest plus one-time confirmation procedure as workflow_run. Submit the exact original arguments, including data, in the second request. Changes to reviewed contracts or leases invalidate stale confirmations. Oversized previews cannot issue usable confirmations. If a response is lost, inspect state before retrying. Reconnects invalidate process-local confirmations. Confirmations guard parameter integrity and replay. Host approval and independent review remain separate controls.

Check the installed binary with `klz version` and `klz mcp serve --help` before configuring a host.

## Base Tool Allowlist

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

## Parallel work

Use one host per identity. In workflow_check inspect delegations before enqueue. Branches share the run ID. Each host claims independently and receives only its bound input. A sibling heartbeat does not invalidate another branch preview. Check progress with runs_show as the runner. The named reviewer reads approval_list twice, for dispatch and acceptance. Verify proposal.stage and use the corresponding fresh approval hash and a separate confirmation for each decision. Never copy one host's confirmations into another host.

## Inbox polling

With collaboration 2, use runs_tasks with available=true and wait=5, or approval_list with wait=5. The wait is in seconds. Leave at least one second below the configured MCP read timeout. Use offset zero when waiting. Repeat after an empty response. Back off after transient errors. Stop on credential errors. Use separate sessions for waiting and time-sensitive lease renewals. Polls record activity even on empty pages. They never claim a task or authorize a decision. Inspect status as the runner for handoffs alerts.

## Conditional dispatch and retry

Review workflow_run preview decisions and retryPolicies before enqueue. Only allow runs_retry on a runner host with workflow:run. It accepts id for preview. Inspect the policy, residual budget and receipts, then repeat with the same id, dry_run=false, digest and confirm_token after authorization. Treat a successful submission as a queued retry. Check runs_show and any fresh approval gates separately. A stale confirmation cannot be reused.

The workspace tool change_plan is read-only. It requires schema:read and accepts only an optional name identifying a candidate under changes. Check gatePassed and deferred before reporting success. Workflow inspection requires workflow:read. Runtime counts cover only the original runner credential. Never pass paths or file contents as name.

## Private operations

Allow artifact_list with a run ID and optional offset only to assigned artifact:read identities. events_alerts reads incidents for the current runner. runs_budget accepts a workflow. Keep file paths, site controls, deletion and package activation outside the MCP tool list. Private file transfers use the trusted host or server-side SDK.
