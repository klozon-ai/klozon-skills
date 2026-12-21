# Release Commands

For workspaces with optional knowledge.sources in klozon.yaml, verify features.workspaceKnowledge = 1 and features.knowledgeSync = 1. Keep rendering static. Bundle klozon.yaml and transfer the same reviewed public snapshot, then follow the [knowledge sync procedure](../../klozon-growth/references/knowledge.md) in the target profile. Neither a build nor queued work proves vector readiness.

## Reviewed changes

Verify operationContract 3 and changes 1, then confirm migration 0018_runtime_indexes. Choose one environment throughout. Start with `klz change plan revise --gate --format json`. Inspect the actual diff and trust the frontend scripts before checking. Keep the pnpm lockfile and offline dependencies ready. Run `klz change check revise --format json` under change:check. This builds two independent temporary SQLite sites. Test the actual target dialect and services separately.

Use `klz change list --format json` and `klz change verify <id> --format json` to compare hashes. An independent change:approve identity reviews paths, candidate, delivery files, target, pending effects and costs. Preview every decision. Execute with the exact digest only after authorization. The deployer needs change:apply, source and input read permissions and a distinct identity from the reviewer.

```sh
klz change approve <id> --dry-run --format json
klz change approve <id> --confirm <digest> --format json
klz change apply <id> --dry-run --format json
klz change apply <id> --confirm <digest> --format json
klz change verify <id> --out ./approved --format json
```

Switch during a maintenance window. Never regenerate the approved package. Confirm the target service and rendered pages independently. For reversal, obtain separate `klz change approve <id> --rollback --dry-run` approval followed by the confirmed decision. Preview `klz change rollback <id> --dry-run` and execute with the returned digest only after approval. Verify into a fresh output directory. Database and external actions need separate recovery. A lock remaining after interruption requires operator reconciliation.

## Plan and recover

Use `klz doctor --intent deploy -e test --format json` for the intended target profile. Run `klz check --profile release` on reviewed code. It executes module fixtures, including user scripts. Validate actual responses and rendered pages after deployment. Code updates exclude business tables by default. In the target workspace review the relevant plan. For published content use a clean seed directory. Protect backups as private customer data.

```sh
klz deploy plan -e test --format json
klz deploy plan --content ./seed -e test --format json
klz deploy backup --out ./backup-01 --format json
klz deploy plan --in ./backup-01 -e test --format json
```

Make the backup on the source. Transfer it only to an authorized destination. Migrate an independent target with the same site name and separate credentials first. Inspect pending migrations, conflicts, counts and data.ready. After approval run `klz deploy restore --in ./backup-01 -e test --confirm <digest> --format json` using the reviewed target and conflict policy. Reject changed inputs and obtain a new plan. Verify actual orders, amounts, stock, content, media and site behavior before traffic cutover. Retain the original code and database for rollback. Restoration merges records and does not remove unrelated target rows. System tables and revision history are excluded. Object storage requires separate synchronization.

## Optional site services

Run the service-specific migrations separately on a fresh, bootstrapped destination before restoring service records. Stop and reconcile legacy data if the ledger is incompatible. A content bundle carries no executable side services or provider credentials. For the e-commerce template run the independent klz-shop binary, set SHOP_API_URL only on the frontend server and direct the merchant callback to the service. Verify payment readiness on its own origin. See the service README in klozon-modules/services/commerce for the deployment and key requirements.

## Migration and Build

```bash
klz db migrate --format json
klz template check --manifest ./template.manifest.json --format json
```

`klz db migrate` without `--migrations-dir` applies only the engine's embedded
migrations and requires `db:migrate`. Adding `--migrations-dir` switches to the
site-local tier (`db:migrate:local`, or `db:migrate:local:production` in
production mode) and applies the engine-table guard. See
[db-permissions.md](db-permissions.md) before planning any local migration.

After migration and contract validation pass, build the production frontend into `<workspace>/dist` and preview it before deployment:

```bash
# Build production artifacts into <workspace>/dist (inline env vars from .env or .env.<env>)
klz build
klz build -e prod

# Preview the built <workspace>/dist output locally (or add --no-api for static-only preview)
klz preview -e prod
```

If you need custom frontend scripts, run `typecheck`, tests, and `build` from the current frontend site's `package.json`.

```bash
klz route check --format json
```

`klz route check` validates every `routes/*.yaml` contract and every step SQL — static whitelist plus `EXPLAIN` preflight — and exits non-zero when anything is invalid. Loading is fail fast: one invalid route makes `klz serve` refuse to start, and no partial route set is ever registered, so run this gate in CI and before every deployment instead of discovering the problem at startup. The routes directory defaults to `<workspace>/routes`; override it with `--routes-dir` or `KLZ_ROUTES_DIR`. See [declarative-routes.md](declarative-routes.md).

## Service and Smoke Checks

```bash
klz serve --host 127.0.0.1 --port 8080
```

After startup, make requests using actual site content:

```bash
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/singletons/site_config?site=<site>'
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/search?site=<site>&q=<keyword>&types=product,page'
curl --fail-with-body 'http://127.0.0.1:8080/'
```

The root URL checks the engine only. Validate each optional service separately and never point its credentials at the content API.

## Write Audit Trail

Every non-safe method under `/api/v1/*` is audited by the write-audit middleware: `allowed`, `denied` and `failed` rows land in `audit_logs` together with the permission label. Safe methods such as `GET` produce no write audit. Endpoints that audit themselves — the three media routes — are skipped so nothing is double-counted.

Declarative routes are the exception on the success path: a successful `/api/v1/ext/*` write writes exactly one `allowed` row **inside** the route transaction, so the middleware records only non-2xx responses. A rolled-back route therefore leaves no `allowed` row, while a denied or failed request still does. When reconciling audit evidence, do not expect two rows for one successful business write.

## Runtime Configuration

Engine runtime parameters come from an embedded `config.yaml`. Precedence is **flag > `KLZ_*` environment variable > external file pointed to by `KLZ_CONFIG` > embedded default**, and out-of-range values are rejected at startup. Tokens, API keys and S3 secrets are never read from the YAML file — supply them through the environment or a flag, and never commit a `config.yaml` that contains credentials.

## Cache Headers and Query Contract

Cacheable GET responses derive `Cache-Control` from the server's `--cache-ttl`: `max-age` is the TTL in whole seconds and `stale-while-revalidate` is half of it, rounded down and omitted when it would be 0. Non-cacheable and error responses stay `no-store`. Raising `--cache-ttl` therefore also widens the CDN window — verify the reverse proxy and CDN agree with the configured value instead of assuming a fixed 60s.

Single-record endpoints (`/api/v1/contents/<type>/<slug>` and `/api/v1/singletons/<type>`) reject `sort`, `page`, `pageSize`, and `filter[...]` with `400 INVALID_QUERY`. Only `site`, `fields`, and `include` are accepted. A smoke check that appends a filter to a detail URL is a contract violation, not a silent no-op.

Cache keys include only the parameters the endpoint actually consumes, so tracking parameters such as `utm_source` do not fragment the cache; `site` missing, empty, and explicitly `default` normalize to the same key.

Production release also requires production API addresses, session secrets, backups, and rollback configuration for the target platform. Make these external changes only for a user-specified platform with appropriate authorization.

Enable strict contract locking consistently through `--strict` or `KLZ_STRICT=true`. This mode loads contracts only from workspace `schemas/` and `views/`, ignores `--schema-dir`, `--views-dir`, `KLZ_SCHEMA_DIR`, and `KLZ_VIEWS_DIR`, and rejects directories/files writable by group/other users, symbolic links, and `klz new`. Before deployment, ensure contract files belong to a trusted account with restricted permissions (typically directories `0755`, files `0644`) and parent directories cannot be replaced by untrusted users. This protection does not defend against actors with database write access, database credentials, or host root privileges; deployment isolation must address those risks.

## Multiple Sites and Isolated Workspaces

- **Start with a specific site directory**: When sites coexist or databases/contracts are outside default paths, explicitly pass `--db` and `--schema-dir`:
  ```bash
  klz --db /path/to/<site>.db --schema-dir /path/to/schemas/<site> serve --host 127.0.0.1 --port 8080
  ```
- **Reverse proxy and process management**: Manage `klz serve` in production with `systemd`, `pm2`, or `docker`, behind an Nginx/Caddy reverse proxy. Never expose `*.db`, `data/`, or `schemas/` beneath a static site root.

## Cloudflare Containers and D1

For a CLI with features.cloudflareDeploy = 1, prefer one-command rehearsal. Use an existing Pages project plus a same-name D1. Store mode: cloudflare and project in deploy.envs.prod. When deploy is absent initialize it with `klz deploy init --mode cloudflare --project <name>`. Keep the frontend export in the template and the proxy, Dockerfile, database bridge and operational scripts in the engine. Do not add a site deployment folder.

```sh
klz deploy -e prod --dry-run --format json
```

Use --out with a fresh directory for operator files. Inspect project, Worker, D1 UUID, table count, checks, missing and readyToPublish. A passing local rehearsal is not production readiness. Check the Workers Paid requirement separately. Never create a paid resource, initialize a production database, grant a runner or publish content from a rehearsal. The optional klz:rehearse script must only exercise the isolated local listener. For a real release obtain explicit authorization for the reviewed digest and cost, then replace --dry-run with --confirm <digest> and omit --out. A redeploy can change the Worker before Pages, so inspect partial failures before retrying.

For manual packaging require klz 1.1.2 with features.d1 and features.cloudflareContainers equal to 1. Keep local development on SQLite. Use one D1 database per site and environment. Review existing deploy profiles before editing klozon.yaml. Generate the API bundle from an approved Linux AMD64 binary. Build Pages separately.

```sh
klz deploy init --mode cloudflare
klz deploy bundle --mode cloudflare --worker <name> --d1-name <database> --d1-id <uuid> --bin <linux-klz> --skip-build --out <directory>
```

Skip init when deployment settings already exist. Omit the UUID only for local checks. Verify the DB binding, Worker name and exports in wrangler.jsonc. Run `wrangler deploy --dry-run` in the generated backend directory. Keep the operator files private. The API container uses a private d1.internal intercept and short-lived bridge identity. Use a separate Worker-only KLZ_SERVE_TOKEN for the API identity, with system:admin only after platform approval. Do not share it with the workflow runner.

For an isolated test, copy operator.jsonc, operator.mjs and d1.mjs into a private directory. Configure a random KLZ_D1_TOKEN (32+ characters) and KLZ_LOCAL_OPERATOR=enabled in its protected .dev.vars. Run `wrangler dev --local --ip 127.0.0.1 --port 8799 --config operator.jsonc`. Use KLZ_DB_DRIVER=d1, KLZ_DB=http://127.0.0.1:8799 and the matching bridge token only in the target operator profile. Never expose this SQL endpoint publicly. Use the same database UUID and local persistence path. For a real remote binding use remote: true in the operator D1 binding and omit --local only after authorization. Never deploy the operator or use --remote. Stop it after use.

Confirm the target before bootstrap, migration, content imports or knowledge sync. Run deploy plan, module test and workflow check under the appropriate profile. Review the knowledge digest, then check pending jobs, FTS and hybrid results. Keep all database writes within the engine. D1 commits are generation-guarded atomic batches. Conflicts invalidate the whole transaction. Check uncertain outcomes before retries. The working copy loads site data into container memory, so measure cold starts and memory against the target database. Prefer PostgreSQL for large or write-heavy workloads.

## Cloudflare environment sync

Check `features.deployEnvSync = 1`. Preview with `klz deploy env sync -e prod --provider cloudflare --pages-project <project> --worker <worker> --dry-run --format json`. Select only existing targets. Supply CLOUDFLARE_ACCOUNT_ID in the process. The exact Worker name selects the backend independently of the Pages profile. Check the model endpoints against their credentials in the named profile. Secrets come only from .env.<env>.local. Never copy a development .env or a deployment token to Pages. Pages receives the API origin and optional proxy secret. Only the backend Worker receives model settings and the workflow credential. Its Durable Object must pass them to the container at startup.

After explicit authorization, supply CLOUDFLARE_API_TOKEN in the process and replace --dry-run with --confirm <digest>. Worker updates precede Pages updates and can take effect independently. Check each result before retrying. Redeploy Pages and restart the affected container only when authorized.

## Production Deployment Configs & Bundles (`klz deploy`)

Persist per-environment deployment settings in `klozon.yaml` (`deploy:` and `deploy.envs.<env>`) via `--save`, and reuse `-e <env>` for staging/test vs production builds and bundles:

```bash
# 0. Existing workspaces without a deploy section in klozon.yaml can initialize the skeleton first:
klz deploy init --dir . --mode pm2

# 1. First-time setup: save test & prod profiles into klozon.yaml (pass --target-dir for Linux paths)
klz deploy export -e test --mode pm2 --target-dir /opt/sites/<site>-test --domain test.example.com --save
klz deploy export -e prod --mode pm2 --target-dir /opt/sites/<site> --domain example.com --save

# 2. Build frontend + package configs, contracts (schemas/views/routes/sql), and dist into a clean artifact
klz deploy bundle -e test --archive --force
klz change verify <id> --out ./approved-release -e prod --format json

# 3. On the target server, initialize DB/migrations and issue KLZ_TOKEN into .env.<env>.local (idempotent)
klz deploy bootstrap --dir /opt/sites/<site> -e prod

# Export raw embedded templates to customize for newer PM2/Caddy/Docker versions or custom runners
klz deploy templates --out ./my-deploy-templates
klz deploy export --mode pm2 --template-dir ./my-deploy-templates --out ./deploy-out
```

Key behaviors:
- `klozon.yaml` precedence: `CLI flags > deploy.envs.<env> > deploy.* > dev.*`. New sites omit deployment profiles. Use `klz deploy init` when profiles are needed. When passing `-e <env>`, the CLI loads only `.env.<env>` then `.env.<env>.local` (without inheriting `.env` or `.env.local`), keeps deployed credentials in `.env.<env>.local` and falls back to `deploy-<mode>-<env>` when `outDir` is unset.
- Use `klz change verify <id> --out <new-dir>` for the approved release. `klz deploy bundle` creates an unreviewed build for local checks. Real environment files are excluded, including named profiles. Inject credentials independently at the target.
- `klz deploy bootstrap -e <env>` is idempotent on the server: it reads `.env*` overlays, initializes/migrates the database, and writes the issued `KLZ_TOKEN` (plus missing DB keys) into `.env.<env>.local` (`.env.local` when `-e` is omitted, `0600`), never modifying `.env.<env>` or overwriting an existing `KLZ_TOKEN`. Agents must not read or echo raw `KLZ_TOKEN` values from `.env.*.local` during deployment or troubleshooting (leave them for server runtime processes only).
- `--target-dir` (default `--dir`): remote/server directory written in POSIX `/` form; when set, `--bin` defaults to `klz` (or `/usr/local/bin/klz` for `systemd-caddy`).
- `--template-dir`: overrides embedded templates; any subdirectory name is accepted as `--mode` (include `NEXT_STEPS.tmpl` to customize the returned startup instructions).

## Content and Media Migration (Local to Production)

Never replace a live `*.db` file directly — doing so overwrites production `users`, `orders`, `payments`, `agents`, and `api_tokens`. Migrate curated content and media declaratively after `klz deploy bootstrap`:

```bash
# 1. Export clean records + local media into a portable bundle (filter out local drafts/test noise)
klz content export --dir ./seed --status published --with-media

# 2. On the target environment (local or s3 media storage), preview then upsert idempotently
klz content apply --dir ./seed --upload-media --publish --dry-run
# After reviewing the plan and obtaining explicit confirmation
klz content apply --dir ./seed --upload-media --publish
```

Key behaviors:
- `content export --with-media` copies referenced local media files into `<dir>/media/<key>` and rewrites `media: true` fields in `<type>.json` to `./media/<key>`.
- `content apply --upload-media` preserves `<key>` from `./media/<key>` on first upload and skips re-uploading when `media_assets` already has a `ready` asset with matching `site`, `key`, and `size_bytes` (`reused: true`), keeping repeated runs idempotent with zero false diffs.
- If you already synced local `media/` directly to the server or S3/R2 bucket root (same `<site>/<yyyy>/<mm>/...` keys), export without `--with-media` and apply without `--upload-media`.

## Full Site Data Bundle Migration (`klz data export / import`)

Check `klz data import --help` before migrating. Require a build with this command. The examples use the prod profile for KLZ_DB and KLZ_TOKEN. Verify the destination before writing. Conflict modes apply to table rows only. Content is merged by type and slug. Media uploads precede the database transaction.

When migrating a site's complete non-system business data (contents, media, site-owned tables from local migrations, and built-in business tables) across SQLite, MySQL, and PostgreSQL, use `klz data` instead of copying raw `.db` files or SQL dumps:

```bash
# 1. Export all non-system business data + local media (NDJSON + contents/ + manifest.json)
klz data export --site my-site --out ./bundle --with-media

#    Add --include-system only for full-environment migration including agents/tokens/roles/audit
# klz data export --site my-site --out ./bundle --with-media --include-system

# 2. Ensure target DB schema is up to date (data import enforces appliedMigrations)
klz db migrate --db-driver postgres -e prod --migrations-dir ./migrations

# 3. Preview conflicts and row counts, then import atomically in a single transaction
klz data import --in ./bundle --site my-site --db-driver postgres -e prod --dry-run
klz data import --in ./bundle --site my-site --db-driver postgres -e prod --on-conflict fail
```

Key behaviors:
- **Table classification**: `contents` and `media_assets` delegate to the `content export/apply` pipeline (schema-validated and idempotent). All other non-system business tables are exported as dialect-neutral `tables/<table>.ndjson` in foreign-key topological order.
- **System & structural isolation**: Local revision history (`content_revisions`) is never transported. Structural/derived tables (`schema_migrations`, `contents_fts*`, `sqlite_*`) are never exported or imported. System tables (`rbac_roles`, `agents`, `api_tokens`, `bootstrap_state`, `audit_logs`, `klz_meta`, `events_outbox`, `content_embeddings`) are excluded by default and rejected on import unless `--include-system` is explicitly passed.
- **Conflict strategies & permissions**: `--on-conflict` supports `fail` (default), `skip`, and `upsert`. `data:export` and `data:import` are platform-level permissions (default `admin`-only; granting to non-`admin` agents requires `--allow-platform`).

## Outbox Event Dispatch and Webhooks

After startup, `klz serve` automatically polls `events_outbox` in the background (2s default interval), triggering query-cache invalidation (in-memory by default, or distributed Redis/Valkey cache with `content.*` / `site.*`) and Webhook delivery. On `SIGINT` or `SIGTERM`, it waits for the current batch before closing the database.

## Media Storage and Distributed Cache Configuration

`klz serve` defaults to process-local caching and local-disk media storage (`./media`, serving `GET /media/{key...}`). Configure alternatives through flags or environment variables:

- **Distributed cache (Redis / Valkey)**: Pass `--cache-redis-url redis://host:6379/0` (or `KLZ_CACHE_REDIS_URL`) for shared multi-instance caching and tag-based `UNLINK` invalidation by `site:type`.
- **Media storage and WebP**:
  - Local mode (default): `--media-storage=local`, `--media-dir=./media`, `--media-webp=true|false` (CGO-free pure-Go WebP transcoding switch), and `--media-max-upload-mb=10`.
  - S3/R2-compatible mode: `--media-storage=s3` with `--media-s3-endpoint`, `--media-s3-region`, `--media-s3-bucket`, `--media-s3-access-key`, and `--media-s3-secret-key`; private deployments such as MinIO can add `--media-s3-path-style`.

Manual inspection or one-time dispatch requires `system:admin`:

```bash
klz events list --pending --format json
klz events dispatch --once --format json
```

Declare Webhook subscriptions in the target site's `site_config.payload.webhooks` array (`event_type`, `url`, and `secret`). Delivery uses `POST` with a 5s timeout and headers `X-Klz-Event`, `X-Klz-Delivery`, and `X-Klz-Signature: sha256=<hex>` (HMAC-SHA256 over the raw body). Non-2xx responses and timeouts record `last_error` and retry with exponential backoff without blocking later events.

## Failed event delivery

Consumers sharing one database claim leased events. Configure shared Redis for cross-process cache invalidation. The default lease is 60s (KLZ_EVENTS_LEASE_DURATION). Deduplicate incoming webhooks by X-Klz-Delivery. A crash after remote acceptance and before the local receipt may cause redelivery.

```sh
klz events list --dead --format json
klz events replay --id <id> --dry-run --format json
```

After operator approval use --confirm instead of --dry-run. Requeue only the specified dead letter. Check the cause and delivery logs afterward. Successful subscriber receipts are retained.

## Operational disaster recovery

Require recovery 1 and migration 0018_runtime_indexes. Coordinate a consistent maintenance window. Ordinary deployment backup excludes live workflow state. Use a separately authorized system:admin operator for private snapshots and retain the original trusted manifest separately. Store these artifacts encrypted outside the deployment tree.

```sh
klz deploy backup --operations --out ./ops-snapshot --format json
klz deploy plan --operations --in ./ops-snapshot --format json
klz deploy restore --operations --in ./ops-snapshot --confirm <digest> --format json
klz deploy archive --in ./ops-snapshot --before <RFC3339> --dry-run --format json
```

Use only an isolated migrated target with the same site and empty operational tables. Verify external objects, identities, approval history, provider receipts and restored counts before switching traffic. Outbox, audit, old approvals, task leases, poll status and release records are retained for offline reconciliation. Never reinsert them into active dispatch. Restore leaves the site paused and schedules disabled. Recover unfinished work as the original Agent with workflow:recover, workflow:run and explicit unrestricted type scope. Stop if not authorized. Archive compacts old payloads and history. Verify retention requirements and obtain separate explicit approval before confirming it.
