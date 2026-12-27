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
- Run `klz` from the standalone site workspace root with `--format json` for authenticated calls. Never bypass `klz` to modify database files.

## Routing

| Task | Load Reference |
| --- | --- |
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
- **Create a site.** Follow [new-site.md](references/new-site.md). Use `klz new <site>` for a new full workspace. Choose `--template <id>`, `--starter base`, `--starter blank` or `--headless` according to the user's goal. Use `klz site attach` only for an existing standalone starter. Never rerun setup for an initialized workspace.
- **Templates & SQL context**: Read the template's `README.md` route map before scanning source files; skip large generated components. Read `db/schema.snapshot.sql` and relevant `schemas/*.yaml` before writing SQL or `views/*.sql`.
- **DB tiers & declarative routes**: Schema changes are permission-tiered (`db:migrate`, `db:migrate:local`, `db:migrate:local:production`); site-local migrations may never touch engine tables. Declare business endpoints in `routes/*.yaml` + `sql/*.sql` at `/api/v1/ext/{id}` (never hard-code engine routes) and run `klz route check` before `klz serve`. Report an upgrade requirement if `klz` lacks `--migrations-dir`, `--allow-platform`, or `klz route`.
- **Query & client neutrality**: Native `include` is single-level; `stats` is single-table—use `views/*.sql` for JOINs/many-to-many. Single-record endpoints accept only `site`, `fields`, and `include` (`sort`/`page`/`filter[...]` return `400 INVALID_QUERY`). Keep APIs client-neutral and never ship admin Tokens in client bundles.
- **Deployment choice**: New sites have empty test/prod targets. For a static Pages site verify `features.cloudflarePagesOnly=1`, follow [Pages only](references/release.md#cloudflare-pages-only), and preview the configuration and release. Never silently substitute a full-stack deployment or publish a preview.
- **Config & build boundary**: Keep `site`, `dev.*`, `public.*`, `deploy.*` and optional `knowledge.sources` in `klozon.yaml` (not duplicated in `.env`). Use local `.env` for DB settings, `KLZ_TOKEN`, model provider settings and credentials. Use `.env.<name>.local` for deployed secrets. Keep optional non-secret defaults in `.env.<name>`. On servers, `klz deploy bootstrap -e <name>` writes runtime `KLZ_TOKEN` to `.env.<name>.local` (`.env.local` without `-e`) so bundle updates to `.env.<name>` never overwrite server tokens. Keep `--strict` / `KLZ_STRICT=true` outside `.env`. **Default to `klz dev` / `klz build` / `klz preview` / `klz check`** so the API server and `KLOZON_*`/`PUBLIC_*` env vars stay wired (even for frontend edits); avoid raw `pnpm dev` / `pnpm build` / `npm run` unless you are strictly inspecting static UI without backend data (use `klz dev --no-api` or `--api-url` if targeting an external API). Use `klz deploy export/bundle/bootstrap` for releases.
