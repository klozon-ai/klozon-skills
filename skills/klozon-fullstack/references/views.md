# Named View Commands

## File Contract

Declare this header at the top of `views/<view_name>.sqlite.sql`:

```sql
/* ---
name: <view_name>
role: public|reader|drafter|publisher|operator|auditor|admin
cacheTtl: 60s
maxRows: 500
timeoutMs: 3000
params:
  - name: minPrice
    type: number
    required: false
    default: 0
--- */
SELECT ... WHERE site = :site AND ... >= :minPrice
```

Query only declared physical columns and necessary `payload` fields using `:param` placeholders. Public content views must constrain `status = 'published'` and `deleted_at IS NULL`. Select the narrowest appropriate `role` and set reasonable row and timeout limits.

Place database-specific JSON, date, and type conversions in dialect files such as `<view_name>.sqlite.sql` and `<view_name>.postgres.sql`. Adding a file alone does not mean the backend supports that database.

Return one stable JSON contract across SQLite, MySQL and PostgreSQL. Quote camelCase aliases in PostgreSQL SQL (for example AS "coverImage"). Numeric DECIMAL and NUMERIC result columns serialize as JSON numbers. Keep identifiers as text. Add a unique tie-breaker to ordered, paginated views and compare field names, types and tied rows on all three actual engines.

## Named view contracts

With `features.viewOutput=1`, declare the complete column map in the SQL header under `output`. Use `string`, `number` or `boolean`, quote PostgreSQL camelCase aliases and cast the text payload to jsonb before JSON operators. SQL NULL remains null. Only declared booleans convert 0/1 and false/true representations. Do not infer booleans from string truthiness or rewrite the frontend for one database.

With `features.viewPreflight=1`, run `klz check --profile quick --format json` on each active backend. Inspect the view-check step for dialect selection, EXPLAIN and column names. Then test real rows and authorization through the CLI and HTTP. An empty result cannot prove value types.

Example of an output declaration for a view returning exactly three columns.

~~~yaml
output:
  title: string
  price: number
  highlighted: boolean
~~~

## Roles

`role` is the minimum caller role. The ladder is `public` < `reader` = `drafter` < `publisher` = `operator` < `auditor` < `admin`; a caller whose rank is below the declared role is rejected with `403 FORBIDDEN`, and an unknown role on either side is denied. A non-`public` view requires a Bearer Token on the HTTP endpoint.

Declare `publisher` for views that expose draft or unpublished content to publishing roles, and `auditor` for finance and reconciliation views. Do not widen a view to `public` to avoid authentication.

## Parameters

`site` is implicitly available to every view even when the header does not declare it: an omitted or empty `site` falls back to `default`, and SQL may bind `:site` directly. Declare `site` in the header only when the view needs a different type, a different default, or `required: true` — a header declaration takes priority, so an explicitly required `site` still fails when missing.

Every other undeclared parameter is rejected with `400 INVALID_QUERY` instead of being ignored. The HTTP entry validates parameters **before** the cache lookup, so a request carrying an undeclared parameter fails even when an equivalent valid request is already cached. Do not pass tracking or cache-busting parameters; they are not silently dropped.

## Execution and Validation

```bash
klz view run <view_name> --site <site> --param minPrice=100 --param limit=20 --format json
```

Use a separate `--param key=value` for each non-default parameter. Outside production, specify a view directory with `--views-dir <dir>` or `KLZ_VIEWS_DIR`. Production always uses workspace `views/` and rejects contract paths writable by group/other users or containing symbolic links.

HTTP consumption:

```http
GET /api/v1/views/<view_name>?site=<site>&minPrice=100&limit=20
```

Only `role: public` views with `cacheTtl > 0` are cached. The cache key is built from the parameters the view actually accepts (header declarations plus `site`), so undeclared parameters can never fragment the cache. The view's own `cacheTtl` controls how long the origin cache entry lives; the `Cache-Control` response header is derived from the server's `--cache-ttl`, so keep the view's `cacheTtl` at or above the server TTL to avoid a CDN window longer than the origin entry.

Validate parameter handling, role restrictions, and returned row counts through both `klz view run <view_name> --site <site> --format json` and the HTTP endpoint. Check `rowCount` and `truncated` in the result; at the row limit, narrow the filters or add a focused view.

With `features.viewArrays=1`, declare `array` for extracted JSON arrays. Test arrays, typed booleans, SQL NULL and invalid JSON on real fixtures in all supported dialects. Compare integer amounts exactly. Bound any accepted rounding of measured floats explicitly in tests.
