# Site-owned workflows

Check `klz version`, `klz workflow --help` and `klz doctor --format json` at the site root. Drain or cancel old runs before switching the CLI and workers. An authorized operator backs up the site and applies migrations through 0018. The branch inbox does not adopt legacy claims. Use JSON output for authenticated operations. Keep business decisions in editable site modules and external Agents. Inspect the user's local changes before editing anything.

1. Inspect `klz workflow list`, `klz schedule list`, `klz module inspect <name>` and `klz schema show --type <type>`. Ask the runner to check `klz status` and resolve orphaned runs under their original contract. Coordinate a pause and account for pending jobs before changing active dependencies.
2. Create `workflows/<name>.yaml`. Start with manual invocation and a dedicated runner. Each of 1–64 steps has a unique id, positive units (default 1 per branch), and exactly one of run, task, parallel or connector. Use full-value references to input or earlier outputs. Bind only fields the recipient needs.
3. A module supplies its own output contract. For a task or connector, declare output using module Field syntax. Example for a site that already has a matching module and Agent:

```yaml
schemaVersion: 1
name: review
agent: runner
budget: 5
steps:
  - id: scan
    run: page-review.audit
    params: {maxTitle: 60}
  - id: inspect
    task: editor
    params: {items: "${scan.findings}"}
    output:
      type: object
      properties:
        note: {type: string, required: true}
```

4. If needed add a five-field `cron` plus `timezone`, or exact `event` and optional `entityType`. Timer runs have no supplied input. Event input exposes eventId, event, entityType and entityId. Check for feedback loops across workflows.
5. Define fixed HTTPS destinations in `connectors/<name>.yaml` with schemaVersion 1, name, method GET or POST, url and optional boolean bearer. Bind the exact URL in the worker environment via `KLZ_CONNECTOR_<UPPER_NAME>_URL` and supply a bearer token only through the corresponding _TOKEN variable. Require receiver-side Idempotency-Key handling. Never embed secrets or accept arbitrary URLs from task inputs.
6. Run `klz check --profile quick` for strict contracts and `klz check --profile release` on trusted code. Have the runner use `klz workflow check <name>` and `klz connector check` in its actual environment. Verify a manual run with the operator in an isolated site. Confirm changed dependencies invalidate the old approval. Deploy contracts and hand off the digest for separate activation. Preserve site edits during adaptation.

## Numeric observations

Define an optional metrics map inside a workflow step, for example `metrics: {quantity: {path: result.count, unit: items}}`. Each path must point to a declared integer or number. Use `$` for a numeric root. Up to 32 keys per step. Optional missing fields yield no observation. A real zero is recorded. The bound value and completion are committed together. Keep business definitions in site-owned contracts. Test the actual output and review the changed workflow digest before enabling schedules.

Use createWorkflowObserver in the core SDK only in trusted server code with a separate credential callback. GET /api/v1/workflows/history requires run. GET /api/v1/workflows/report filters run creation time. GET /api/v1/workflows/metrics filters observation time and supports summary=true. All require site and Bearer authorization. POST /api/v1/workflows/metrics accepts runId, metric, unit, value, at and key. Keep observation tables private and back up the database separately from logical content exports.

## Multi-site deployment

Keep separate workspaces, database identities, connector secrets and runtime files per site. Validate each local contract before including a workflow in a fleet selection. Compare remote sites from a trusted server with createWorkflowFleet in the core SDK. Supply one HTTPS origin and one distinct workflow:observe credential callback per site. Read report or summary results by site and handle partial errors explicitly. Keep all mutations and MCP hosts scoped to the corresponding site.

## Input and readiness contracts

Declare inputs as a mapping of names to typed fields. Example `inputs: {count: {type: integer, default: 3}}`. A required input cannot also have a default. Only bind guaranteed fields. Timers cannot supply required caller inputs. Events supply eventId, event, entityType and entityId. Verify upstream object properties, array item types and outputs. Invalid workflow dependencies are quarantined during dispatch. Restore the exact reviewed contract before retry or review a new run. Never report a successful release check as a live delivery.

## Parallel branches and independent acceptance

Place this step under steps in a site-owned workflow. Choose 2–16 distinct registered assignees. Keep the reviewer independent from the runner and all assignees. Each branch declares its own params and output. Validate against previously declared inputs and outputs only. Never pass credentials or entire unrelated records.

```yaml
  - id: collect
    reviewer: gate
    parallel:
      left:
        params: {brief: "${input.text}"}
        output: {type: string}
      right:
        params: {limit: 3}
        output: {type: integer}
  - id: merge
    task: writer
    reviewer: gate
    params: {note: "${collect.left}", count: "${collect.right}"}
    output: {type: string}
```

Declare text as a required string input. Budget at least three units plus an allowance for retries. Parallel units must cover the number of branches. Each retained result discounts redispatch by one unit. All results share the bounded checkpoint. Keep large artifacts in authorized storage and pass small references. Verify the participant plan, test isolated claims, and confirm no downstream task appears before acceptance. See the [team procedure](../../klozon-orchestrator/references/agent-team-roles.md).

## Monitoring configuration

Set automation.taskWait (15m), automation.approvalWait (1h) and automation.inboxFreshness (2m) consistently on the diagnostic hosts. These are alert thresholds. Configure taskLease separately. Ensure normal consumer polling plus startup and network jitter stays below inboxFreshness. Test a delayed branch and an unavailable reviewer in an isolated workspace. Verify the handoffs counters under the original runner token.

## Conditional paths and retry contracts

Require features.workflows 4. Keep predicates and business values in the site workflow. Use a typed scalar ref to an input or previous required output, a literal value and eq/ne. Numeric comparisons also support lt, lte, gt and gte. Combine conditions with all or any. No scripts, SQL, forward references or arbitrary expressions. An otherwise step names a previous when step and runs only if that condition was false. It does not catch failures or override rejection.

```yaml
  - id: primary
    when: {ref: input.enabled, op: eq, value: true}
    task: first
    output: {type: string}
    fallback: ""
    retry: {mode: manual, maxAttempts: 2}
  - id: secondary
    otherwise: primary
    task: second
    output: {type: string}
    retry: {mode: auto, maxAttempts: 3, backoff: exponential, delaySeconds: 10, maxDelaySeconds: 120}
```

Declare enabled as a required boolean or give it a default. Any downstream reference to a conditional step requires an explicit, type-valid fallback on that step. Skips produce history with operation skip, no metrics, no task, no external call and no debit. Test both paths and a failed action. Use fixed or exponential backoff. The attempt cap includes the first execution and cannot exceed the configured site limit. Use manual mode for effects that cannot safely be replayed, and maxAttempts 1 to disable retries.

## Bounded operations

Use non-negative limits.dailyUnits, limits.monthlyUnits and limits.concurrent on the workflow. Configure automation.agentDailyUnits, monthlyUnits, hourlyCalls and maxConcurrent consistently on all execution hosts. Zero disables each new limit. Verify the installed 0017_operations_control migration before enabling a schedule. Keep private object buckets separate from public media. Verify private reads through the server-side SDK and use the dedicated purge role for retention.

## Governed generate steps and Module Action tools

A step may declare `generate` (exclusive with `run`, `task`, `connector`, and `parallel`):

```yaml
  - id: answer
    generate:
      model: default
      prompt: prompts/assistant.md
      tools: [crm.get, crm.leadPriority]
      requiredTools: [crm.get]
      maxRounds: 3
      maxToolCalls: 4
    params:
      message: "${input.message}"
```

- `generate.model` MUST be `default`; arbitrary model URLs or custom endpoints are rejected.
- `generate.prompt` MUST be a regular `.md`/`.txt` file inside `prompts/` and is included in the workflow digest.
- `generate.tools` MUST list exact `module.action` identifiers opted in with `tool.enabled: true` (no wildcards). Route-backed tools MUST be selected in site `routes/`.
- Every tool invocation re-verifies live token status, agent status, effective permissions (caller ∩ runner), capability flags, delegated `Klz-Subject`, and module digest.
- Write tools (`draft` or write routes) are always classified as `propose`: they run preview (`dry-run`) only and return a sanitized `WriteProposal`. One-time confirmation credentials never enter the model. Human approval commits the proposal outside the inference graph using a stable business idempotency key.
- Synchronous streaming (`POST /api/v1/workflows/stream`) requires `sync: true` on the workflow, explicit selection under `ai.workflows` in `klozon.yaml`, and no direct write steps. Basic `/api/v1/ai/chat` never exposes tools.
