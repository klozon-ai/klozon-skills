# Declarative business routes

A site declares business endpoints in `routes/*.yaml` plus `sql/*.sql`. The engine supplies authorization, capability gating, transactions, auditing and outbox delivery; a contract only declares *what* an endpoint needs, never *how* it is enforced.

Use this reference when adding or changing a business endpoint (refunds, approvals, stock moves, status transitions) that does not need new trusted engine behaviour.

## Version probe first

Run `klz version` before anything else. Declarative routes require a binary that exposes `klz route` and `/api/v1/ext/*`.

- If `klz route --help` fails with `unknown command`, the binary predates this feature. **State that an upgrade is required.** Do not emulate routes with raw SQL, direct database writes, or content-track hacks.
- A contract declares `engine: ">=x.y.z"`. When the running binary is older, loading fails with `ENGINE_TOO_OLD` and names both the required and the current version.

## Layout

```text
<site>/
├── routes/
│   └── refunds.yaml
└── sql/
    ├── refunds_insert.sql
    ├── refunds_insert.postgres.sql   # dialect wins over the neutral file
    └── orders_mark_refunded.sql
```

- Route directory defaults to `routes`; override with `--routes-dir` or `KLZ_ROUTES_DIR`.
- `steps[].sql` is a site-relative `.sql` path. It must not be absolute and must not escape the site directory.
- Dialect selection matches named views: `<name>.<dialect>.sql` first, then `<name>.sql`.
- Tables a route needs are created by site-local migrations (`klz db migrate --migrations-dir`, sequence from `1001_`).

## Contract

```yaml
schemaVersion: 1
engine: ">=0.1.0"

routes:
  - id: createRefund
    method: POST                 # GET | POST | PUT | PATCH | DELETE
    summary: 创建退款单
    auth: agent                  # agent (default) | public (GET only)
    permission: refund:create    # required when auth is agent
    capability: commerce         # optional; gated by CapabilityGuard
    timeoutMs: 3000              # default 3000, max 5000
    maxBodyBytes: 65536          # default 65536, max 1 MiB

    params:
      orderNo: { in: body, type: string, required: true, maxLength: 64 }
      amount:  { in: body, type: number, required: true, min: 0 }
      reason:  { in: body, type: string, maxLength: 500 }
      id:      { in: generated, type: uuid }
      now:     { in: generated, type: timestamp }

    steps:
      - id: insertRefund
        sql: sql/refunds_insert.sql
        capture:
          refundId: id
      - id: markOrder
        sql: sql/orders_mark_refunded.sql

    respond:
      status: 201
      shape: single               # single | list | none
      from: insertRefund

    emit:
      - event: refund.created
        entityType: refund
        entityId: ":refundId"
        payload:
          orderNo: ":orderNo"
          amount: ":amount"
```

Field rules:

| Field | Required | Rule |
| --- | --- | --- |
| `schemaVersion` | yes | Only `1` is understood; anything else is rejected |
| `engine` | yes | Version range checked against the running binary |
| `id` | yes | Valid identifier, unique across the whole `routes/` directory |
| `method` | yes | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| `auth` | no | `agent` (default) or `public`; `public` allows `GET` only |
| `permission` | conditional | Required for `auth: agent`; forbidden for `auth: public` |
| `capability` | no | Site must have the capability enabled, else `403 FEATURE_DISABLED` |
| `transaction` | no | Write methods always run in one transaction; `transaction: false` is rejected |
| `timeoutMs` | no | Default 3000, maximum 5000 |
| `maxBodyBytes` | no | Default 65536, maximum 1 MiB |
| `cacheTtl` | no | Only on public `GET` routes |
| `params` | no | See below |
| `steps` | yes | 1..N ordered steps, one statement each |
| `respond` | yes | `status` (2xx), `shape`, `from` (required unless `shape: none`), `maxRows` |
| `emit` | no | See below |

**Unknown fields are rejected.** A mistyped `permision` silently disabling authorization is far more dangerous than a load failure.

The HTTP path is fixed: `/api/v1/ext/{id}`. A contract never declares a path, and there are no path parameters. Identifier arguments travel in `body` or `query`.

## Permission points

- `permission` is declared explicitly; the engine never derives or enumerates route permissions.
- Segments are separated by `:`; at least two segments (`<domain>:<action>`), each a valid identifier.
- Reserved prefixes are rejected: `content:`, `db:`, `agent:`, `token:`, `site:`, `schema:`, `media:`, `view:`, `intake:`, `system:`, `stats:`, `template:`.
- Authorization still goes through the normal RBAC path, so segment wildcards (`refund:*`, `*`), `extra_permissions`, `denied_permissions` and site scope all apply. Grant with `klz agent grant --perm refund:create`; no engine change is needed.
- Public routes carry no token; their audit rows have an empty `agent_name` and `token_prefix`.

## Parameters and binding

`params.<name>.in` is `body`, `query` or `generated`. There is no `in: path`.

- `type`: `string`, `int`, `float`, `number`, `bool` for `body`/`query`; `uuid` or `timestamp` for `generated`.
- Constraints: `required`, `default`, `min`, `max`, `maxLength`, `enum`.
- `field` (body only) reads a dotted path such as `order.no`.
- `:name` in SQL is always replaced with a driver placeholder and bound as an argument. SQL identifiers never come from a request.
- SQL referencing an undeclared parameter fails at load time.
- A request carrying an undeclared parameter returns `400 INVALID_QUERY`; nothing is silently ignored.
- Engine-generated parameters cannot be supplied by a client; supplying one returns `400 INVALID_QUERY`.
- `site` is implicitly available and falls back to `default`, exactly like named views.
- A step `capture` value is visible to later steps, to `emit`, and to `respond`. A step that captures must return rows (use `RETURNING`).

## SQL whitelist (two layers)

Static check at load time (`klz route check` and `klz serve` startup):

- One statement only; a single trailing semicolon is allowed, any other semicolon is rejected.
- The first word must be `SELECT`, `WITH`, `INSERT`, `UPDATE` or `DELETE`.
- Rejected keywords: `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `REPLACE`, `ATTACH`, `DETACH`, `PRAGMA`, `VACUUM`, `REINDEX`, `GRANT`, `REVOKE`.
- Rejected system catalogs: `sqlite_master`, `sqlite_schema`, `sqlite_temp_master`, `information_schema`, `pg_catalog`, `mysql.user`.
- Rejected governance tables (read **and** write): `rbac_roles`, `agents`, `api_tokens`, `audit_logs`, `schema_migrations`, `events_outbox`, `bootstrap_state`, `klz_meta`.
- Content and media tables (`contents`, `contents_fts*`, `content_embeddings`, `media_assets`) may be **read** but never written; content writes must go through `klz content`.

Preflight: every step is prepared with `EXPLAIN` on a real connection, which validates syntax and table/column existence without executing it.

Known limitation: the static layer is a keyword and object-name denylist, not a semantic parser. It prefers false rejection over false acceptance; `EXPLAIN` is what proves a statement only touches existing objects.

## Transactions, audit and outbox

- `POST`, `PUT`, `PATCH` and `DELETE` always run in a single transaction. All steps, the success audit row and every `emit` outbox row commit together; any failure rolls all of it back.
- The transaction is bounded by `timeoutMs`; a timeout rolls back and returns `504 ROUTE_TIMEOUT`.
- `GET` runs without a transaction and keeps the named-view timeout and row limits.
- A successful write route writes one `audit_logs` row (`status = allowed`, `permission` as declared, `target = /api/v1/ext/{id}`) inside the same transaction. Denied and failed requests are recorded by the write-audit middleware, which deliberately skips successful `/api/v1/ext/*` responses so nothing is double-counted.
- `emit` is the only way a route can produce an event. Values are literals or `:param` / `:capture` references; expressions are not supported. Route SQL must never write `events_outbox` directly. Committed events are delivered by the existing outbox dispatcher with retry backoff.

## Responses and stable error codes

Success envelope: `{ ok: true, data, meta, error: null }`. Write responses are always `Cache-Control: no-store`; a `GET` is cacheable only when `auth: public` and `cacheTtl` is declared.

- `single`: first row of the `from` step, `null` when empty.
- `list`: rows of the `from` step, capped by `maxRows` (default 100, hard limit 500) with `meta.truncated`.
- `none`: `data: null`.

| Code | HTTP | Meaning |
| --- | --- | --- |
| `ROUTE_NOT_FOUND` | 404 | `id` is not registered for that method |
| `INVALID_ROUTE` | 400 | Contract or SQL validation failed (load time / CLI) |
| `INVALID_QUERY` | 400 | Undeclared parameter, type mismatch, missing required, constraint violation |
| `UNAUTHORIZED` | 401 | Missing or invalid token |
| `FORBIDDEN` | 403 | Permission point or site scope not satisfied |
| `FEATURE_DISABLED` | 403 | Declared `capability` is off for the site |
| `ENGINE_TOO_OLD` | 500 | Binary does not satisfy the declared `engine` range |
| `ROUTE_TIMEOUT` | 504 | Execution exceeded `timeoutMs` |

These codes are part of the contract: external agents depend on them, so do not rename or reinterpret them.

## CLI, HTTP and SDK

```bash
klz route list [--format json]                     # registered routes, method, permission, capability
klz route check [--format json]                    # static validation + EXPLAIN preflight; non-zero exit when invalid
klz route run <id> --body '{...}' [--param k=v]    # same executor, same RBAC, same audit as HTTP
klz route export --ts [--module @klozon-ai/core]     # RouteMap type augmentation
```

- Loading is fail fast: one invalid route makes `klz serve` refuse to start, and no partial route set is ever registered. Run `klz route check` in CI and before a deployment.
- `klz route run` performs the route's own permission check, not a separate command-level one, so CLI and HTTP behave identically.
- `@klozon-ai/core` exposes one generic `client.route(id, options)`. Method union covers `GET`, `POST`, `PUT`, `PATCH`, `DELETE`; writes are never deduplicated and never cached. `klz route export --ts --module @klozon-ai/core` fills `RouteMap` with each route's `params`, `body` and `result` types; without the augmentation every id and method stays permissive.

## Checklist for a new endpoint

1. `klz version` — confirm `klz route` exists.
2. Create tables with a site-local migration if needed; never alter engine-owned tables.
3. Write `sql/*.sql` (one statement per file, dialect variants when required).
4. Write `routes/*.yaml` with `schemaVersion`, `engine`, `id`, `method`, `permission`, `params`, `steps`, `respond`, and optional `emit`.
5. `klz route check` — must exit zero.
6. `klz route run <id> ...` to verify data, `audit_logs` and `events_outbox` before exposing it over HTTP.
7. Grant the permission point with `klz agent grant --perm <domain>:<action>`.
8. For multi-capability gates (e.g., member login or registration), declare `capabilitiesAll: [auth, authGoogle]` (mutually exclusive with `capability`). To disable capabilities safely with version bumping, run `klz site disable-capability --site <site> --feature <name> --dry-run` followed by `--confirm <digest>`.
