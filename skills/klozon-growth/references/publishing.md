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
