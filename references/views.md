# Named View Commands

## File Contract

Declare this header at the top of `views/<view_name>.sqlite.sql`:

```sql
/* ---
name: <view_name>
role: public|reader|operator|auditor|admin
cacheTtl: 60s
maxRows: 500
timeoutMs: 3000
params:
  - name: site
    type: string
    required: false
    default: default
  - name: minPrice
    type: number
    required: false
    default: 0
--- */
SELECT ... WHERE site = :site AND ... >= :minPrice
```

Query only declared physical columns and necessary `payload` fields using `:param` placeholders. Public content views must constrain `status = 'published'` and `deleted_at IS NULL`. Select the narrowest appropriate `role` and set reasonable row and timeout limits.

Place database-specific JSON, date, and type conversions in dialect files such as `<view_name>.sqlite.sql` and `<view_name>.postgres.sql`. Adding a file alone does not mean the backend supports that database.

## Execution and Validation

```bash
klz view run <view_name> --site <site> --param minPrice=100 --param limit=20 --format json
```

Use a separate `--param key=value` for each non-default parameter. Outside production, specify a view directory with `--views-dir <dir>` or `KLZ_VIEWS_DIR`. Production always uses workspace `views/` and rejects contract paths writable by group/other users or containing symbolic links.

HTTP consumption:

```http
GET /api/v1/views/<view_name>?site=<site>&minPrice=100&limit=20
```

Validate parameter handling, role restrictions, and returned row counts through both `klz view run <view_name> --site <site> --format json` and the HTTP endpoint.
