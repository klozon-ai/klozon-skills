---
name: klozon-fullstack
description: Klozon full-stack engineering & site-building Skill. Use for klz installation, klz init & Starters, Schema design/import, landing pages, template/SDK development (@klozon-ai/core), app/mini-program client integration, declarative business routes (routes/*.yaml + sql/*.sql), named SQL views (views/*.sql), DB migrations, and klz build/preview/release operations.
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
| First-time `klz` install, `klz init`, Starter catalog, `--offline`, `klz dev` | [references/quickstart.md](references/quickstart.md) |
| Site setup, `klz site init`, `upgrade-starter`, capabilities, `schema import`, TS types | [references/site-schema.md](references/site-schema.md) |
| Single-page campaign/landing pages and conversion CTAs | [references/landing.md](references/landing.md) |
| `@klozon-ai/core`, framework adapters, or `template.manifest.json` | [references/template-sdk.md](references/template-sdk.md) |
| Connecting an app, mini-program, external website, or non-Web client | [references/client-integration.md](references/client-integration.md) |
| Declarative routes (`routes/*.yaml` + `sql/*.sql`, `klz route check/run`, `/api/v1/ext/{id}`) | [references/declarative-routes.md](references/declarative-routes.md) |
| Named SQL views (`views/*.sql`, cross-table JOINs / complex aggregation) | [references/views.md](references/views.md) |
| Site-local migrations, `--migrations-dir`, `db:migrate` tiers, production DDL | [references/db-permissions.md](references/db-permissions.md) |
| `db migrate`, `klz build`, `klz preview`, S3/Redis config, capability checks, `klz events` | [references/release.md](references/release.md) |
| Cross-domain platform coordination overview | [references/platform-workflows.md](references/platform-workflows.md) |

## Core Engineering Rules

- **Init & Starter discovery**: If the directory is not a Klozon workspace or returns `unauthorized: token is required`, do **not** fall back to standalone HTML or ask the user to run `klz init` manually. Do lightweight discovery (`klozon.yaml` / `schemas/` / `<root>/sites/`), run `klz starter list --format json` (never hardcode Starter names), confirm site/Starter/style in one pass (only pass `--industry` when supported), and run `klz init <site> ... --all --non-interactive --format json`. Default remote Starters are sha256-locked with no built-in fallback. Do not repeat `db migrate` or `site init` after `klz init`, and never save raw tokens to custom files like `.klz-token.json`.
- **Templates & SQL context**: Read the template's `README.md` and `template.manifest.json` before scanning source files. Read `db/schema.snapshot.sql` and relevant `schemas/*.yaml` before writing SQL or `views/*.sql`.
- **DB tiers & declarative routes**: Schema changes are permission-tiered (`db:migrate`, `db:migrate:local`, `db:migrate:local:production`); site-local migrations may never touch engine tables. Declare business endpoints in `routes/*.yaml` + `sql/*.sql` at `/api/v1/ext/{id}` (never hard-code engine routes) and run `klz route check` before `klz serve`. Report an upgrade requirement if `klz` lacks `--migrations-dir`, `--allow-platform`, or `klz route`.
- **Query & client neutrality**: Native `include` is single-level; `stats` is single-table—use `views/*.sql` for JOINs/many-to-many. Single-record endpoints accept only `site`, `fields`, and `include` (`sort`/`page`/`filter[...]` return `400 INVALID_QUERY`). Keep APIs client-neutral and never ship admin Tokens in client bundles.
- **Config & build boundary**: Keep `site`, `dev.*`, and `public.*` in `klozon.yaml` (not duplicated in `.env`). Reserve `.env` / `.env.<name>` (`-e <name>`) for DB settings, `KLZ_TOKEN`, and Redis/S3 secrets. Keep `--strict` / `KLZ_STRICT=true` outside `.env`. Use `klz dev`, `klz build` (`<workspace>/dist`), and `klz preview`.
