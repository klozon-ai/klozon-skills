# First-Time Installation and Standalone Site Setup

This guide targets a **standalone site workspace** that does not depend on the Klozon source repository. Run all operations through the standalone `klz` command on `PATH`.

## 1. Check the `klz` CLI

```bash
klz version
```

If the command is not found, use the official installation script. It detects the OS and architecture and verifies SHA-256. It installs to `/usr/local/bin` or `~/.local/bin` on macOS/Linux, and to `%LOCALAPPDATA%\Programs\klz` while updating the user PATH on Windows:

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/klozon-ai/klozon-releases/main/install.sh | sh

# Windows (PowerShell)
irm https://raw.githubusercontent.com/klozon-ai/klozon-releases/main/install.ps1 | iex
```

Options include `--version vX.Y.Z` for a specific release and `--dir <path>` for the installation directory on Unix. Verify the installation with `klz version` (on Windows, if the current PowerShell session does not pick up the updated user `PATH` immediately, reload `PATH` from registry or call `"$env:LOCALAPPDATA\Programs\klz\klz.exe"`). Existing installations can use `klz upgrade`, or `klz upgrade --check` to check without upgrading, instead of rerunning the script. In network-restricted environments, set `KLZ_GITHUB_PROXY` to a comma-separated list of mirror prefixes.

## 2. Initialize a Standalone Site Workspace

Before running `klz init` for a new site, read the live Starter catalog (`starters.json`) rather than hardcoding template lists, and keep setup confirmation concise (ideally one interaction):

1. Run `klz starter list --format json` (add `--catalog <starters.json-url>` in restricted networks) to fetch the live curated catalog, including its `default` Starter and each Starter's supported `frameworks` and `styles`.
2. Present the available Starters from the live output and ask the user to confirm in one pass:
   - Site name and target parent directory (`--root-dir` / `KLZ_ROOT_DIR`, reusing an existing root directory when present)
   - Starter template (`--template`, e.g., `curated:<id>` from `starters.json`, npm/HTTPS source, or `none`) and a matching `--style` from that Starter's `styles` list
   - Mention defaults briefly (`--framework astro`, `--database sqlite`, no `--with-examples`) instead of asking separate rounds unless the user needs overrides
   - Industry pack (`--industry`): industry packs are coupled to each Starter bundle; do **not** blindly pass `--industry corporate` to non-corporate Starters. Omit `--industry` to let the Starter use its bundled industry pack unless the catalog or user explicitly specifies a compatible pack
3. If the catalog cannot be reached, ask whether to supply `--catalog` / `KLZ_STARTER_CATALOG`, use a verified `--offline` cache entry, or proceed with `--template none`.

Run these commands from the intended parent directory. `klz init` creates `<root>/sites/<site>`; use `--root-dir` or `KLZ_ROOT_DIR` to control that root. Do not pre-create a nonempty site directory.

```bash
# 0) Inspect curated Starters from starters.json before prompting the user
klz starter list --format json

# 1) Generate the complete workspace and bootstrap the initial admin token in one step.
#    For local SQLite workspaces, `klz init` bootstraps the local-admin token and writes
#    KLZ_TOKEN + DB defaults to <workspace>/.env (mode 0600) by default (passing `--all`
#    keeps compatibility with v0.1.9–v0.1.10; pass `--all=false` to skip).
#    Pass --non-interactive so the CLI does not block on TTY prompts.
#    Only add --industry <pack> when explicitly supported by the selected Starter.
#    The default resolves the curated remote Starter from klozon-releases and locks it
#    by sha256; --install defaults to false so frontend dependencies are installed on demand.
klz init my-site --template curated:<starter-id> --style <style> --root-dir ./klozon-root --all --non-interactive --git=false --format json

# 2) Enter the generated workspace.
#    `klz` automatically reads KLZ_TOKEN from <workspace>/.env for subsequent commands,
#    and klz init already migrated the database, exported db/schema.snapshot.sql, and applied
#    the Starter's preset and industry Schemas; do not repeat db migrate or site init here.
cd ./klozon-root/sites/my-site

# 3) (Optional) Install frontend dependencies on demand when ready to build or run `klz dev`:
#    If `@klozon-ai/*` packages are not yet published on npm (ERR_PNPM_FETCH_404),
#    follow template-sdk.md#unpublished-sdk-fallback inside `template/`.
# pnpm --dir template install --frozen-lockfile=false

# Note: For remote/manual deployments (`--all=false` or non-SQLite DB), bootstrap the admin
# token separately and write `KLZ_TOKEN=...` into `<workspace>/.env` (mode 0600), then remove
# `./bootstrap.secret`. Never persist raw tokens in custom files such as `.klz-token.json`,
# which `klz` does not read and `.gitignore` does not ignore:
#   klz token bootstrap-secret --secret-file ./bootstrap.secret --format json
#   klz token init --secret-file ./bootstrap.secret --format json
#   export KLZ_TOKEN="<administrator-token-from-previous-step>"
```

Inspect the returned selection, required capabilities, warnings, and recovery commands. For a different preset or additional default Agents, use `klz site enable-capability` or a separate explicitly requested `klz site init`; do not silently reinitialize an existing workspace.

If `klz init` fails with a bundle or industry-pack mismatch (for example `INVALID_BUNDLE: read industry.yaml`), do **not** manually download/extract Starter tarballs, recursively scan local cache directories, or patch the Starter package to work around validation. Run `klz upgrade --check --format json` once to see whether a newer `klz` release resolves it; if `klz` is already up to date, report the Starter/CLI compatibility gap clearly and ask the user whether to choose another compatible Starter from `starters.json` (such as the catalog's `default` entry) or proceed with `--template none`.

When installing frontend dependencies inside `template/` hits `ERR_PNPM_FETCH_404` on `@klozon-ai/*` packages (when `@klozon-ai/*` packages are not yet published on npm), do **not** re-run `klz init`. Follow [template-sdk.md#unpublished-sdk-fallback](template-sdk.md#unpublished-sdk-fallback) inside `template/` to install the pre-packed SDK tarballs.

## Starter Selection and Offline Setup

```bash
# Curated entries and Other; there is no built-in fallback, and listing needs network.
klz starter list
klz init my-site --template curated:corporate-standard --root-dir ./klozon-root --format json
klz init my-site --template community-starter@^1.2.0 --root-dir ./klozon-root --format json

# Restricted networks: point at a reachable catalog. `starter list` takes --catalog;
# `klz init` reads the same value from KLZ_STARTER_CATALOG (it has no --catalog flag).
klz starter list --catalog https://example.com/starters.json
KLZ_STARTER_CATALOG=https://example.com/starters.json klz init my-site --template curated:corporate-standard --root-dir ./klozon-root --format json
# Windows (PowerShell):
# $env:KLZ_STARTER_CATALOG="https://example.com/starters.json"; klz init my-site --template curated:corporate-standard --root-dir ./klozon-root --format json

# Exact verified cache only; no network request is permitted.
klz init my-site --template https://example.com/starter-1.2.3.tgz --starter-version 1.2.3 --integrity sha256-... --offline --root-dir ./klozon-root --format json

# Local package development, with the same manifest and compatibility checks.
klz init my-site --starter-dir ../starter-package --root-dir ./klozon-root --format json

# No frontend, no registry access, and no Node.js requirement.
klz init my-site --template none --root-dir ./klozon-root --git=false --format json
```

For an existing generated site, upgrade its frontend with `klz site upgrade-starter --to <exact-version>`. Do not modify the lock manually or overwrite `template/` directly. See [site-schema.md](site-schema.md).

## 3. Verify Local Services and MCP

```bash
# Validate declarative business routes before starting the server.
# An invalid contract makes `klz serve` refuse to start, so run this first.
klz route check --format json

# Start the backend API service (choose another port such as 8081 if another local site already binds 8080, and update the frontend API URL env var to match)
klz serve --host 127.0.0.1 --port 8080

# Or register a dedicated MCP Agent for an external AI client (publisher or drafter recommended)
klz agent register --name mcp-editor --role publisher --sites my-site --emit-token --format json
```

After receiving the `mcp-editor` Token, follow [mcp.md](mcp.md) to generate the client configuration and verify connectivity.

## 4. Local Development, Build, and Preview

Keep configuration cleanly separated between `klozon.yaml` and `.env`:

- **`klozon.yaml` (committed)**: site name (`site`), dev ports (`dev.host`, `dev.apiPort`, `dev.webPort`), public URLs (`public.siteURL`, `public.mediaBaseURL`), and default locale (`public.defaultLocale`). `klz dev` and `klz build` automatically inject these into frontend env (`KLOZON_SITE`, `KLOZON_BASE_URL`, `PUBLIC_SITE_URL`, `KLOZON_DEFAULT_LOCALE`, `PUBLIC_DEFAULT_LOCALE`, etc.).
- **`.env` / `.env.<env>` (untracked)**: database connection (`KLZ_DB_DRIVER`, `KLZ_DB`, defaulting to local SQLite `./data/<site>.db`), secrets (`KLZ_TOKEN`), infrastructure credentials (Redis, S3/R2, Embedding), and per-environment overrides selected via `-e <env>` (or `KLZ_ENV`). Do not duplicate local ports, `site`, or `KLOZON_BASE_URL` in `.env`.
- **Strict security locking (`--strict` / `KLZ_STRICT=true`)**: read only from CLI flag or process environment (never from `.env`); locks contract directories, blocks `klz init`, and enforces `db:migrate:local:production`.

```bash
# Start both the local API and frontend dev server by default;
# prints Site, Database, API URL, and Web URL.
klz dev
klz dev --no-api                       # frontend only (uses KLOZON_BASE_URL from env/.env)
klz dev --api-url https://api.site.com # frontend only against an explicit external API
klz dev --no-web                       # local API only without starting the frontend

# Build production static artifacts into <workspace>/dist (supports -e <env>, --api-url, --no-api).
klz build
klz build -e prod

# Preview the built <workspace>/dist output locally before release:
klz preview
klz preview -e prod
klz preview --no-api   # static preview only without starting local API
```
