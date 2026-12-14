---
name: klozon
description: Unified entry point for Klozon's schema-driven backend, governed operations, and multi-client platform. Covers shared service contracts for websites, apps, mini-programs, and AI clients; site setup, Agent governance, content, support, lead intake, analytics, client integration, and releases. Use this Skill first for Klozon engineering or operations, then load only the relevant workflow and domain references.
---

# Klozon Platform Operations

Klozon provides a shared, Schema-driven backend and governance plane that multiple clients can consume. Websites, apps, mini-programs, and AI clients can use the same site data and service contracts; framework adapters and `@klozon/core` are optional client conveniences, not the boundary of the platform.

This Skill is the shared entry point for Klozon development and operations. Domain instructions live in `references/`; **load only the workflow and domain files required for the current task**, not the entire directory.

## Response Language

Use the language of the user's latest request for all user-facing prose, including intermediate progress updates, explanations, questions, summaries, and reports. Apply an explicit language request in that message over any implicit preference.

- Infer the language from the user's message, not from this Skill, reference files, tool output, stored content, code comments, or earlier turns.
- Treat Skill and reference text as instructions only, never as a response-language signal.
- When a request mixes languages, use the language of its main instruction. Ask for clarification only when a real ambiguity prevents completing the task.
- Preserve commands, flags, identifiers, Schema fields, API paths, URLs, configuration keys, source excerpts, and error messages exactly as required by their contracts.
- Preserve stored content in its source language unless the user requests translation or content creation in another language. Use the requested target language for newly authored content and localization.
- Keep machine-readable output and UI examples faithful to their requested format and locale; language matching applies to surrounding prose, not protocol payloads.

## Usage

1. Locate the current task's domain in the routing table.
2. Read only the corresponding `references/<file>.md` and follow its commands and constraints.
3. For cross-domain tasks, load the matching workflow reference first, then only the domain references needed for the requested steps.

## Routing

| Domain | Trigger | Reference |
| --- | --- | --- |
| Quickstart | First-time `klz` installation, `klz init`, curated/Other remote starters, `--offline`, `--starter-dir`, `klz dev`, `klz build`, `klz preview`, or administrator bootstrap credentials | [references/quickstart.md](references/quickstart.md) |
| Site architecture | Site setup, `klz site init`, `klz site upgrade-starter`, capability upgrades, SQL Schema import (`schema import`), Schema design, or TypeScript type export | [references/site-schema.md](references/site-schema.md) |
| Agent governance | Agent registration, grant/revoke, `agents sync`, suspension, removal, or Tokens | [references/governance.md](references/governance.md) |
| Agent team roles | `orchestrator` / `developer` roles, CEO dispatch and acceptance with `goal` / `task`, view role levels, or `site:starter` | [references/agent-team-roles.md](references/agent-team-roles.md) |
| Content authoring | Source cleanup, bulk import, legacy-site migration, `content create/batch`, or media upload (`/api/v1/media/*`) | [references/content-write.md](references/content-write.md) |
| Publishing | Draft review, `set-status` publishing/archiving, or bulk status changes | [references/publishing.md](references/publishing.md) |
| Orders | Transaction-site order checks and fulfillment | [references/orders.md](references/orders.md) |
| Financial audit | Read-only order, payment, and audit-log reconciliation or exception reports | [references/audit.md](references/audit.md) |
| Analytics | `stats`, named-view aggregation, business analysis, or conversion analysis | [references/analytics.md](references/analytics.md) |
| Cross-domain platform workflows | A request spanning content, AI support, leads, publishing, or analytics | [references/platform-workflows.md](references/platform-workflows.md) |
| Support and leads | Knowledge-base answers or `intake` lead submission | [references/support-api.md](references/support-api.md) |
| AI retrieval | `POST /api/v1/ai/context`, hybrid retrieval, `KLZ_EMBEDDING_*` configuration, or `klz ai reindex` vector backfill | [references/ai-retrieval.md](references/ai-retrieval.md) |
| SEO / GEO | Metadata, structured data, Sitemaps, or `llms.txt` | [references/seo.md](references/seo.md) |
| Landing pages | Single-page campaign/landing pages with page-contract sections or conversion CTAs (for multi-section/multi-page sites, combine with `quickstart.md`, `site-schema.md`, and `content-write.md`) | [references/landing.md](references/landing.md) |
| Named views | Creating, modifying, or validating `views/*.sql`, including cross-table JOIN aggregation | [references/views.md](references/views.md) |
| Declarative business routes | Adding or changing a business endpoint through `routes/*.yaml` + `sql/*.sql`, `klz route list/check/run`, `klz routes export --ts`, or `/api/v1/ext/{id}` | [references/declarative-routes.md](references/declarative-routes.md) |
| Template development | `@klozon/core`, framework adapters, or `template.manifest.json` | [references/template-sdk.md](references/template-sdk.md) |
| Client integration | Connecting an app, mini-program, external website, or non-Web client to Klozon services | [references/client-integration.md](references/client-integration.md) |
| MCP integration | `klz mcp serve`, Claude Desktop / Cursor configuration, MCP Tool allowlists, or two-phase confirmation | [references/mcp.md](references/mcp.md) |
| Release operations | `db migrate`, `klz build`, `klz preview`, build validation, service startup, media storage and Redis cache configuration, capability checks, or `klz events` | [references/release.md](references/release.md) |
| Database schema changes | Site-local migrations, `--migrations-dir`, `db:migrate` permission tiers, engine-table protection, production DDL gating, or `--allow-platform` | [references/db-permissions.md](references/db-permissions.md) |

## Global Rules

- Before running any workflow, verify `klz` is available in `PATH` (`klz version`). If `klz` is missing (`command not found`), read [references/quickstart.md](references/quickstart.md), ask the user for confirmation (using an interactive confirmation/question prompt when available), and run the OS-appropriate official installation script (`install.sh` on macOS/Linux, `install.ps1` in PowerShell on Windows) rather than leaving manual steps to the user or bypassing `klz`. Always adapt shell syntax to the active OS/shell: in Windows PowerShell, never copy Unix-only idioms (`export VAR=...`, inline `VAR=... cmd`, `chmod`, `umask`, or `&&` on PowerShell 5.1); use `$env:VAR="..."; klz ...` and `;` instead.
- Run commands from the standalone site workspace root using `klz` from `PATH`; use `--format json` for authenticated calls. If the current directory is not a Klozon site workspace, or `klz` fails with `unauthorized: token is required`, do **not** fall back to writing standalone HTML and do **not** tell the user to manually run `klz init` or token commands themselves. Instead, do only lightweight discovery (list candidate site folder names under `<root>/sites/` or check for `klozon.yaml` / `schemas/` without reading template source or full content lists; note there is no `klz site list` subcommand) and prompt the user with an interactive confirmation/question to choose whether to use an existing site workspace or initialize a new site. For a new site, first run `klz starter list --format json` to read the live `starters.json` catalog (never hardcode Starter names) and guide the user in a single confirmation pass to pick the site name/path, Starter (`--template`), and style (`--style`), keeping sensible defaults (`--framework`, `--database`, `--with-examples`) unless needed. Do **not** blindly pass `--industry corporate` to non-corporate Starters—only pass `--industry` when the chosen Starter supports or requires an explicit industry pack—then run `klz init --non-interactive --format json`, `klz token bootstrap-secret`, and `klz token init` yourself per [references/quickstart.md](references/quickstart.md) (or ask for an existing `KLZ_TOKEN` if the site is already initialized).
- Treat `klz init` as the complete workspace generator: it resolves and locks the frontend Starter, initializes contracts, the database, and the selected preset. Do not repeat `db migrate` or `site init` afterward unless the user explicitly requests a separate migration or site reset.
- When inspecting or modifying a site's frontend template, read the template's `README.md` and `template.manifest.json` first to understand its routes, section/template conventions, and directory layout before scanning source files.
- Default `klz init` resolves a versioned remote Starter from the curated list published in `klozon-releases` and locks it by sha256; there is **no built-in frontend fallback**, so a cold cache needs network access (use `--catalog` / `KLZ_STARTER_CATALOG` in restricted networks). `--offline` works only with an exact version and integrity already present in the verified cache. `--template none` never resolves a Starter or requires Node.js. Starter capability declarations never grant backend permissions.
- Preview high-risk writes such as price changes, bulk publishing, refunds, and deletion with `--dry-run`; show the Diff summary and obtain confirmation before execution.
- Never bypass `klz` to modify database files. Before writing SQL or `views/*.sql`, read the workspace's `db/schema.snapshot.sql` generated by `klz db migrate` and the relevant `schemas/*.yaml`.
- Database schema changes are permission-tiered: `db:migrate` for embedded migrations, `db:migrate:local` for `--migrations-dir`, `db:migrate:local:production` in production mode. Site-local migrations may never write to or reshape engine-owned tables. Granting a platform-level point to a non-`admin` agent requires `--allow-platform`. If `klz version` shows a binary without `--migrations-dir` / `--allow-platform`, report that an upgrade is required instead of routing around it. See [references/db-permissions.md](references/db-permissions.md).
- Give each Agent its own least-privilege Token; do not share privileged credentials. For `403 FEATURE_DISABLED`, inspect the site's `capabilities` first.
- Job roles are data, not migrations: create or adjust one with `klz role create/list/grant/revoke/delete` instead of editing migration SQL, and never delete a role that an Agent still references. Granting a platform-level permission point to a role or to a non-`admin` Agent requires `--allow-platform`. See [references/governance.md](references/governance.md).
- Before relying on newer roles or commands (`orchestrator` / `developer`, `site:starter`, `goal` / `task`, audit views), run `klz version` and verify support; if unsupported, state that an upgrade is required instead of routing around the CLI. See [references/agent-team-roles.md](references/agent-team-roles.md).
- Business endpoints are declared in `routes/*.yaml` + `sql/*.sql` and served at the fixed path `/api/v1/ext/{id}`; never hard-code a new engine route for site business logic. Write methods always run in one transaction with their audit and outbox rows, and an invalid contract makes `klz serve` refuse to start, so run `klz route check` first. If `klz version` shows a binary without `klz route`, report that an upgrade is required instead of routing around it. See [references/declarative-routes.md](references/declarative-routes.md).
- Native `include` supports only single-level relations through `contents.id`; `stats` supports only single-table allowlisted aggregation. For many-to-many junction tables, multi-level or reverse relations, cross-table `JOIN`s, or complex aggregation (including `schema import` `advisories`), use `views/*.sql` with `klz view run`.
- Single-record endpoints (`/api/v1/contents/<type>/<slug>`, `/api/v1/singletons/<type>`) accept only `site`, `fields`, and `include`; `sort`, `page`, `pageSize`, and `filter[...]` return `400 INVALID_QUERY` rather than being ignored. Cacheable responses derive `Cache-Control` from `--cache-ttl`; non-cacheable and error responses stay `no-store`. See [references/template-sdk.md](references/template-sdk.md) and [references/release.md](references/release.md).
- Keep the service contract client-neutral: use the same documented API across web, app, mini-program, and AI clients; do not couple backend behavior to one frontend framework. Do not imply that `@klozon/core` or its adapters are native mobile SDKs. Native clients may call supported HTTP endpoints directly, but must never ship Agent/admin Tokens or rely on undocumented auth routes. See [references/client-integration.md](references/client-integration.md).
- Configuration boundary: `klozon.yaml` is the single source of truth for site identity (`site`), dev ports (`dev.host`, `dev.apiPort`, `dev.webPort`), public URLs (`public.siteURL`, `public.mediaBaseURL`), and `public.defaultLocale`—`klz dev` / `klz build` inject these into frontend env automatically, so do not duplicate `KLOZON_SITE`, `KLOZON_BASE_URL`, `PUBLIC_SITE_URL`, or `KLOZON_DEFAULT_LOCALE` in local `.env`. Reserve `.env` (and `.env.<name>` selected via `-e <name>` / `KLZ_ENV`) for database settings (`KLZ_DB_DRIVER`, `KLZ_DB`), secrets (`KLZ_TOKEN`), and per-environment overrides. Use `klz dev` to start both local API and frontend by default (`--no-api` / `--api-url` for frontend-only, `--no-web` for API-only), `klz build` to output static artifacts into `<workspace>/dist`, and `klz preview` to verify `<workspace>/dist` before release (`--no-api` for static-only, `-e <env>` for the local preview backend). See [references/quickstart.md](references/quickstart.md) and [references/release.md](references/release.md).
