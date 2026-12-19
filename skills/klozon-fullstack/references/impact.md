# Site contract changes and module adaptation

Verify features.impact 2 with `klz version --format json`. Inspect the site and baseline dependencies first. Use the workspace root and dedicated credentials.

```sh
klz doctor --format json
klz change plan --format json
klz module inspect <name> --format json
```

1. Create a fresh named candidate under changes in the site. Copy the complete affected schemas, views or workflows directories. Each supplied directory replaces the entire corresponding collection during analysis. Omitted directories retain live definitions. For individual modules, copy only the complete local module directories under changes/revise/modules. Preserve local edits and the lock file. A replacement template.manifest.json belongs directly in changes/revise. Keep credentials, symlinks and unrelated files out.
2. Edit the candidate. Run `klz change plan revise --format json` and inspect changes, viewChanges, actions, templateIssues, workflows, pendingMigrations and review. Compare previousIssues with issues. Follow each affected action into its workflow steps. Treat a renamed field as removal plus addition. Confirm units, privacy, allowed values and historical records before adaptation.
3. Repair candidate read.fields, read.expect, view argument types, draft output and downstream bindings. Review scripts and fixtures alongside declarations. An optional output cannot guarantee a required field. Resolve missing relation targets in the site or template. Avoid installing a new official copy over local modifications.
4. Run `klz change plan revise --gate --format json`. A nonzero CONTRACT_IMPACT response still contains data. Check compatible, complete, breaking and runtimeRisk separately. A compatible module may still require a historical data conversion or new workflow approvals. Never treat unknown or hidden checks as proof of safety.
5. Coordinate enabled schedules and pending runs with their actual owners. Use schema:read for the site, template:read for a template and workflow:read for workflow contracts and schedules. Affected run counts are scoped to the current workflow:run credential. Do not escalate to admin to inspect someone else's queue.
6. Use the [reviewed change procedure](release.md). For additional checks use a separate site copy. Run `klz module check --format json`, `klz module test --format json`, `klz route check --format json` and `klz check --profile release --format json`. Verify workflow readiness as its runner. Candidate analysis does not evaluate JavaScript, execute SQL contracts, migrate data or deploy anything. Recheck the live baseline after the authorized change.
