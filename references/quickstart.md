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

Run these commands from the intended parent directory. `klz init` creates `<root>/sites/<site>`; use `--root-dir` or `KLZ_ROOT_DIR` to control that root. Do not pre-create a nonempty site directory.

```bash
# 1) Generate the complete workspace (contracts, locked frontend, database, preset)
#    The default resolves the curated remote Starter from klozon-releases and locks it
#    by sha256. There is no built-in frontend fallback, so a cold cache needs network.
klz init my-site --root-dir ./klozon-root --git=false --format json

# 2) Enter the generated workspace and bootstrap the first administrator Token.
cd ./klozon-root/sites/my-site
#    The bootstrap secret file must use mode 0600 to prevent group/other reads.
klz token bootstrap-secret --secret-file ./bootstrap.secret --format json
klz token init --secret-file ./bootstrap.secret --format json

# 3) Export the Token for subsequent authenticated operations.
#    klz init already migrated the database, exported its snapshot, and applied
#    the Starter's corporate-showcase preset; do not repeat those steps here.
# macOS / Linux (bash/zsh):
export KLZ_TOKEN="<administrator-token-from-previous-step>"
# Windows (PowerShell):
# $env:KLZ_TOKEN="<administrator-token-from-previous-step>"
```

Inspect the returned selection, required capabilities, warnings, and recovery commands. The default is the curated `corporate-standard` Starter with `corporate-showcase`, resolved remotely and locked by integrity. For a different preset or additional default Agents, use `klz site enable-capability` or a separate explicitly requested `klz site init`; do not silently reinitialize an existing workspace.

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

# Start the backend API service
klz serve --host 127.0.0.1 --port 8080

# Or register a dedicated MCP Agent for an external AI client (publisher or drafter recommended)
klz agent register --name mcp-editor --role publisher --sites my-site --emit-token --format json
```

After receiving the `mcp-editor` Token, follow [mcp.md](mcp.md) to generate the client configuration and verify connectivity.
