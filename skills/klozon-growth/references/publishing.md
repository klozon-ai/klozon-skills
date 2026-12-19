# Review and Publishing Commands

```bash
klz schema show --type <type> --format json
klz content list --site <site> --type <type> --status draft --limit 100 --offset 0 --format json
klz content get --site <site> --type <type> --slug <slug> --format json
```

For more than 100 records, paginate with `--offset` and summarize the actual review scope.

Preview publishing or archiving before execution:

```bash
klz content set-status --site <site> --type <type> --slug <slug> --to published --dry-run --format json
klz content set-status --site <site> --type <type> --slug <slug> --to published --format json
klz content set-status --site <site> --type <type> --slug <slug> --to archived --dry-run --format json
klz content set-status --site <site> --type <type> --slug <slug> --to archived --format json
```

Add `--soft-delete` to both preview and execution only for archiving when soft deletion is explicitly requested. If the CLI has no bulk status subcommand, list the exact slugs and show each dry-run Diff; after confirmation, execute them individually. Stop remaining operations on the first failure and report completed items.

Public verification:

```http
GET /api/v1/contents/<type>/<slug>?site=<site>
GET /api/v1/search?site=<site>&q=<keyword>&types=<type>
```

## Revisions of an already published record

Use the migrated engine with `klz content revision`. Keep the same site, type and slug throughout. Review the current record, prepare a top-level patch and preserve complete nested objects. Draft creation requires read and write scope. Run only the current step.

```bash
klz content revision create --type page --slug home --file patch.json --dry-run --format json
klz content revision create --type page --slug home --file patch.json --format json
klz content revision show --type page --slug home --id <id> --format json
klz content revision preview --type page --slug home --id <id> --ttl 15m --format json
```

Keep the preview process alive. Use data.url for the local diff and data.apiUrl with `klz dev --api-url <apiUrl> --host 127.0.0.1 --web-port 4322` for frontend review. Treat both URLs as temporary private links. Compare the target field with the public endpoint. The isolated API supports content and singleton reads only. Stop both processes after review.

```bash
klz content revision publish --type page --slug home --id <id> --dry-run --format json
# Only a publisher after explicit user approval of this exact diff
klz content revision publish --type page --slug home --id <id> --confirm --format json
```

Record data.previousId and verify the public result. On conflict reload live content, rebuild the patch and seek fresh approval. Never force a stale revision. To undo a change, select a history or published ID, review the restore plan, and save it as a **new draft**. Repeat review and publish using the new ID.

```bash
klz content revision list --type page --slug home --format json
klz content revision restore --type page --slug home --id <previousId> --dry-run --format json
klz content revision restore --type page --slug home --id <previousId> --format json
```
