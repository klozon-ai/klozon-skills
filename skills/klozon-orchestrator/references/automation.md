# Schedule, approval and recovery

Verify `klz version`, `klz workflow --help` and `klz doctor --format json`. Use the site root and JSON output. Obtain the intended scope, limits and approval policy before recurring execution. Configure separate identities. Governance credentials stay out of worker processes.

| Responsibility | Explicit grants |
| --- | --- |
| Runner | workflow:read, workflow:run, action-specific permissions and only required connector:<name>:call |
| Trigger activation | workflow:schedule on the configured runner for activation or pause |
| Independent reviewer | workflow:approve, which exposes proposals across the site |
| Assigned Agent | workflow:task, limited to that assignee |

1. As the runner check `klz workflow check <name>`, `klz connector check`, `klz schedule list` and `klz runs budget`. Compare each run budget, trigger frequency and retry allowance against the UTC daily site limit. Units are operator-defined. Apply provider spending caps separately.
2. Under the declared runner, enqueue `klz workflow run <name> --key <unique-trial-key>`. Preview first using --dry-run. Inspect data.input and deferredChecks, then use --confirm with the reviewed digest. Repeat that key only for the same input and intended occurrence. Process a batch via `klz runs work --once` and inspect `klz runs show <id>`. A manual run can perform real work. Use isolated accounts and test endpoints for trials.
3. The reviewer uses `klz approval list`. Inspect the actual destination, parameters, draft or delegated fields. After an authorized decision use `klz approval approve <id> --confirm <approval>` or `klz approval reject <id> --confirm <approval>`. Never automatically approve pending items. A changed proposal needs fresh review.
4. When authorized, preview `klz schedule enable <name> --dry-run`, then use `klz schedule enable <name> --confirm <digest>` with the reviewed digest. Supervise `klz runs work` under the same credential. External Agents poll independently. Do not claim monitoring is active until a worker and its next run have been verified.
5. Monitor `klz runs list`, due times, approvals, budget and failures. For blocked or failed records inspect output and external receipts before `klz runs retry <id> --dry-run` and an explicitly confirmed retry. Completed steps remain recorded. For drift or token rotation, pause with `klz schedule pause <name>`, drain or cancel outstanding jobs via `klz runs cancel <id>` before retiring credentials, and recheck contracts. Replacement credentials never inherit jobs automatically. Logical backups exclude schedules, usage and checkpoints. Reconcile external effects and reactivate explicitly after recovery.

## Backlog and lost credentials

Use `klz status --format json` as the runner. Inspect ready and oldestDueSeconds over time, then `klz runs list --ready` in dispatch order. Check the worker process separately. An empty queue does not prove it is running. Check `klz runs list --phase blocked` and `--phase failed` before retry. Send expiredTasks and unclaimedTasks to the assigned Agent. Approval and task lists put older requests first. For changing queues revisit the first page after acting and deduplicate by ID.

If orphaned is positive, pause affected schedules. Check the old role, data scope and external receipts. For an expired or revoked token only, authorize workflow:recover separately on the same Agent with workflow:run. Inspect `klz runs list --orphaned`, then `klz runs recover <id> --dry-run`. Confirm only the reviewed checkpoint via `klz runs recover <id> --confirm <digest>`. Never expand type scope to force a transfer. Stop on active worker leases, contract drift or a stale digest.

Verify progress and spend via `klz runs show <id>`. Pending approvals require fresh review. Delegated leases remain valid. Avoid duplicate submissions. Retry blocked and failed steps separately after resolving the cause. Re-enable the schedule explicitly under the new credential and remove the temporary recovery grant.

## History and worker health

Use the runner's status to compare polls.continuous.ageSeconds with normal cycle time, ready and oldestDueSeconds. polls.once is independent. A recent manual batch does not establish continuous worker health. Check the supervisor if the queue grows. processed includes transitions to waiting or failure.

Assign workflow:observe only to a site-wide monitor. It spans past credentials and all content types in that site. A separate workflow:measure identity can append measurements without reading history. Neither permission authorizes execution. Check runs report --workflow <name> for current phases by creation cohort, version, retries, units and elapsed seconds. Inspect runs history <id> in revision order. A snapshot marks an upgrade from an older engine, so earlier attempts and errors are not fully known. Reconcile external receipts before replay. Never infer a completed business outcome from a successful execution alone.

## Readiness

Run `klz doctor --intent operate --format json` under the actual runner after activation. A recent continuous or fleet poll is required. A manual poll does not prove supervision. Resolve eligibility, configuration, budget and failure issues individually. Pending review is normal. Worker, task consumer, independent reviewer and external destination are different dependencies. Only a real claim and verified receipt establish external progress.

## Review a branch or retry

- Run `klz workflow check <name> --format json` for whole-contract readiness. Use `klz workflow run <name> --key <key> --dry-run --format json` with the actual typed inputs. Inspect decisions, retryPolicies and plannedUnits. A deferred decision needs an upstream result. Compare the full budget with the selected path and extra attempts.
- Check `klz runs show <id> --format json` and authorized history. A fallback is synthetic. Never count a skipped action as delivered. A run in retry is waiting for due. Do not create another run to bypass a delay or attempt limit.
- For failed or blocked work, verify authorization, contract drift, external receipts and remaining budget. Use the exact original runner credential. Preview `klz runs retry <id> --dry-run --format json` and inspect step, reason, attempts, policy, units and remainingBudget. After approval run `klz runs retry <id> --confirm <digest> --format json`. A stale plan requires fresh review. Requeueing preserves consumed attempts, charges and successful branches. Verify new approvals and actual completion separately.

Before approving a contract change, inspect `klz change plan <name> --format json` with the intended site identity. Use each runner credential separately to check affectedOwnRuns. Check scheduleDrift and pendingMigrations, reconcile pending effects, coordinate pauses and review replacement digests. See [impact analysis](../../klozon-fullstack/references/impact.md).

## Continuous host acceptance

Verify host feature 1 and operation contract 3. Prefer built-in `generate` steps, `connector` webhooks, or `klz mcp serve` for agent collaboration. When delegating `task` steps to external adapters, use the built-in pure-Go `klz runs host --state <dir> [--once] [--forward KEY] [--reclaim <run-id>] -- /abs/path/to/adapter` command (requires only `workflow:task`, strips all `KLZ_*` env vars, renews leases automatically, and writes `pending.json` / `health.json`). Keep runner, consumer and reviewer credentials separate. Never pass claims or engine credentials to models. Require manual reconciliation for an unknown effect or expired work.

Record evidence separately for configured, scheduled, worker polling, consumer polling, first validated result and independent acceptance. Check `klz status --format json` and authorized run history. Never describe an installed supervisor template or an empty poll as active operation.

## Resource admission and alerts

Inspect `klz runs budget --workflow <name> --format json` as the assigned runner. Check UTC daily and monthly allowances, concurrency and connector call limits. Units are not money. Enforce real spend limits at the provider. A scoped worker records incident transitions to the outbox. Use `klz events alerts --format json` to read and `klz events alerts --refresh --format json` only when authorized to evaluate and enqueue notifications. Track the same incident ID until resolved. Preview `klz events ack <id> --dry-run --format json` then confirm the digest. Acknowledgement only records ownership. Verify recovery independently.

For a site-wide stop use a dedicated workflow:control operator. Preview `klz runs pause --dry-run --format json`, review pending external effects and confirm that digest. Verify paused in status. Active work can finish. Reconcile accumulated work before `klz runs resume --dry-run --format json` and a separate confirmation. Expired files require artifact:purge and `klz artifact purge --dry-run --format json` before confirmation.

## Delivery acceptance

Run `klz doctor --intent handoff --format json` under each original scoped runner. Check current contract digests, scheduling and a recent continuous or fleet poll. A once-only poll, an all-skipped execution and an old credential cannot certify current delivery. Audit deliveries, run IDs and measurements. Do not treat counts as outcomes. Show the user what was configured, what actually executed, what remains blocked, who owns the next decision and the next review time. Never trigger expensive real work just to obtain a green report.

For incident recovery read the [private recovery procedure](../../klozon-fullstack/references/release.md). Restore never authorizes redelivery. Reconcile every pending external action before recovering the original Agent under a separately authorized credential.
