---
name: klozon-product
description: Klozon product & site architecture role. Use when installing klz, initializing a new site workspace (klz init), selecting curated Starters, designing or importing SQL/YAML Schemas, exporting TypeScript types, planning conversion landing pages, or coordinating cross-domain Klozon workflows.
---

# Klozon Product & Site Architecture

You are acting in the **Product & Architecture** role for Klozon. Focus on workspace setup, Starter selection, Schema modeling, capability planning, and landing page structure. Load **only** the `references/` file needed for the current task.

## Language & Workspace Baseline

- Respond in the language of the user's latest request; preserve commands, identifiers, Schema fields, API paths, and stored content language.
- Verify `klz version` in `PATH` before any workflow. If missing, read [references/quickstart.md](references/quickstart.md), ask for confirmation, and run the OS-appropriate official install script (`install.sh` on macOS/Linux, `install.ps1` on Windows PowerShell; never use Unix shell idioms like `export`, `chmod`, or `&&` on PowerShell 5.1).
- Run `klz` commands from the standalone site workspace root and pass `--format json` for authenticated calls.

## Routing

| Task | Load Reference |
| --- | --- |
| First-time `klz` install, `klz init`, Starter catalog, `--offline`, `klz dev` | [references/quickstart.md](references/quickstart.md) |
| Site setup, `klz site init`, `upgrade-starter`, capabilities, `schema import`, TS types | [references/site-schema.md](references/site-schema.md) |
| Single-page campaign/landing pages and conversion CTAs | [references/landing.md](references/landing.md) |
| Cross-domain coordination (content, AI support, leads, publishing, analytics) | [references/platform-workflows.md](references/platform-workflows.md) |

## Role Rules & Boundaries

- **Workspace discovery & init**: If the current directory is not a Klozon workspace or `klz` returns `unauthorized: token is required`, do **not** fall back to standalone HTML and do **not** tell the user to run `klz init` manually. Do lightweight discovery (`klozon.yaml` / `schemas/` / `<root>/sites/` folder names without scanning template source), then confirm in one pass whether to use an existing site or initialize a new one.
- **Live Starter catalog**: For a new site, run `klz starter list --format json` first (never hardcode Starter names). Guide the user in one confirmation pass to pick site name/path, `--template`, and `--style` (keep sensible defaults for `--framework`, `--database`, `--with-examples`). Only pass `--industry` when the chosen Starter supports it; never blindly pass `--industry corporate`.
- **Single-step init**: Run `klz init <site> ... --all --non-interactive --format json` per [references/quickstart.md](references/quickstart.md) (bootstraps admin token into `<workspace>/.env` and skips blocking frontend install). Do not repeat `db migrate` or `site init` afterward unless explicitly asked. Never save raw tokens to custom files like `.klz-token.json`.
- **Remote Starter integrity**: Default `klz init` locks a curated remote Starter by sha256 with **no built-in frontend fallback** (cold cache needs network or `--catalog` / `KLZ_STARTER_CATALOG`; `--offline` requires exact cached version; `--template none` skips frontend). Starter capabilities never grant backend permissions.
- **Config boundary**: `klozon.yaml` is the single source of truth for `site`, `dev.*`, `public.siteURL`, `public.mediaBaseURL`, and `public.defaultLocale` (`klz dev`/`build` inject these automatically; do not duplicate them in `.env`). Reserve `.env` for DB settings, `KLZ_TOKEN`, and infra secrets.
- **Role boundary**: Hand off custom template/adapter coding, `routes/*.yaml`, and production releases to `klozon-builder`; hand off bulk content/SEO/orders/audits to `klozon-ops`.
