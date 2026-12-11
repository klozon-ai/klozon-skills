# First-Time Installation and Standalone Site Setup

This guide targets a **standalone site workspace** that does not depend on the Klozon source repository. Run all operations through the standalone `klz` command on `PATH`.

## 1. Check the `klz` CLI

```bash
klz version
```

If the command is not found, use the official installation script. It detects the OS and architecture and verifies SHA-256. It installs to `/usr/local/bin` or `~/.local/bin` on macOS/Linux, and to `%LOCALAPPDATA%\Programs\klz` while updating the user PATH on Windows:

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/MQEnergy/klozon-releases/main/install.sh | sh

# Windows (PowerShell)
irm https://raw.githubusercontent.com/MQEnergy/klozon-releases/main/install.ps1 | iex
```

Options include `--version vX.Y.Z` for a specific release and `--dir <path>` for the installation directory on Unix. Verify the installation with `klz version`. Existing installations can use `klz upgrade`, or `klz upgrade --check` to check without upgrading, instead of rerunning the script. In network-restricted environments, set `KLZ_GITHUB_PROXY` to a comma-separated list of mirror prefixes.

## 2. Initialize a Standalone Site Workspace

Run these commands in the user's target site directory, such as `./my-site`:

```bash
# 1) Generate the default scaffold (schemas/, views/, presets/, template, etc.)
klz init --format json

# 2) Register the one-time bootstrap secret and issue the first administrator Token
#    The bootstrap secret file must use mode 0600 to prevent group/other reads.
klz token bootstrap-secret --secret-file ./bootstrap.secret --format json
klz token init --secret-file ./bootstrap.secret --format json

# 3) Migrate the database and export its structure snapshot (db/schema.snapshot.sql)
export KLZ_TOKEN="<administrator-token-from-previous-step>"
klz db migrate --format json

# 4) Initialize the site type (corporate-showcase | commerce-store | member-portal)
klz site init --site my-site --preset corporate-showcase --brand "My Brand" --title "My Official Site" --with-default-agents --format json
```

## 3. Verify Local Services and MCP

```bash
# Start the backend API service
klz serve --host 127.0.0.1 --port 8080

# Or register a dedicated MCP Agent for an external AI client (publisher or drafter recommended)
klz agent register --name mcp-editor --role publisher --sites my-site --emit-token --format json
```

After receiving the `mcp-editor` Token, follow [mcp.md](mcp.md) to generate the client configuration and verify connectivity.
