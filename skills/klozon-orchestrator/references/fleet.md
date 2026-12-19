# Multi-site operations

Verify `klz version` and `klz fleet --help`. Use a trusted fleet.yaml owned by the operator. Paths are relative to the manifest. Workspaces must be local to the control process. Use independent hosts for separate trust domains.

```yaml
schemaVersion: 1
sites:
  - site: alpha
    root: ./sites/alpha
    agent: runner
    prefix: ALPHA
    groups: [primary]
  - site: beta
    root: ./sites/beta
    agent: monitor
    prefix: BETA
    readOnly: true
```

1. Give each site its own database, Agent and scoped credential. Provision KLZ_FLEET_ALPHA_TOKEN and KLZ_FLEET_BETA_TOKEN through the host environment. Connector URL and TOKEN variables use the same site prefix before CONNECTOR. Never put secrets in the inventory or shared parameters. Optional profile selects that site's isolated dotenv files. Optional config selects a site-relative engine configuration. Keep production strict mode enabled.
2. Inspect `klz fleet list --file <manifest> --format json`, then fleet doctor. Check actual site names, group membership, profile, readOnly setting, connector readiness and storage ownership. Stop on identity conflicts. Resolve collisions at the source. Never share a bootstrap credential.
3. Use fleet status with workflow:run, fleet schedules or workflows with workflow:read, and fleet report or metrics with workflow:observe. Inspect failed sites separately, including timeouts. Do not aggregate business values across sites. Queue totals cover successful calls only.
4. Use one explicit selector for operations. Prefer --site for a single trial. Use --group or --all only within the user's authorized scope. Preview `klz fleet run <workflow> --site <site> --key <key> --dry-run --format json`. Check per-site steps, identities, parameters, budgets and external destinations. Confirm with the identical selection, stable key and data.digest in --confirm. For trigger changes use fleet enable or fleet pause with the same review pattern and workflow:schedule. Activation also needs workflow:run.
5. `klz fleet work --site <site> --limit 1` processes real queued work for that credential, including previously approved requests. Use --watch only for authorized ongoing operation. Monitor its JSON lines and polls.fleet. Restart after changing inventory or credentials. Do not infer workflow success from process exit alone.
6. No cross-database rollback is available. On a nonzero result inspect data.results, reconcile runs and external receipts locally, then preview only incomplete sites with the original key. Never rerun a successful site to compensate for a failed peer. Keep approvals, access changes and credential recovery in the affected site. A single MCP host always stays bound to one workspace.
