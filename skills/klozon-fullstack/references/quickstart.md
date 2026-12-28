# CLI Installation, Starter Sources, and Local Services

This guide targets a **standalone site workspace** that does not depend on the Klozon source repository. Run all operations through the standalone `klz` command on `PATH`.

## 1. Check the `klz` CLI

```bash
klz version
```

If the command is not found, use the official installation script. It detects the OS and architecture and verifies SHA-256. It installs to `/usr/local/bin` or `~/.local/bin` on macOS/Linux, and to `%LOCALAPPDATA%\Programs\klz` while updating the user PATH on Windows:

```bash
# macOS / Linux
(
  set -e
  installer="$(mktemp)"
  trap 'rm -f "$installer"' EXIT
  curl -qfsSL --retry 3 --retry-delay 2 --connect-timeout 15 --max-time 120 \
    https://raw.githubusercontent.com/klozon-ai/klozon-releases/main/install.sh -o "$installer"
  sh "$installer" --version v1.3.0
)

# Windows (PowerShell)
$env:KLZ_VERSION = "v1.3.0"
irm https://raw.githubusercontent.com/klozon-ai/klozon-releases/main/install.ps1 | iex
```

Options include `--version vX.Y.Z` for a specific release and `--dir <path>` for the installation directory on Unix. Verify the installation with `klz version` (on Windows, if the current PowerShell session does not pick up the updated user `PATH` immediately, reload `PATH` from registry or call `"$env:LOCALAPPDATA\Programs\klz\klz.exe"`). Existing installations can use `klz upgrade`, or `klz upgrade --check` to check without upgrading, instead of rerunning the script. In network-restricted environments, set `KLZ_GITHUB_PROXY` to a comma-separated list of mirror prefixes.

## 2. Initialize a Site

Follow [new-site.md](new-site.md) (the fast path). Failures: [troubleshooting.md](troubleshooting.md).

## Starter Selection and Offline Setup

```bash
# Choose one creation command per site.
klz new my-site --format json
klz new studio --starter base --format json
klz new custom --starter blank --format json
klz new api --headless --format json
klz doctor --dir ./my-site --format json

# Use the same new command for remote sources and empty target directories.
klz new my-site --dir ./my-site --template community-starter@^1.2.0 --format json

# Restricted networks: point at a reachable catalog. `template list` takes --catalog;
# `klz new` reads the same value from KLZ_STARTER_CATALOG (it has no --catalog flag).
klz template list --catalog https://example.com/templates.json
KLZ_STARTER_CATALOG=https://example.com/starters.json klz new my-site --dir ./my-site --template curated:corporate-standard --format json
# Windows (PowerShell):
# $env:KLZ_STARTER_CATALOG="https://example.com/starters.json"; klz new my-site --dir ./my-site --template curated:corporate-standard --format json

# Exact verified cache only; no network request is permitted.
klz new my-site --dir ./my-site --template https://example.com/starter-1.2.3.tgz --starter-version 1.2.3 --integrity sha256-... --offline --format json

# No frontend, no registry access, and no Node.js requirement.
klz new my-site --dir ./my-site --headless --git=false --format json
```

Keep setup portable. Use published versions available to the recipient. Offline mode requires an already verified cache on that machine. Never substitute a developer checkout or local archive when a package is missing. Report the unavailable version or network error.

For an existing generated site, upgrade its frontend with `klz site upgrade-template --to <exact-version>`. Do not modify the lock manually or overwrite `template/` directly. See [site-schema.md](site-schema.md).

For single-language sites check `features.singleLocale=1` and choose a compatible released template. Use `--locale zh-CN` or `--locale en` at creation. Leave the flag off for the template default. To populate optional industry data, check `features.industryExamples=1` and follow [new-site](new-site.md).

## 3. Verify Local Services and MCP

```bash
# Validate declarative business routes before starting the server.
# An invalid contract makes `klz serve` refuse to start, so run this first.
klz route check --format json

# Start the backend API service (choose another port such as 8081 if another local site already binds 8080, and update the frontend API URL env var to match)
klz serve --host 127.0.0.1 --port 8080

# Or register a dedicated MCP Agent for an external AI client (publisher or drafter recommended; do not emit raw tokens into agent output)
klz agent register --name mcp-editor --role publisher --sites my-site --format json
```

Have a human operator issue the `mcp-editor` token out-of-band (never in model-visible stdout) and store it directly in the MCP host environment, then follow [mcp.md](../../klozon-orchestrator/references/mcp.md) to configure the client and verify connectivity.

## 4. Local Development, Build, and Preview

Use the template for presentation and modules for optional features. Database settings belong to the Klozon backend. Frontend code, SSR and packaging scripts use only the official SDK or documented `klz serve` API, even during local builds. Keep conventions in klozon.yaml and credentials in environment files. Named environments are isolated. Do not duplicate settings or create per-feature root files.

- **`klozon.yaml` (committed)**: site name (`site`), dev ports (`dev.host`, `dev.apiPort`, `dev.webPort`), public URLs (`public.siteURL`, `public.mediaBaseURL`), and default locale (`public.defaultLocale`). `klz dev` and `klz build` automatically inject these into frontend env (`KLOZON_SITE`, `KLOZON_BASE_URL`, `PUBLIC_SITE_URL`, `KLOZON_DEFAULT_LOCALE`, `PUBLIC_DEFAULT_LOCALE`, etc.).
- **Local `.env` / deployed `.env.<env>.local` (untracked)**: database connection (`KLZ_DB_DRIVER`, `KLZ_DB`, defaulting to local SQLite `./data/<site>.db`), local secrets (`KLZ_TOKEN`), infrastructure credentials (Redis, S3/R2, Embedding), and per-environment overrides selected via `-e <env>` (or `KLZ_ENV`). On deployed servers, `KLZ_TOKEN` lives exclusively in server-local `.env.<env>.local` generated by `klz deploy bootstrap -e <env>` (never bundled in releases). Do not duplicate local ports, `site`, or `KLOZON_BASE_URL` in `.env`.
- **Strict security locking (`--strict` / `KLZ_STRICT=true`)**: read only from CLI flag or process environment (never from `.env`); locks contract directories, blocks `klz new` and enforces `db:migrate:local:production`.

```bash
# Start both the local API and frontend dev server by default;
# prints Site, Database, API URL, and Web URL.
# In a standalone template directory (template.yaml, no klozon.yaml), runs frontend-only
# and defaults to the astro directory when present; use --dir to target another framework/directory.
klz dev
klz dev --dir ./nextjs                 # target a specific framework or workspace directory
klz dev --no-api                       # frontend only (uses KLOZON_BASE_URL from env/.env)
klz dev --api-url https://api.site.com # frontend only against an explicit external API
klz dev --no-web                       # local API only without starting the frontend

# Build production static artifacts into <workspace>/dist (supports --dir, -e <env>, --api-url, --no-api).
klz build
klz build --dir ./nextjs
klz build -e prod

# Preview the built <workspace>/dist output or a project/framework directory locally before release:
klz preview
klz preview --dir ./nextjs             # project/framework directory (or --dir ./static-dist for static HTML)
klz preview -e prod
klz preview --no-api   # static preview only without starting local API

# Export default runtime config.yaml (mirrors, ports, timeouts) and load via KLZ_CONFIG:
klz config export --out ./config.yaml
KLZ_CONFIG=./config.yaml klz config show
```

## CLI 1.3.0 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.0 templates require klz 1.3.0 exactly. The framework SDK packages have their own version (1.2.0). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Official 1.3.0 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.0 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.0 for base and blank and reads the v1.3.0 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.
