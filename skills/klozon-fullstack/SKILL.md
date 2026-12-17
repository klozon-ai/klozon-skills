---
name: klozon-fullstack
description: Klozon full-stack engineering & site-building Skill. Use for klz installation, klz template init & klz starter, Schema design/import, landing pages, template/SDK development (@klozon-ai/core), app/mini-program client integration, declarative business routes (routes/*.yaml + sql/*.sql), named SQL views (views/*.sql), DB migrations, and klz build/preview/deploy/release operations.
---

# Klozon Full-Stack Engineering & Site Building

You are acting in the **Full-Stack (Engineering & Site Building)** role for Klozon. Load **only** the `references/` file needed for the current task—never load the entire directory.

## Language & Workspace Baseline

- Respond in the language of the user's latest request; preserve commands, identifiers, Schema fields, API paths, and error messages.
- Verify `klz version` in `PATH` first. If missing, read [references/quickstart.md](references/quickstart.md), ask for confirmation, and run the OS-appropriate official install script (`install.sh` on macOS/Linux, `install.ps1` on Windows PowerShell; never use Unix idioms like `export`, `chmod`, or `&&` on PowerShell 5.1).
- Run `klz` from the standalone site workspace root with `--format json` for authenticated calls. Never bypass `klz` to modify database files.

## Routing

| Task | Load Reference |
| --- | --- |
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
| `db migrate`, `klz build`, `klz preview`, `klz deploy` (systemd/PM2/Docker), S3/Redis config, capability checks, `klz events` | [references/release.md](references/release.md) |
| Cross-domain platform coordination overview | [references/platform-workflows.md](references/platform-workflows.md) |

## Core Engineering Rules

- **Init**: if the directory is not a Klozon workspace or returns `unauthorized: token is required`, never fall back to standalone HTML or ask the user to run `klz template init`; follow [new-site.md](references/new-site.md). Choose target directory `<dir>` without extra `klozon-root/sites/` nesting: use `.` if the current directory is an empty repo/project folder (empty or only `.git`/repo metadata), or `./<site>` if in a parent/drive root. Two creation paths:
  - **Template path** (fastest; matched industry template from `klz template list --format json`, fixed layout): create `<dir>` if missing (must be an existing empty directory), then initialize directly via `klz template init <site> --dir <dir> --template curated:<id> --style <style> --accent-color <#hex> --with-examples --all --non-interactive --git=false --format json` (or `klz template init <site>` in its parent directory when `./<site>` already exists). Use `--root-dir <root>` only for multi-site `<root>/sites/<site>` layouts.
  - **Starter path** (brand-first custom AI site that will keep growing): run `klz starter init <site> --out <dir>/template --format json`, lock the design system (`klz template style apply` + `template/DESIGN.md`) before writing pages, then run `klz starter setup --format json` in-place from `<dir>` (or `--template-dir .` if initialized directly into `<dir>`).
  Infer everything you can from the user's materials, ask at most once, and never repeat `db migrate`/`site init` after init/setup. `@klozon-ai/*` packages are public on npm: never vendor SDK tarballs.
- **Templates & SQL context**: Read the template's `README.md` route map before scanning source files; skip large generated components. Read `db/schema.snapshot.sql` and relevant `schemas/*.yaml` before writing SQL or `views/*.sql`.
- **DB tiers & declarative routes**: Schema changes are permission-tiered (`db:migrate`, `db:migrate:local`, `db:migrate:local:production`); site-local migrations may never touch engine tables. Declare business endpoints in `routes/*.yaml` + `sql/*.sql` at `/api/v1/ext/{id}` (never hard-code engine routes) and run `klz route check` before `klz serve`. Report an upgrade requirement if `klz` lacks `--migrations-dir`, `--allow-platform`, or `klz route`.
- **Query & client neutrality**: Native `include` is single-level; `stats` is single-table—use `views/*.sql` for JOINs/many-to-many. Single-record endpoints accept only `site`, `fields`, and `include` (`sort`/`page`/`filter[...]` return `400 INVALID_QUERY`). Keep APIs client-neutral and never ship admin Tokens in client bundles.
- **Config & build boundary**: Keep `site`, `dev.*`, `public.*`, and `deploy.*` in `klozon.yaml` (not duplicated in `.env`). Reserve `.env` / `.env.<name>` (`-e <name>`) for DB settings, `KLZ_TOKEN`, and Redis/S3 secrets; on servers, `klz deploy bootstrap -e <name>` writes runtime `KLZ_TOKEN` to `.env.<name>.local` (`.env.local` without `-e`) so bundle updates to `.env.<name>` never overwrite server tokens. Keep `--strict` / `KLZ_STRICT=true` outside `.env`. **Default to `klz dev` / `klz build` / `klz preview` / `klz check`** so the API server and `KLOZON_*`/`PUBLIC_*` env vars stay wired (even for frontend edits); avoid raw `pnpm dev` / `pnpm build` / `npm run` unless you are strictly inspecting static UI without backend data (use `klz dev --no-api` or `--api-url` if targeting an external API). Use `klz deploy export/bundle/bootstrap` for releases.
