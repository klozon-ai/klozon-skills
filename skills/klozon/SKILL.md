---
name: klozon
description: Lightweight router for Klozon's role-based Skills (klozon-fullstack, klozon-growth, klozon-orchestrator). Route WeChat Pay and Alipay integration for stores, apps and mini programs to klozon-fullstack. Use when a Klozon task spans multiple roles or when no specific role Skill is already active. Prefer invoking the matching role Skill directly.
metadata:
  operation-contract: "3"
---

# Klozon Platform Router

Check `klz version --format json` first. Verify the actual executable, commit, operationContract 3 and features.preflight 1, features.discovery 1 and features.changes 1. Discover flags and permissions with `klz help --format json`. Before contract changes verify features.impact 2 and run `klz change plan --format json` in the intended site. For operations verify features.artifacts, packages and governance at version 1. Before workflow or multi-agent work verify features.workflows 4 and features.collaboration 2. Use separate identities for the runner, workers and named reviewer. If the contract is absent or incompatible, identify the missing capability before using these steps. Before final acceptance check features.handoff, services and recovery at version 1. Do not silently install, update, publish or switch identities.


Klozon provides a shared, Schema-driven backend and governance plane consumed by websites, apps, mini-programs, and AI clients.

To keep context focused, Klozon instructions are split into three functional Skills. **Route to and load only the single Skill (and specific `references/` file) required for the current task.**

## Language Rule

Respond in the language of the user's latest request. Preserve commands, identifiers, Schema fields, API paths, and stored content language unless translation is requested.

## Role Routing

| Skill | When to Use |
| --- | --- |
| `klozon-fullstack` | E-commerce checkout, WeChat Pay (微信支付), Alipay (支付宝), payment setup, callbacks and mobile SDK integration via klozon-fullstack/references/payments.md, AI support setup, chat and embedding providers, Ollama, SSE delivery, workflow and connector contracts, module catalogs, scaffolding, packaging, installation and Schema adaptation, `klz` install, `klz new`, `klz doctor`, `klz new`, `klz template scaffold`, Schema design/import, TS types, landing pages, templates & `@klozon-ai/core`, app/mini-program integration, declarative routes (`routes/*.yaml`), named SQL views (`views/*.sql`), DB migrations, `klz build` / `preview` / `deploy` / release, Cloudflare Containers with D1, Supabase, Neon or MySQL (managed preparation, migration, direct release, resume or offline package) |
| `klozon-growth` | Installed analytics, SEO, CRM, CMO, outreach, conversion and revenue actions, recurring growth reviews and delegated tasks, content authoring/import, media, publishing (`--dry-run`), SEO/GEO, optional klozon.yaml knowledge.sources, knowledge import, synchronization and background indexing checks, AI retrieval, support & leads (`intake`), installed commerce orders, refunds, analytics, read-only financial audit |
| `klozon-orchestrator` | Multi-site fleet governance, schedule activation, workflow history, site metrics, queue diagnostics, credential rotation, approvals, budgets and worker recovery, Agent registration, RBAC & Tokens, `klz role`, team roles (`orchestrator`/`developer`, `goal`/`task`), MCP workspace hosts and two-phase delegation |

## Site layout

For new sites use published templates and SDK packages. Never require a maintainer checkout or machine-specific paths for installation. If a required version is unpublished, explain the limitation. Use the existing template and modules. Add only the contracts the site needs. Put non-secret workspace settings in klozon.yaml. Keep local secrets in .env and deployed secrets in .env.<name>.local. Never create a new root configuration file for one feature. Preserve generated module provenance in klozon.lock when present. Do not require knowledge, AI support or a lock for ordinary sites.

For single-language creation, industry samples and separate media permissions check `features.singleLocale`, `features.industryExamples` and `features.mediaPermissions` on the installed CLI. Never assume the published template or CLI already includes an unreleased capability.

## Global Baseline

1. **Verify CLI first**: Run `klz version` before any workflow; use a trusted manifest for fleet commands and the standalone site root for single-site commands and use `--format json` for authenticated calls.
2. **Keep database access behind Klozon.** Frontend code, SSR, middleware, build and packaging scripts, and static exporters must never connect directly to a database, even for read-only access. Read site content through the official SDK or documented `klz serve` API. Use authorized `klz` commands for administration. Never publish drafts for preview or bypass a missing contract.
3. **Dry-run high-risk writes**: Preview price changes, bulk publishing, and deletions with `--dry-run` and obtain confirmation before execution.
4. **No fallback HTML on uninitialized workspaces**: If `klz` is missing or the workspace is uninitialized, switch to `klozon-fullstack` instead of writing standalone HTML.
5. **Respect boundaries**: Load only the needed `references/<file>.md` inside the target Skill.

## Workspace handoff

On an unfamiliar project run `klz doctor --format json` once. Preserve the resolved root, environment, role, frontend location and verified scope across steps. Check a concrete permission with `--require content:page:publish` when needed. Do not pass credentials across roles. Use `klz new <site>` only when creating a requested fresh site. If new or doctor is absent in the installed CLI, report the version gap.

## Verify the result

For JSON commands require a zero exit code and top-level ok=true. Inspect warnings, skipped checks and recovery instructions. Treat failed writes with an unknown outcome as requiring readback before retry. Never capture raw bootstrap credentials in a conversation. Initialization stores the local token in the workspace environment file. For sites with routes run checks with route:read and a migrated database. Do not substitute an admin identity.

For Docker SQLite, keep a single owner in the API container. Check dockerSQLiteVolume, viewOutput and viewPreflight in CLI features and follow the fullstack references for migrations and named views.

Route linked-schema changes to klozon-fullstack and ongoing revisions to klozon-growth. Check `features.publishedChecks`, `features.schemaBounds`, `features.viewArrays`, `features.revisionMedia` and `features.dockerModules` before depending on those features. Keep revision URLs private. Local acceptance never implies authorization to publish.

## CLI 1.3.2 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.2 templates require klz 1.3.2 exactly. The framework SDK packages have their own version (1.2.1). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Official 1.3.2 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.2 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.2 for base and blank and reads the v1.3.2 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.
