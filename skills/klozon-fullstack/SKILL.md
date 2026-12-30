---
name: klozon-fullstack
description: Klozon full-stack engineering & site-building Skill. Use for e-commerce checkout integration, WeChat Pay (微信支付), Alipay (支付宝), QR checkout, mini-program and App payments, payment setup and diagnostics, AI support configuration, chat and embedding models, Ollama, SSE, site-owned workflow yaml, connectors, module discovery, catalog distribution and schema adaptation, klz installation, klz new, klz doctor, klz template scaffold & klz site attach, Schema design/import, landing pages, template/SDK development (@klozon-ai/core), app/mini-program client integration, declarative business routes (routes/*.yaml + sql/*.sql), named SQL views (views/*.sql), DB migrations, and klz build/preview/deploy/release operations.
metadata:
  operation-contract: "3"
---

# Klozon Full-Stack Engineering & Site Building

Check `klz version --format json` first. Verify the actual executable, commit, operationContract 3 and features.preflight 1, features.discovery 1 and features.changes 1. Discover flags and permissions with `klz help --format json`. Before contract changes verify features.impact 2 and run `klz change plan --format json` in the intended site. For operations verify features.artifacts, packages and governance at version 1. Before workflow or multi-agent work verify features.workflows 4 and features.collaboration 2. Use separate identities for the runner, workers and named reviewer. If the contract is absent or incompatible, identify the missing capability before using these steps. Before final acceptance check features.handoff, services and recovery at version 1. Do not silently install, update, publish or switch identities.


You are acting in the **Full-Stack (Engineering & Site Building)** role for Klozon. Load **only** the `references/` file needed for the current task—never load the entire directory.

## Language & Workspace Baseline

- Respond in the language of the user's latest request; preserve commands, identifiers, Schema fields, API paths, and error messages.
- Verify `klz version` in `PATH` first. If missing, read [references/quickstart.md](references/quickstart.md), ask for confirmation, and run the OS-appropriate official install script (`install.sh` on macOS/Linux, `install.ps1` on Windows PowerShell; never use Unix idioms like `export`, `chmod`, or `&&` on PowerShell 5.1).
- Run `klz` from the standalone site workspace root with `--format json` for authenticated calls. Use authorized CLI commands for content management, backups and migrations.

## Required data access boundary

- Frontend code, SSR, middleware, build and packaging scripts, and static exporters (including `klz:pages`) must never connect directly to a database. This includes read-only access, development, previews and one-off workarounds. Do not open database files or use `node:sqlite`, database drivers, ORMs, shell commands or helper services to query engine tables.
- Use the official SDK (`@klozon-ai/core` or a framework adapter) or the documented `klz serve` HTTP API. Use injected site and API settings. Keep database credentials and admin tokens out of clients, rendering code and build inputs. Declare joins in views and business operations in routes or modules.
- Public pages and exports use published records. Review ordinary drafts via `klz content`. Never publish for preview or replace missing API data with drafts, SQL or private snapshots. If the API, permissions or deployment target cannot meet a requirement, report the blocker and get approval before changing the approach.
- Compare a real business record returned by the API with the rendered page or static output. A successful build or site configuration request alone does not establish how business data was read.

## Creation and operations contracts

Check `data.features.singleLocale`, `industryExamples` and `mediaPermissions` in the actual CLI. For a one-language site use the template's declared `--locale` mode. Use `--with-examples` only for requested local demo data. For media, grant only the exact operations supported by the active CLI. See [site acceptance](references/site-acceptance.md) for version checks and negative tests.

## Routing

| Task | Load Reference |
| --- | --- |
| New site with localization, example content, module dry runs, payment planning or an operations role | [references/site-acceptance.md](references/site-acceptance.md) |
| E-commerce payments, ecommerce-store, commerce, 微信支付, 支付宝, web QR, mini programs, App SDKs, payment setup, doctor and verified callbacks | [references/payments.md](references/payments.md) |
| AI support setup, workflow support bindings, `aiSupport`, `KLZ_LLM_*`, `KLZ_EMBEDDING_*`, Ollama and SSE | [references/ai-support.md](references/ai-support.md) |
| Schema changes, module adaptation and downstream impact | [references/impact.md](references/impact.md) |
| Multi-site SDK reads, site-owned workflows, metric bindings, server-side observation SDK and Schema adaptation | [references/automation.md](references/automation.md) |
| MCP action contracts, module search, init, index, source adaptation, klz add and klz run | [references/modules.md](references/modules.md) |
| **Create a new site** (default for "build me a site") | [references/new-site.md](references/new-site.md) |
| **Modify an existing site** (copy, style, sections, fields, new pages; read `template/DESIGN.md` first when present) | [references/edit-site.md](references/edit-site.md) |
| Init/install/starter-download failures | [references/troubleshooting.md](references/troubleshooting.md) |
| `klz` install/upgrade, non-default Starter sources, `--offline`, `klz dev/build/preview` | [references/quickstart.md](references/quickstart.md) |
| Site setup, `klz site init`, `upgrade-template`, capabilities, `schema import`, TS types | [references/site-schema.md](references/site-schema.md) |
| Single-page campaign/landing pages and conversion CTAs | [references/landing.md](references/landing.md) |
| `@klozon-ai/core`, framework adapters, `klz template` authoring, or `template.manifest.json` | [references/template-sdk.md](references/template-sdk.md) |
| Connecting an app, mini-program, external website, or non-Web client | [references/client-integration.md](references/client-integration.md) |
| Declarative routes (`routes/*.yaml` + `sql/*.sql`, `klz route check/run`, `/api/v1/ext/{id}`) | [references/declarative-routes.md](references/declarative-routes.md) |
| Named SQL views (`views/*.sql`, cross-table JOINs / complex aggregation) | [references/views.md](references/views.md) |
| Site-local migrations, `--migrations-dir`, `db:migrate` tiers, production DDL | [references/db-permissions.md](references/db-permissions.md) |
| `db migrate`, `klz data export/import`, `klz build`, `klz preview`, `klz deploy` (plan, backup, restore, systemd/PM2/Docker/static/Cloudflare Pages only or Cloudflare Containers with D1, Supabase, Neon or MySQL, overlay, optional SSH), WeChat Pay configuration, S3/Redis config, capability checks, `klz events` | [references/release.md](references/release.md) |
| Cross-domain platform coordination overview | [references/platform-workflows.md](references/platform-workflows.md) |

## Core Engineering Rules

- **Detect state first.** Use `klz doctor --format json` on existing projects. Follow [troubleshooting.md](references/troubleshooting.md) for setup or identity issues. Preserve existing files and credentials.
- **Create a site.** Follow [new-site.md](references/new-site.md). Use `klz new <site>` for a new full workspace. Choose `--template <id>`, `--starter base`, `--starter blank` or `--headless` according to the user's goal. Use `klz site attach` only for an existing standalone starter. Never rerun setup for an initialized workspace. Use published sources for portable setup instructions. If a required version is unpublished, explain that it is unavailable through normal installation. Do not substitute a local checkout.
- **Templates & SQL context**: Read the template's `README.md` route map before scanning source files; skip large generated components. Read `db/schema.snapshot.sql` and relevant `schemas/*.yaml` before writing SQL or `views/*.sql`.
- **DB tiers & declarative routes**: Schema changes are permission-tiered (`db:migrate`, `db:migrate:local`, `db:migrate:local:production`); site-local migrations may never touch engine tables. Declare business endpoints in `routes/*.yaml` + `sql/*.sql` at `/api/v1/ext/{id}` (never hard-code engine routes) and run `klz route check` before `klz serve`. Report an upgrade requirement if `klz` lacks `--migrations-dir`, `--allow-platform`, or `klz route`.
- **Query & client neutrality**: Native `include` is single-level; `stats` is single-table—use `views/*.sql` for JOINs/many-to-many. Single-record endpoints accept only `site`, `fields`, and `include` (`sort`/`page`/`filter[...]` return `400 INVALID_QUERY`). Keep APIs client-neutral and never ship admin Tokens in client bundles.
- **Deployment choice**: New sites have empty test/prod targets. For a static Pages site verify `features.cloudflarePagesOnly=1`, follow [Pages only](references/release.md#cloudflare-pages-only), and preview the configuration and release. Never silently substitute a full-stack deployment or publish a preview.
- **SQLite and views** — Follow [SQLite ownership](references/release.md#sqlite-ownership-in-docker) for Docker and [named view contracts](references/views.md#named-view-contracts) for view output types and preflight. Do not share live SQLite files between host and container.
- **Database portability** — Check networkDatabaseInit, bundleContentTimes, buildJSON and dockerSSR before relying on them. Use [database setup](references/new-site.md#database-portability) and [portable builds](references/release.md#portable-builds) for direct creation, migration or an unpacked Docker rehearsal.
- **Template acceptance** — Verify actual field sets and relation targets, pagination in sitemap and llms.txt, and HTTP status for missing pages and upstream outages. See [HTTP checks](references/site-acceptance.md#template-contracts-and-http-checks).
- **Config & build boundary**: Keep `site`, `dev.*`, `public.*`, `deploy.*` and optional `knowledge.sources` in `klozon.yaml` (not duplicated in `.env`). Use local `.env` for DB settings, `KLZ_TOKEN`, model provider settings and credentials. Use `.env.<name>.local` for deployed secrets. Keep optional non-secret defaults in `.env.<name>`. On servers, `klz deploy bootstrap -e <name>` writes runtime `KLZ_TOKEN` to `.env.<name>.local` (`.env.local` without `-e`) so bundle updates to `.env.<name>` never overwrite server tokens. Keep `--strict` / `KLZ_STRICT=true` outside `.env`. **Default to `klz dev` / `klz build` / `klz preview` / `klz check`** so the API server and `KLOZON_*`/`PUBLIC_*` env vars stay wired (even for frontend edits); avoid raw `pnpm dev` / `pnpm build` / `npm run` unless you are strictly inspecting static UI without backend data (use `klz dev --no-api` or `--api-url` if targeting an external API). Use `klz deploy export/bundle/bootstrap` for releases.

For linked catalogs, see [published graph checks](references/modules.md), [impact](references/impact.md) and [revision previews](references/edit-site.md). Verify the relevant feature flags before depending on these checks. Compare all supported databases using the same frontend and a private export.

## CLI 1.3.5 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.5 templates require klz 1.3.5 exactly. The framework SDK packages have their own version (1.2.1). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Official 1.3.5 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.5 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.5 for base and blank and reads the v1.3.5 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.

When using a custom pnpm store, set the same absolute npm_config_store_dir for dependency installation and klz change check. Populate both lockfiles in a trusted workspace. The isolated install uses frozen dependencies offline and fails on a cache miss. Never forward registry tokens to a candidate.

## Docker runtime and integration tests

Read the actual feature flags in `klz version --format json`. Do not assume an installed patch has these capabilities.

- With `dockerRuntimeContracts=1`, verify read-only API mounts for the site's routes, SQL, workflows, connectors and referenced prompts. Check the unpacked bundle and the running workflow list. Do not fix missing files by mounting a developer checkout.
- With `dockerSSRLoopback=1`, standalone SSR uses the injected loopback API in the API container's network namespace. Keep the site origin check. Only a server-side workflow proxy may receive a separate site-scoped `KLZ_SUPPORT_TOKEN` at runtime. Keep admin, database and provider secrets out of Node and Nginx. Never publish resolved Compose settings.
- With `moduleFixtureDialects=1`, integration examples run in a fresh database per case. MySQL and PostgreSQL need local Docker. A failed fixture or unavailable engine blocks release verification. Never reuse the workspace connection or silently substitute SQLite.
