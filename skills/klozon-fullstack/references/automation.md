# Site-owned workflows

Check `klz version`, `klz workflow --help` and `klz doctor --format json` at the site root. An operator applies migration 0013 on older sites. Use JSON output for authenticated operations. Keep business decisions in editable site modules and external Agents. Inspect the user's local changes before editing anything.

1. Inspect `klz workflow list`, `klz schedule list`, `klz module inspect <name>` and `klz schema show --type <type>`. Ask the runner to check `klz runs status` and resolve orphaned runs under their original contract. Coordinate a pause and account for pending jobs before changing active dependencies.
2. Create `workflows/<name>.yaml`. Start with manual invocation and a dedicated runner. Each of 1–64 steps has a unique id, optional positive units (default 1), and exactly one of run, task or connector. Use full-value references to input or earlier outputs. Bind only fields the recipient needs.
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
6. Run `klz module check`, `klz module test <name>`, `klz workflow check`, `klz connector check` and `klz check`. Verify a manual run with the operator in an isolated site. Confirm changed dependencies invalidate the old approval. Deploy contracts and hand off the digest for separate activation. Preserve site edits during adaptation.
