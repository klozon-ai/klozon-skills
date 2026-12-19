# Schedule, approval and recovery

Verify `klz version`, `klz workflow --help` and `klz doctor --format json`. Use the site root and JSON output. Obtain the intended scope, limits and approval policy before recurring execution. Configure separate identities. Governance credentials stay out of worker processes.

| Responsibility | Explicit grants |
| --- | --- |
| Runner | workflow:read, workflow:run, action-specific permissions and only required connector:<name>:call |
| Trigger activation | workflow:schedule on the configured runner for activation or pause |
| Independent reviewer | workflow:approve, which exposes proposals across the site |
| Assigned Agent | workflow:task, limited to that assignee |

1. Check `klz workflow check`, `klz connector check`, `klz schedule list` and `klz runs budget`. Compare each run budget, trigger frequency and retry allowance against the UTC daily site limit. Units are operator-defined. Apply provider spending caps separately.
2. Under the declared runner, enqueue `klz workflow run <name> --key <unique-trial-key>`. Repeat that key only for the same input and intended occurrence. Process a batch via `klz runs work --once` and inspect `klz runs show <id>`. A manual run can perform real work. Use isolated accounts and test endpoints for trials.
3. The reviewer uses `klz approval list`. Inspect the actual destination, parameters, draft or delegated fields. After an authorized decision use `klz approval approve <id> --confirm <approval>` or `klz approval reject <id> --confirm <approval>`. Never automatically approve pending items. A changed proposal needs fresh review.
4. When authorized, preview `klz schedule enable <name> --dry-run`, then use `klz schedule enable <name> --confirm <digest>` with the reviewed digest. Supervise `klz runs work` under the same credential. External Agents poll independently. Do not claim monitoring is active until a worker and its next run have been verified.
5. Monitor `klz runs list`, due times, approvals, budget and failures. For blocked or failed records inspect output and external receipts before `klz runs retry <id>`. Completed steps remain recorded. For drift or token rotation, pause with `klz schedule pause <name>`, drain or cancel outstanding jobs via `klz runs cancel <id>` before retiring credentials, and recheck contracts. New tokens cannot resume old jobs. Logical backups exclude schedules, usage and checkpoints. Reconcile external effects and reactivate explicitly after recovery.
