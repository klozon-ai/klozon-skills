# Klozon Skills

```text
 _  __ _     ______
| |/ /| |   |__  /
| ' / | |     / /
| . \ | |___ / /__
|_|\_\|_____/_____|
```

**Build, manage, and ship Klozon sites with your AI Agent.**

**English** | [简体中文](README.zh-CN.md)

The official Klozon AI Agent Skill for **Claude Code, Cursor, Antigravity, Codex**, and other clients that support Agent Skills. Once installed, your Agent can use the global `klz` CLI to initialize sites, design Schemas, manage content, connect MCP, and handle releases.

Skill instructions are written in English for consistent behavior across clients. Agent responses follow the language of your latest request; stored content stays in its original language unless you request translation or localization.

## Why Klozon Skills?

- **One entry point**: Start with `klozon`; the Skill loads only the relevant task guide.
- **Full site lifecycle**: From initialization and Schema design to publishing and deployment.
- **Safer operations**: Use least-privilege Tokens, dry-run previews, and explicit confirmation for high-risk writes.
- **Flexible access**: Work in a terminal-enabled Agent or connect an AI client through MCP.

## Capabilities

| Capability | What your Agent can help with | Guide |
| --- | --- | --- |
| Quickstart | Install `klz`, initialize a standalone site, and bootstrap an administrator | [Quickstart](references/quickstart.md) |
| Site architecture | Initialize sites, enable capabilities, import SQL Schemas, and export TypeScript types | [Site & Schema](references/site-schema.md) |
| Agent governance | Register Agents, configure RBAC, sync permissions, and manage Tokens | [Governance](references/governance.md) |
| Content authoring | Validate, create, patch, and bulk-import content; upload media | [Content](references/content-write.md) |
| Publishing | Review drafts and publish, archive, or bulk-update content safely | [Publishing](references/publishing.md) |
| Landing pages | Build structured campaign pages, sections, and conversion CTAs | [Landing pages](references/landing.md) |
| MCP integration | Configure Cursor or Claude Desktop, Tool allowlists, and two-phase writes | [MCP](references/mcp.md) |
| Named SQL views | Create and run reusable views for JOINs and complex aggregation | [Views](references/views.md) |
| Analytics | Aggregate stats and analyze business performance or conversions | [Analytics](references/analytics.md) |
| Orders | Review commerce orders and assist with fulfillment | [Orders](references/orders.md) |
| Financial audit | Reconcile orders, payments, and audit logs in read-only workflows | [Audit](references/audit.md) |
| Support & leads | Answer from a knowledge base and submit leads through `intake` | [Support API](references/support-api.md) |
| AI retrieval | Retrieve AI context, configure hybrid search, and rebuild vector indexes | [AI retrieval](references/ai-retrieval.md) |
| SEO / GEO | Manage metadata, JSON-LD, Sitemaps, and `llms.txt` | [SEO / GEO](references/seo.md) |
| Template & SDK | Develop templates with `@klozon/sdk`, framework adapters, and manifests | [Template SDK](references/template-sdk.md) |
| Release operations | Migrate databases, validate builds, and configure services, storage, and Redis | [Release](references/release.md) |

## Quick Start

### 1. Install the `klz` CLI

Verify that the standalone `klz` command is available on `PATH`:

```bash
klz version
```

If it is not installed:

- **GitHub Releases**: Download the binary for your operating system and architecture from `MQEnergy/klozon-releases`, place it at `/usr/local/bin/klz` or another `PATH` directory, and make it executable with `chmod +x`.
- **Upgrades**: Once any version is installed, run `klz upgrade`.

### 2. Install Klozon Skills

```bash
# Install into the current project or globally with the skills CLI
npx skills add MQEnergy/klozon-skills
```

Alternatively, clone the repository and copy its root directory (the directory containing `SKILL.md`) into the client's Skill directory:

```text
~/.agents/skills/klozon/       # Global installation
.agents/skills/klozon/         # Current-project installation
```

The installed directory must retain `SKILL.md`, `agents/`, and `references/`. The local repository directory may have any valid name; its name does not affect Skill discovery, routing, or response language.

### 3. Ask your Agent to build a site

Open an empty directory and send the following requests in order. Equivalent requests in other languages work as well.

```bash
mkdir my-site
cd my-site
```

**Initialize the site and database**

> Use the `klozon` Skill to initialize a standalone site in the current directory with the `corporate-showcase` preset and site key `my-site`. Complete administrator bootstrap, database migration, and default Agent registration, then explain how to start the local preview.

**Adjust the Schema and frontend types (optional)**

> Following the `klozon` Skill, add a `leadTime` field to `schemas/product.yaml` and export the latest TypeScript types.

**Enable MCP for clients without a terminal**

> Use the `klozon` Skill to register an `mcp-editor` Agent with the `publisher` role and issue a Token. Generate MCP JSON configuration for Cursor or Claude Desktop and verify the `klz mcp serve` handshake.

## Usage Examples

You do not need to memorize individual `klz` commands. Describe the outcome you want and let the Skill select the relevant guide.

**Create and review a product draft**

> Use Klozon MCP to inspect the `product` model fields and create a product draft. Show me the dry-run preview and `confirm_token`; submit the publication only after I confirm.

**Import an existing database Schema**

> Import `dump.sql` into the Klozon Schema with a dry run. Explain the field mappings and advisories before making any changes.

**Analyze cross-table data**

> Create a named SQL view that summarizes paid orders by product and month. Validate the view and show me the first results.

**Improve search visibility**

> Audit the site's SEO and GEO configuration, then recommend improvements to metadata, JSON-LD, the Sitemap, and `llms.txt`.

**Prepare a release**

> Check the database migrations, template build, service configuration, and media storage settings. List any blockers before deployment.

## Repository Structure

The repository root is the complete Klozon Skill; there is no intermediate `skills/klozon/` directory:

```text
klozon-skills/
├── SKILL.md                  # Entry point, routing, language rules, and global constraints
├── agents/
│   └── openai.yaml           # Agent client metadata
└── references/               # Task-specific guides, loaded on demand
    ├── quickstart.md
    ├── site-schema.md
    ├── governance.md
    ├── content-write.md
    ├── publishing.md
    ├── landing.md
    ├── mcp.md
    ├── views.md
    ├── analytics.md
    ├── orders.md
    ├── audit.md
    ├── support-api.md
    ├── ai-retrieval.md
    ├── seo.md
    ├── template-sdk.md
    └── release.md
```

See [SKILL.md](SKILL.md) for the complete routing table and operational rules.

## Safety Notes

- Preview high-risk writes with `--dry-run` and confirm the Diff before execution.
- Give each Agent its own least-privilege Token; never share privileged credentials.
- Keep write confirmations explicit when using MCP Tools.

## License

Licensed under the [Apache License 2.0](LICENSE).
