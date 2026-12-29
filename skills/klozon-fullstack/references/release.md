# Release Commands

For workspaces with optional knowledge.sources in klozon.yaml, verify features.workspaceKnowledge = 1 and features.knowledgeSync = 1. Keep rendering static. Bundle klozon.yaml and transfer the same reviewed public snapshot, then follow the [knowledge sync procedure](../../klozon-growth/references/knowledge.md) in the target profile. Check features.retrievalModes first. For fulltext verify zero embedding candidates and test actual search results. Only opt-in modes require vector readiness checks. Neither a build nor queued work proves vector readiness.

## Rendering and packaging

Frontend code, SSR, middleware, build and packaging scripts, and static exporters must never connect directly to a database, even for read-only access. This applies to `klz:pages` and custom hooks. Use the official SDK or documented `klz serve` API with the injected site and API URL. Only the backend needs the database connection. Keep admin credentials, private snapshots and drafts out of public output.

Review the data access path and compare published API records with rendered pages and the staged export. Verify the frontend works without database access. For static Astro exports, check that `/sitemap.xml` returns XML containing the expected canonical URLs. If the target cannot support the site, report the specific blocker and request approval before changing the architecture, adding infrastructure or replacing the release process.

## Release-aware sites and documentation

When a site publishes installation commands or a template catalog, prefer the matching verified public distribution. Compare the stable CLI runtime identity, npm Starter integrity, template archive digests, SDK versions and operation discovery. Independent SDKs and site modules retain their own versions. Never use the site’s local starter provenance to choose public recommendations.

For klozon-official follow docs/release-sync.md from the website checkout. Run `python3 -B scripts/sync_release.py --check --smoke`. On drift stage a complete reviewed proposal, use isolated tests, and keep deployment and knowledge writes separate. Schedule only read-only release detection with private review artifacts. Never infer approval from automation. Review new flags, supported locale and sample modes, role and media permissions, render origins and any changed workflow prompts. Do not start a deployment or paid embedding refresh as part of version discovery.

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

Run the service-specific migrations separately on a fresh, bootstrapped destination before restoring service records. Stop and reconcile legacy data if the ledger is incompatible. A content bundle carries no executable side services or provider credentials. For ecommerce-store use [payments.md](payments.md) to verify the SSR adapter, site routes, scoped credentials and callbacks. SHOP_API_URL belongs only to sites still pinned to legacy klz-shop.

## Migration and Build

```bash
klz db migrate --format json
klz template check --manifest template/template.manifest.json --format json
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

## Cloudflare Pages only

For a static frontend check `klz version --format json` for features.cloudflarePagesOnly=1. On older binaries report the missing capability. Inspect the current workspace and the existing Pages project name. Preserve local SQLite, existing deployment profiles and private credentials. Skip host, Worker, database, R2, billing and environment-sync steps. Do not use --prepare, --database or --resume.

1. For an absent or blank prod target, replace my-site below with the verified project name. Preview the config first. Only after approval repeat without --dry-run. Do not force an overwrite.
2. Check the frontend's build and export scripts. A static dist/index.html or dist/pages/index.html is supported. A klz:pages package script can write dist/pages/index.html after the normal build. The Astro fallback renders public routes without an API proxy. Review data, images, external services and forms. Keep credentials, drafts and server files private.
3. For package-only delivery, use the offline command with --out and a fresh directory. Provide the directory and stop. No Wrangler login, upload or confirmation digest is required.
4. For an online preview, reuse Wrangler login. Without --out the dry run reads only the existing Pages target and caches a local static package. Check project, domain, branch, pagesFiles, readyToPublish and digest. Stop at the preview unless explicitly authorized to publish that exact release. Only then use --confirm with its digest. Verify the homepage and release marker. Re-preview after changes.

```sh
klz deploy init --mode pages-only --project my-site --dry-run --format json
klz deploy init --mode pages-only --project my-site --format json
# Offline export only
klz deploy -e prod --dry-run --out ../pages-export --format json
# Online preview only
klz deploy -e prod --dry-run --format json
# Separate approval required
klz deploy -e prod --confirm <digest> --format json
```

## Cloudflare Containers with D1, Supabase, Neon or MySQL

Check `klz version --format json` and the actual `klz help --format json` flags. Require features.cloudflareDeploy and cloudflareDatabase at 1. Check cloudflarePrepare, cloudflareMySQL, cloudflareR2, astroPages, deployMigration and deployResume at 1 before using those paths. A missing feature requires a capable executable. Never silently change the provider, upgrade a system CLI or switch credentials.

Ask one missing question at a time in the user’s language. Reuse the workspace and previously selected region. Recommend a cloud server in China and Cloudflare for global sites. Keep local development on SQLite. Ask whether to publish or only create a package. A Cloudflare container connects to D1, Supabase, Neon or MySQL 8 without an extra VPS. Check the selected template’s public output and API routes. Built-in Astro export runs the template’s handler against the temporary local API and emits static public pages plus a private API adapter. A custom export takes precedence. Check forms and any commerce or external payment services individually.

`--database d1|supabase|neon|mysql` overrides deploy.envs.prod.database.provider. The corresponding driver is d1, postgres, postgres or mysql. D1 is the default. Preserve existing profiles and the actual selected Worker. Initialize only an absent or blank profile. Preview init with --dry-run first. Omit --r2-bucket if media storage is not requested.

```sh
klz deploy init --mode cloudflare --project my-site --database mysql --r2-bucket my-site-media
```

### Package only

Do not request cloud sign-in, SSH or production credentials. Confirm the domain. Choose a fresh directory outside the frontend build. Use the selected provider in place of mysql.

```sh
klz deploy bundle --mode cloudflare -e prod --database mysql --domain www.example.com --with-pages --archive --out ../release-01 --format json
```

The engine must obtain a verified Linux AMD64 runtime before a Cloudflare or Docker bundle succeeds. For offline or development builds pass a reviewed --bin or KLZ_LINUX_BIN. For configuration files alone use deploy export. Use --skip-build only for a verified current build. Confirm databaseProvider, bin/klz, release.json, DEPLOY.md, pages/index.html and the proxy. Use --with-pages for the whole site. Never upload backend assets to Pages. Keep the archive private. D1 alone has private operator files. Placeholder UUIDs must be replaced before use. Give the user the package path and the included deployment guide and stop.

### Direct deployment and first launch

1. Check the build, Docker, existing Pages project, Worker, cost and account. Reuse Wrangler access. If needed guide the user through `wrangler login` in their browser. For noninteractive use explain the required permissions, then guide private process setup of CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN. Never ask the user to paste a token, DSN or private key into chat. Verify completion without echoing secret values.
2. D1 needs no user-provided database secret. If the database is missing, the preparation plan can request its creation. For Supabase or Neon, have the user configure KLZ_POSTGRES_URL in .env.prod.local from the Connect panel. Use a provider hostname, encoded credentials and TLS. Check direct or session pooler reachability for Supabase and direct or pooled endpoints for Neon. For MySQL 8, set KLZ_MYSQL_URL privately in mysql:// format with tls=true. A hosted instance and a dedicated database must already exist. Check the backend identity, migration privileges, connection limits and network. Only the backend Worker receives the runtime DSN. Keep operator KLZ_TOKEN, KLZ_DB and all credentials out of artifacts and frontend code.
3. For media, --r2-bucket or deploy.envs.prod.r2Bucket selects a native MEDIA binding. storage: r2 defaults to the project name plus -media. Confirm the exact bucket and billing before creation. Server uploads use a temporary container capability. No S3 keys are required for the native path. Browser presigned uploads use a separately configured S3-compatible service.
4. For a fresh site or preparationRequired, review a separate preparation digest. Verify the project, target, costs, engine/site/module migrations and the site-scoped system:admin startup grant. Obtain explicit approval before using --confirm. If reviewAgain is true, re-discover the new D1 UUID and review initialization separately. For nonempty targets, require the original authorized private profile and a backup. Never reset identities on a new machine. For a new D1 with no Worker or managed identity, check whether the plan explicitly preserves a prefilled API token. After approval, the CLI verifies the database is empty, preserves the old value as KLZ_PREVIOUS_SERVE_TOKEN and issues a fresh identity.

```sh
klz deploy -e prod --database mysql --prepare --dry-run --format json
klz deploy -e prod --database mysql --prepare --confirm <preparation-digest> --format json
```

The engine initializes empty targets and generates the API identity and proxy secret in the private profile. Preserve the 0600 file and back it up privately. Do not ask beginners to generate KLZ_SERVE_TOKEN or KLZ_SUPPORT_PROXY_SECRET. Confirm support workflows, model access and content imports separately. Never put production database credentials into a rehearsal.

### Switch database safely

Use separate profiles and Workers. Confirm both dedicated databases and stop concurrent writes. Get permission to snapshot private data. The preview creates private non-system snapshots and detects conflicts. Review preview.ready, record counts, content updates, source and target. Use a fresh output directory, then the same directory for confirmation.

```sh
klz deploy migrate --from prod -e production --out ../transfer-01 --dry-run --format json
klz deploy migrate --from prod -e production --out ../transfer-01 --confirm <migration-digest> --format json
```

The CLI checks snapshot drift, applies the reviewed import once and saves an after snapshot. Verify business records before switching traffic. Retain source, before and after snapshots. Media objects, system identities and operational histories require separate handling. Reconcile interrupted or uncertain outcomes before any new preview.

### Release and verify

Repeat the same provider, project, Worker and bucket during preview and confirmation. Development builds need a matching --bin. A release rehearsal uses isolated Wrangler D1 or disposable Docker postgres:16 / mysql:8.0. SQLite module fixtures run in the local release check. Validate actual site migrations from migrations/postgres/ or migrations/mysql/ and check the corresponding SQL routes, contracts and enabled services. Do not infer production connectivity from local verification.

```sh
klz deploy -e prod --database mysql --dry-run --format json
klz deploy -e prod --database mysql --confirm <release-digest> --format json
```

Review missing, preparationRequired, deferredChecks, readyToPublish, target, billing and release digest. Wait for explicit approval. Never reuse preparation or migration digests for release. Inspect verified, the public version, homepage, same-origin API and media routing. Check the actual custom domain, real images, forms, payments and AI separately. The Worker can change before Pages. On interruption check live state, then use the same --confirm digest with --resume and the original local cache. A completed Pages upload only needs public re-verification. A changed target or artifact needs a fresh preview. Restoring code does not restore data.

### D1-only operator and backend bundle

Require features.d1 = 1. Verify one D1 per site and environment. For a separate backend package:

```sh
klz deploy bundle --mode cloudflare --worker example-api --d1-name example --d1-id <uuid> --skip-build --bin /path/to/linux-amd64/klz --out ../backend-01
```

For an isolated test, copy operator.jsonc, operator.mjs and d1.mjs into a private directory. Configure a random KLZ_D1_TOKEN (32+ characters) and KLZ_LOCAL_OPERATOR=enabled in its protected .dev.vars. Run `wrangler dev --local --ip 127.0.0.1 --port 8799 --config operator.jsonc`. Use KLZ_DB_DRIVER=d1, KLZ_DB=http://127.0.0.1:8799 and the matching bridge token only in the target operator profile. Never expose this SQL endpoint publicly. Use the same database UUID and local persistence path. For a real remote binding use remote: true in the operator D1 binding and omit --local only after authorization. Never deploy the operator or use --remote. Stop it after use.

Confirm the target before bootstrap, migration, content imports or knowledge sync. Run deploy plan, module test and workflow check under the appropriate profile. Review the knowledge digest, then check pending jobs, FTS and hybrid results. Keep all database writes within the engine. D1 commits are generation-guarded atomic batches. Conflicts invalidate the whole transaction. Check uncertain outcomes before retries. The working copy loads site data into container memory, so measure cold starts and memory against the target database. Prefer PostgreSQL for large or write-heavy workloads.

## Cloudflare environment sync

Check `features.deployEnvSync = 1`. Select the same --database as the target profile. For managed PostgreSQL, verify features.cloudflareDatabase = 1. Only a matching Worker may receive the selected KLZ_POSTGRES_URL or KLZ_MYSQL_URL. The operator DSN is excluded. Preview with `klz deploy env sync -e prod --provider cloudflare --pages-project <project> --worker <worker> --dry-run --format json`. Select only existing targets. Supply CLOUDFLARE_ACCOUNT_ID in the process. The exact Worker name selects the backend independently of the Pages profile. Check the model endpoints against their credentials in the named profile. Secrets come only from .env.<env>.local. Never copy a development .env or a deployment token to Pages. Pages receives the API origin and optional proxy secret. Only the backend Worker receives model settings and the workflow credential. Its Durable Object must pass them to the container at startup.

After explicit authorization, supply CLOUDFLARE_API_TOKEN in the process and replace --dry-run with --confirm <digest>. Worker updates precede Pages updates and can take effect independently. Check each result before retrying. Redeploy Pages and restart the affected container only when authorized.

## Production Deployment Configs & Bundles (`klz deploy`)

Persist per-environment deployment settings in `klozon.yaml` (`deploy:` and `deploy.envs.<env>`) via `--save`, and reuse `-e <env>` for staging/test vs production builds and bundles:

```bash
# 0. For empty or absent targets, preview host initialization with --dry-run first:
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
- `klozon.yaml` precedence: `CLI flags > deploy.envs.<env> > deploy.* > dev.*`. New sites reserve test and prod with empty mode and project fields. Use `klz deploy init` when profiles are needed. When passing `-e <env>`, the CLI loads only `.env.<env>` then `.env.<env>.local` (without inheriting `.env` or `.env.local`), keeps deployed credentials in `.env.<env>.local` and falls back to `deploy-<mode>-<env>` when `outDir` is unset.
- Use `klz change verify <id> --out <new-dir>` for the approved release. `klz deploy bundle` creates an unreviewed build for local checks. Real environment files are excluded, including named profiles. Inject credentials independently at the target.
- `klz deploy bootstrap -e <env>` is idempotent on the server: it reads `.env*` overlays, initializes/migrates the database, and writes the issued `KLZ_TOKEN` (plus missing DB keys) into `.env.<env>.local` (`.env.local` when `-e` is omitted, `0600`), never modifying `.env.<env>` or overwriting an existing `KLZ_TOKEN`. Agents must not read or echo raw `KLZ_TOKEN` values from `.env.*.local` during deployment or troubleshooting (leave them for server runtime processes only).
- `--target-dir` (default `--dir`): remote/server directory written in POSIX `/` form; when set, `--bin` defaults to `klz` (or `/usr/local/bin/klz` for `systemd-caddy`).
- `--template-dir`: overrides embedded templates; any subdirectory name is accepted as `--mode` (include `NEXT_STEPS.tmpl` to customize the returned startup instructions).

### Extended `deploy.envs.<env>` Fields, `overlay`, `static`, and Optional SSH Deploy

`klozon.yaml` supports backward-compatible optional fields under `deploy:` and `deploy.envs.<env>`:
- `provider`: target platform label (`aliyun-light`, `tencent-cloud`, `cloudflare`, `vps`, etc.); host modes include provider-specific manual guidance in `nextSteps` when SSH is not configured.
- `worker` / `d1Name`: explicit Cloudflare Worker and D1 database names (defaulting to `<project>-api` and `<project>`).
- `database`: `{ provider, driver, name }` metadata (`sqlite`, `mysql`, `postgres`, `d1`).
- `storage`: storage label (`local`, `oss`, `r2`).
- `mode: static`: frontend-only bundle exporting built static assets plus `static.manifest.json`, with no `bin/klz`, `.env.example`, or database configuration.
- `overlay`: site-specific injection applied before `release.json` digest calculation:
  - `workerEntry`: custom Worker entry (`src` or `src:dst`), updating `main` in `wrangler.jsonc` / `site.jsonc` for `cloudflare`.
  - `extraFiles`: extra files (`src` or `src:dst`); rejects path traversal, symlinks escaping the site root, and overwriting `release.json`.
  - `dockerIgnoreExtra`: deduplicated lines appended to `Dockerfile.dockerignore` / `.dockerignore`.

**Security boundary & optional SSH remote deploy (host modes: `systemd-caddy`, `pm2`, `docker`):**
- Never put `ssh*`, `password`, `privateKey`, or `token` fields in `klozon.yaml`; config validation rejects them immediately.
- Read SSH connection details strictly from `.env.<env>.local` / process env (`KLZ_DEPLOY_SSH_HOST`, `KLZ_DEPLOY_SSH_PORT`, optional `KLZ_DEPLOY_SSH_USER`/`KLZ_DEPLOY_SSH_KEY`), `~/.ssh/config` + `ssh-agent`, or CLI flags (`--ssh-host`, `--ssh-port`, `--ssh-user`, `--ssh-key`).
- `known_hosts` verification is mandatory by default (empty `SSH_KNOWN_HOSTS` is rejected). Verify and add unknown server fingerprints before connecting.
- Run `klz deploy -e <env> --dry-run` for a read-only remote probe (OS, `targetDir`, `pm2`/`docker`/`systemctl`) and `digest`, then `klz deploy -e <env> --confirm <digest>` to upload, extract, run `klz deploy bootstrap`, and restart the service. Without SSH, inspect bundleDir for the persistent package. With a real domain check verified and use --resume with the original digest after inspecting an interruption.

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

## SQLite ownership in Docker

Check `features.dockerSQLiteVolume=1`. Keep SQLite, WAL, SHM and bootstrap credentials together in the API service's named volume. Run CLI operations inside that service with `docker compose exec api klz`. Never open a live container database with a host tool, bind a host SQLite directory into Docker, or copy live database files. Shared VM filesystems may not coordinate file locks. Keep the Compose project name stable, retain volumes and create a backup with the CLI before upgrades.

For a legacy bind mount, stop writers and verify a backup with the sole remaining owner before migrating. If corruption is suspected, stop access and preserve the original database and sidecars for recovery. Never initialize over existing data. Use a separate volume and migrate through a reviewed business bundle. Re-provision credentials on the target and verify IDs, timestamps, media and record counts before cutover.

For the built-in Docker bundle run these commands in the extracted directory. Keep network database configuration private to the API service. Bootstrap inside the volume. When migrating into a new target, use the second bootstrap form instead of the first and review the import before writing. Keep the input bundle outside public media.

~~~sh
docker compose build
docker compose run --rm --no-deps api deploy bootstrap --dir /site
docker compose up -d
docker compose exec api klz site describe --format json
~~~

For the separate migration case, stage the exported bundle at content/incoming and start with an empty target.

~~~sh
docker compose run --rm --no-deps api deploy bootstrap --dir /site --skip-site-init
docker compose run --rm --no-deps api data import --in /site/content/incoming --site <site> --dry-run --format json
~~~

## Portable builds

- With `features.buildJSON=1` parse the single stdout envelope of `klz build --format json` and check the exit code. Progress goes to stderr. Verify the same SSR build against the backend APIs for SQLite, MySQL and PostgreSQL without changing frontend code.
- With `features.dockerSSR=1` the built-in Docker bundle supports Astro Node standalone with package.json and pnpm-lock.yaml. Configure the intended public origin before building. Keep backend credentials out of Node, Nginx and archives. For a reviewed local rehearsal run the unpacked Compose stack, test same-origin inquiries, reject cross-origin writes, and verify every sitemap URL, media and 404s. Do not assume a static file server runs SSR. Stop and report unsupported adapters before changing a template.

A Docker archive is a local packaging result. Check the matching Linux amd64 executable and use a fresh output directory. Configure the backend connection and scoped startup token only on the target after unpacking. Keep PUBLIC_SITE_URL aligned with the hostname allowed at build time. Use a database service address reachable from the API container. Never relay the database environment to the SSR container. An external database must already exist and be migrated.

## Full Site Data Bundle Migration (`klz data export / import`)

With bundleContentTimes=1, use a new export to preserve created_at, updated_at and published_at during data import. Historical bundles lack these values. Do not invent dates or make ordinary content patches depend on migration metadata. Compare record IDs, relations, media, ordered lists and timestamps on both sides before switching traffic.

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

For sites using `publishCheck`, verify `features.dockerModules=1` and `features.publishedChecks=1` on the host and Linux binary. Confirm module code and the optional provenance lock mount read-only on the API. Run the validator in the container after importing the private business bundle. Exercise the same archive on every target database, including revisions, media, runtime origin, localized URLs and an export comparison. Keep local evaluation assets private. An SSR project with a separate API must stop at a pages-only planning mismatch until hosting is reviewed.

## CLI 1.3.4 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.4 templates require klz 1.3.4 exactly. The framework SDK packages have their own version (1.2.1). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Workspace and content rules

- Check `requires.engine` and `requires.features` in klozon.yaml before loading contracts. Preserve the starter lock. Review the generated AGENTS.md section with `klz workspace sync --agents --dry-run --format json`. Keep custom policy outside managed markers. After reviewing changes use `klz workspace sync --agents --format json`.
- Use `immutable: true` for permanent payload identifiers. Never recycle a saved model index. Use `media: true` with `assetKind: image` or `assetKind: file` for managed references. Check site, MIME, ready status, draft references and publication graph. Explicitly review all publishCheck changes and verify stored rows before activation.
- SSR must use the configured runtime URL ahead of build-time defaults. Prefer scoped SDK projections. The documented GET /api/v1/content-revision?site=... returns data.revision for public SDK caches. Recheck after loading, evict on change or error, and bypass shared caching for private revision previews. Only an explicit mock opt-in during standalone development may load sample data.
- Require `features.workspaceRequirements`, `features.workspaceAgents`, `features.immutableFields`, `features.managedMedia`, `features.contentRevision` and `features.runtimeIdentity` for these operations. Use the matching runtime supplied by `klz deploy bundle --mode docker`. An explicit binary is an offline or test override. Never distribute the local candidate.

## Official 1.3.4 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.4 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.4 for base and blank and reads the v1.3.4 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.

## Live preview and release checks

Use the installed klz 1.3.4. The CLI supplies KLOZON_FRONTEND_PHASE to isolate dev, typecheck and build dependency caches. Preserve the template's phase-specific Vite cacheDir. With dev running, run checks and a build, then open a fresh browser context. Verify the page graphics, actual controls, console and resource responses. An HTTP 200 alone does not validate hydration.

Check features.retrievalModes before AI operations. For multilingual documentation, ai.retrieval.localizedKnowledgeOnly restricts language-qualified retrieval to tagged knowledge. Keep unqualified content queries separate. Verify reverse style lookups, long parameter combinations and numbered citations. Exercise the direct chat SDK and site proxy separately. Reject missing or mismatched terminal IDs, blank answers and interrupted streams without replaying a billed request.

When using a custom pnpm store, set the same absolute npm_config_store_dir for dependency installation and klz change check. Populate both lockfiles in a trusted workspace. The isolated install uses frozen dependencies offline and fails on a cache miss. Never forward registry tokens to a candidate.

## Docker runtime and integration tests

Read the actual feature flags in `klz version --format json`. Do not assume an installed patch has these capabilities.

- With `dockerRuntimeContracts=1`, verify read-only API mounts for the site's routes, SQL, workflows, connectors and referenced prompts. Check the unpacked bundle and the running workflow list. Do not fix missing files by mounting a developer checkout.
- With `dockerSSRLoopback=1`, standalone SSR uses the injected loopback API in the API container's network namespace. Keep the site origin check. Only a server-side workflow proxy may receive a separate site-scoped `KLZ_SUPPORT_TOKEN` at runtime. Keep admin, database and provider secrets out of Node and Nginx. Never publish resolved Compose settings.
- With `moduleFixtureDialects=1`, integration examples run in a fresh database per case. MySQL and PostgreSQL need local Docker. A failed fixture or unavailable engine blocks release verification. Never reuse the workspace connection or silently substitute SQLite.
