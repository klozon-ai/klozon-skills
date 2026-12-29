# Klozon Skills

```text
  _  __ _     ______
| |/ /| |   |__  /
| ' / | |      / /
| . \ | |___  / /__
|_|\_\|_____|/_____|
```

**The AI Agent Skill for Klozon: a Schema-driven backend and governance platform shared by websites, apps, mini-programs, and AI clients.**

**English** | [简体中文](README.zh-CN.md)

The official Klozon AI Agent Skill for **Claude Code, Cursor, Antigravity, Codex**, and other clients that support Agent Skills. Klozon keeps service contracts and governance in one backend while different clients reuse the same site data and APIs. Once installed, your Agent can use the global `klz` CLI to initialize sites, design Schemas, manage content, connect MCP, integrate clients, and handle releases.

Skill instructions are written in English for consistent behavior across clients. Agent responses follow the language of your latest request; stored content stays in its original language unless you request translation or localization.

## Why Klozon Skills?

- **One entry point**: Start with `klozon`; the Skill loads only the relevant task guide.
- **Shared backend, many clients**: Websites, apps, mini-programs, and AI clients can consume the same governed service contracts.
- **Full platform lifecycle**: From initialization and Schema design to client integration, publishing, and operations.
- **Safer operations**: Use least-privilege Tokens, dry-run previews, and explicit confirmation for high-risk writes.
- **Flexible access**: Work in a terminal-enabled Agent or connect an AI client through MCP.

## Capabilities

| Capability | What your Agent can help with | Guide |
| --- | --- | --- |
| New site (fast path) | Create a site end-to-end with live Starter selection, bulk content import, and one-pass verification | [New site](skills/klozon-fullstack/references/new-site.md) |
| Edit existing site | Change copy, styles, sections, or fields at the lowest-cost layer without scanning large templates | [Edit site](skills/klozon-fullstack/references/edit-site.md) |
| Quickstart | Install `klz`, use non-default/offline Starter sources, and run `klz dev` / `build` / `preview` | [Quickstart](skills/klozon-fullstack/references/quickstart.md) |
| Site architecture | Initialize sites, upgrade Starters safely, enable capabilities, import SQL Schemas, and export TypeScript types | [Site & Schema](skills/klozon-fullstack/references/site-schema.md) |
| Client integration | Connect web, app, mini-program, and other HTTP clients to the same Klozon service contracts | [Client integration](skills/klozon-fullstack/references/client-integration.md) |
| Agent governance | Register Agents, configure RBAC, sync permissions, manage Tokens, and maintain job roles with `klz role` | [Governance](skills/klozon-orchestrator/references/governance.md) |
| Agent team roles | Use the `orchestrator` / `developer` roles, dispatch parallel tasks with private leases, and independently accept joined results | [Agent team roles](skills/klozon-orchestrator/references/agent-team-roles.md) |
| Content authoring | Validate, create, patch, and bulk-import content; upload media | [Content](skills/klozon-growth/references/content-write.md) |
| Publishing | Review drafts and publish, archive, or bulk-update content safely | [Publishing](skills/klozon-growth/references/publishing.md) |
| Landing pages | Build structured campaign pages, sections, and conversion CTAs | [Landing pages](skills/klozon-fullstack/references/landing.md) |
| Official site modules | Use analytics, SEO, CRM, CMO, outreach, conversion and revenue actions | [Official site modules](skills/klozon-growth/references/business-modules.md) |
| Multi-site governance | Inspect independent sites, review grouped changes and isolate workers | [Multi-site governance](skills/klozon-orchestrator/references/fleet.md) |
| MCP integration | Configure Cursor or Claude Desktop, Tool allowlists, and two-phase writes | [MCP](skills/klozon-orchestrator/references/mcp.md) |
| Named SQL views | Create and run reusable views for JOINs and complex aggregation | [Views](skills/klozon-fullstack/references/views.md) |
| Analytics | Aggregate stats and analyze business performance or conversions | [Analytics](skills/klozon-growth/references/analytics.md) |
| Editable modules | Search catalogs, inspect dependencies, adapt source and distribute tested archives | [Module guide](skills/klozon-fullstack/references/modules.md) |
| Recurring operations | [Author contracts](skills/klozon-fullstack/references/automation.md), [delegate tasks](skills/klozon-growth/references/automation.md) and monitor runs | [Schedules and approvals](skills/klozon-orchestrator/references/automation.md) |
| Cross-domain workflows | Coordinate content, AI support, lead intake, client delivery, governance, and measurement | [Platform workflows](skills/klozon-fullstack/references/platform-workflows.md) |
| WeChat Pay and Alipay | Web QR, mini programs, apps, setup previews and callback checks | [Payment integration](skills/klozon-fullstack/references/payments.md) |
| Commerce operations | Stock, fulfillment, full and partial refunds, legacy detection | [Orders](skills/klozon-growth/references/orders.md) |
| Financial audit | Reconcile orders, payments, and audit logs in read-only workflows | [Audit](skills/klozon-growth/references/audit.md) |
| Support & leads | Answer from a knowledge base and submit leads through `intake` | [Support API](skills/klozon-growth/references/support-api.md) |
| AI retrieval | Retrieve AI context, configure hybrid search, and rebuild vector indexes | [AI retrieval](skills/klozon-growth/references/ai-retrieval.md) |
| SEO / GEO | Manage metadata, JSON-LD, Sitemaps, and `llms.txt` | [SEO / GEO](skills/klozon-growth/references/seo.md) |
| Template & SDK | Develop templates with `@klozon-ai/core`, framework adapters, and manifests | [Template SDK](skills/klozon-fullstack/references/template-sdk.md) |
| Release operations | Migrate databases, validate builds, and configure services, storage, and Redis | [Release](skills/klozon-fullstack/references/release.md) |
| Declarative business routes | Declare business endpoints with `routes/*.yaml` + `sql/*.sql`, validate them, and call `/api/v1/ext/{id}` | [Declarative routes](skills/klozon-fullstack/references/declarative-routes.md) |
| Database schema changes | Run site-local migrations, apply `db:migrate` permission tiers, protect engine tables, and gate production DDL | [DB permissions](skills/klozon-fullstack/references/db-permissions.md) |

## Quick Start

### 1. Install the `klz` CLI

Verify that the standalone `klz` command is available on `PATH`:

```bash
klz version
```

If it is not installed:

- **GitHub Releases**: Download the binary for your operating system and architecture from [`klozon-ai/klozon-releases`](https://github.com/klozon-ai/klozon-releases), place it at `/usr/local/bin/klz` or another `PATH` directory, and make it executable with `chmod +x`.
- **Upgrades**: Once any version is installed, run `klz upgrade`.

### 2. Install Klozon Skills

```bash
# List all available Skills in this repository
npx skills add klozon-ai/klozon-skills --list

# Install all Skills (klozon, klozon-fullstack, klozon-growth, klozon-orchestrator)
npx skills add klozon-ai/klozon-skills --all

# Or install only a specific role Skill
npx skills add klozon-ai/klozon-skills --skill klozon-growth
```

Alternatively, clone the repository and copy the desired role Skill directory (under `skills/`) into your client's Skill directory:

```text
~/.agents/skills/klozon-fullstack/       # Global installation (per role)
.agents/skills/klozon-growth/         # Current-project installation (per role)
```

Each installed role directory must retain its `SKILL.md`, `agents/`, and `references/`.

### 3. Ask your Agent to build a site

Open an empty project directory (or a parent workspace directory) and send the following requests in order. Equivalent requests in other languages work as well. If the current directory is empty, the workspace is initialized directly in `.`; if in a parent directory, it is created in `./my-site`.

```bash
mkdir my-site
cd my-site
```

**Initialize the site and database**

> Use the `klozon` Skill to create a standalone site with `klz new my-site --dir . --format json` in this empty directory. Use the published default template, report its resolved version and verify the preview with `klz dev`. Keep credentials private.

For a styled or blank Starter, add `--starter base` or `--starter blank`. These commands only fetch published versions. If a needed change is unavailable, report it before changing the plan.

Frontend code, SSR, build and packaging scripts must never connect directly to a database, even for read-only queries. Use the official SDK or documented `klz serve` API and verify business data on a rendered page.

For a single-language site with optional samples, confirm `features.singleLocale=1`, `features.industryExamples=1` and template support. Follow [site acceptance](skills/klozon-fullstack/references/site-acceptance.md). Require `features.mediaPermissions=1` before using `media:upload` as an upload-only grant.

**Adjust the Schema and frontend types (optional)**

> Following the `klozon` Skill, add a `leadTime` field to `schemas/product.yaml` and export the latest TypeScript types.

**Enable MCP for clients without a terminal**

> Use the `klozon` Skill to register an `mcp-editor` Agent with the `publisher` role and issue a Token. Generate MCP JSON configuration for Cursor or Claude Desktop and verify the `klz mcp serve` handshake.

### Optional AI support

Enabling `aiSupport` leaves provider selection to the site operator. Ollama is never loaded automatically. Check `klz doctor --format json` after setup. Configure `KLZ_LLM_ENDPOINT`, `KLZ_LLM_MODEL` and a hosted provider’s `KLZ_LLM_API_KEY` in local `.env`. Optional `KLZ_EMBEDDING_*` settings enable vector retrieval. Without them, retrieval uses full-text search. Configure `.env.prod.local` separately for `klz serve -e prod` and restart after changes. See [AI support setup](skills/klozon-fullstack/references/ai-support.md).

Site modules own recommendations, prompt text, inquiry classification and channel validation. Workflows explicitly expose support.actions and declare runner identity and field mappings. Use site_config for branding and optional klozon.yaml knowledge.sources for citation links. See [support workflow bindings](skills/klozon-fullstack/references/ai-support.md#site-actions-through-workflows).

### Site knowledge

Only sites that need knowledge synchronization declare `knowledge.sources` inside `klozon.yaml`. Review `klz knowledge sync --dry-run`, confirm the reviewed snapshot and verify background indexing separately with `klz knowledge status`. Static rendering remains independent. Follow the [knowledge import procedure](skills/klozon-growth/references/knowledge.md) to sync reviewed documents. Search, context and chat share retrieval. Read-only Q&A needs no workflow runner. Business operations require separate authorization.

## AI Roles and Usage Examples

Use the same Klozon Skill as an AI assistant for different business roles. You do not need to memorize `klz` commands: choose a scenario, replace the example names with your own, and describe the outcome you want.

| Your role | What AI can do | Example outcomes |
| --- | --- | --- |
| Site creator | Start a corporate, commerce, or member site from an empty directory | Site config, database, initial content structure, and local preview |
| Developer | Design Schemas, build templates, connect frontend data, and validate releases | Schema files, TypeScript types, frontend components, and build checks |
| Client integrator | Connect websites, apps, or mini-programs to the same Klozon API contracts | Client-specific API integration without duplicating backend rules |
| Content operator | Create and update products, articles, pages, media, and publishing workflows | Reviewable drafts, landing pages, and controlled publishing |
| SEO / growth operator | Improve search visibility, AI retrieval, and campaign conversion | Metadata, JSON-LD, Sitemap, `llms.txt`, and campaign pages |
| Sales & lead generation | Build product and FAQ knowledge, create lead-capture pages, and connect intake | Searchable knowledge, lead forms, and pending lead records |
| Analyst | Query business data and build reusable cross-table reports | Stats summaries, named SQL views, and exception reports |
| Site administrator | Configure Agent permissions, MCP access, services, and deployments | Scoped Tokens, client configuration, audit checks, and release checks |

These are **usage roles**, not fixed user personas. One person can use all of them. Each AI Agent should still have its own least-privilege Klozon Token.

### Create a Website

Use this when you have only an empty directory and a business idea.

> I run an industrial equipment company. Use the `klozon` Skill to create a corporate website in the current directory with the site key `acme-industrial`. I need product listings, company news, an About page, and a contact form. Choose the appropriate preset, initialize the database and default Agents, and create the required Schemas. Explain what you will change before writing, then set up the local preview and summarize the administrator login and next steps.

**Expected result:** A runnable site workspace with product, news, page, and contact-related structures, plus clear instructions for previewing and managing the site.

### Developer: Build a Product Page

Use this when the site structure exists and you need frontend or Schema work.

> Add `leadTime`, `warrantyMonths`, and a `gallery` media field to the product Schema. Export updated TypeScript types, update the existing frontend template to render a product detail page, and include product JSON-LD. Run the template's typecheck and build commands. Do not change unrelated content or publish anything.

**Expected result:** Updated Schema and types, a working product detail template, and verification results ready for review.

### Client Integrator: Reuse Klozon Services in an App

Use this when an app or mini-program should use the same site content and business contracts as the website.

> Integrate the product catalog and lead form for our mini-program using the existing Klozon service contracts. Check the site's Schema and capabilities first. Use documented HTTP endpoints, keep privileged Tokens out of the client, and do not invent auth or business routes. Show the API calls and test plan; do not change the backend or submit real personal data.

**Expected result:** A client integration plan using the same governed site services, with explicit boundaries for public reads, protected operations, and lead submission.

### Content Operator: Prepare a Product Launch

Use this for repeatable content work with human review.

> Using the product information in `launch-brief.md`, create one product draft and three related FAQ drafts. Check all fields against the current Schemas, upload any required media, and keep every item in draft status. Show me the validation results and a summary of the changes. Do not publish until I explicitly approve.

**Expected result:** Validated, reviewable content drafts with media references and no unapproved publishing.

### Growth Operator: Launch a Campaign and Improve SEO

Use this when you need a campaign page rather than a general technical audit.

> Create a landing page for our spring industrial-equipment campaign targeting factory procurement managers. Use only claims and prices supported by `campaign-brief.md`. Add a clear contact CTA, campaign metadata, and appropriate structured data. Check the Sitemap and `llms.txt`, then validate the page and show me a draft preview. Do not publish it yet.

**Expected result:** A campaign landing page draft with a working CTA plan, search metadata, and validation results.

### Sales: Capture and Qualify Leads

Use this to turn existing site content into a lead-generation workflow.

> Review our published products and FAQs, then create a consultation page for customers who need help selecting equipment. Include fields for company, contact details, equipment requirements, budget range, and expected purchase date. Verify that the lead type and `leadForm` capability are configured, validate a sample submission, and explain where the team can review pending leads. Use test data only and do not submit real personal information.

**Expected result:** A lead-capture workflow with a validated Schema, working intake configuration, and clear lead review steps.

### Storefront development · WeChat Pay and Alipay

> Add web QR, WeChat mini program and Alipay app payments to an existing Klozon project. Check CLI, template and commerce versions and list the settings needed per client. Preview only. Do not expose secrets, change production or initiate transactions.

**Expected result** — The agent distinguishes legacy deployments, checks the adapter, identity, client SDK, routes, callbacks and stock, then lists pending approvals and merchant tests. [Integration guide](https://klozon.pages.dev/en/docs/payments)

### Analyst: Report Sales by Product

Use this when single-table statistics are not enough.

> Create a read-only report of paid orders grouped by product and month for the last six months. If cross-table aggregation is required, create and validate a named SQL view. Show the totals, highlight unusual changes, and do not modify orders, payments, or customer records.

**Expected result:** A reusable report or named view with aggregated results and notable trends.

### Administrator: Connect an AI Client Safely

Use this when an AI client needs access without unrestricted administrator permissions.

> Create an Agent named `content-mcp` for the `acme-industrial` site. Restrict it to product, FAQ, and page content, grant only the permissions needed to create drafts, and issue a Token with an appropriate expiration. Generate the Cursor MCP configuration, verify the connection, and show me how to revoke the Token. Do not expose the Token in documentation or logs.

**Expected result:** A scoped AI integration with limited site and content access, verified MCP connectivity, and revocation instructions.

## Repository Structure

All Skills live under `skills/` (no root `SKILL.md`, so `npx skills add` discovers all Skills as a multi-skill package):

```text
klozon-skills/
└── skills/
    ├── klozon/                       # Lightweight role router and global baseline
    │   ├── SKILL.md
    │   └── agents/openai.yaml
    ├── klozon-fullstack/                   # Site init, Schema, landing, templates, routes, views, DB, releases
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   └── references/               # new-site, edit-site, troubleshooting, quickstart, site-schema, landing, template-sdk, client-integration, declarative-routes, views, db-permissions, release, platform-workflows
    ├── klozon-growth/                   # Content, publishing, SEO, leads, orders, analytics, audit
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   └── references/               # content-write, publishing, seo, ai-retrieval, support-api, orders, analytics, audit
    └── klozon-orchestrator/                  # Agent team roles, RBAC governance, Tokens, MCP
        ├── SKILL.md
        ├── agents/openai.yaml
        └── references/               # governance, agent-team-roles, mcp
```

See [skills/klozon/SKILL.md](skills/klozon/SKILL.md) for the role router and global baseline.

## Safety Notes

- Preview high-risk writes with `--dry-run` and confirm the Diff before execution.
- Give each Agent its own least-privilege Token; never share privileged credentials.
- Keep write confirmations explicit when using MCP Tools.

## License

Licensed under the [Apache License 2.0](LICENSE).

## Verify the installed CLI and Skill contracts

Run `python3 scripts/verify-cli.py --klz /path/to/klz`. Optionally add `--installed ~/.agents/skills` to detect Markdown drift. This read-only check verifies capability metadata, documented command paths and flags. Exercise actual workflows with scoped identities separately. Add `--shop /path/to/klz-shop` to check standalone service command examples.

Run `python3 scenarios/lifecycle.py --klz /path/to/klz` to verify site creation, the first delivery, false-success prevention, drift and suspension in a disposable workspace. The report measures CLI calls and elapsed time, not model quality or provider costs.

Pass `--payment-extension /absolute/path/to/cli.mjs` to verify a reviewed payment extension. The default payment check only validates documented syntax and does not execute site code.

## CLI 1.3.2 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.2 templates require klz 1.3.2 exactly. The framework SDK packages have their own version (1.2.1). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Official 1.3.2 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and klz v1.3.2 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.2 for base and blank and reads the v1.3.2 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.
