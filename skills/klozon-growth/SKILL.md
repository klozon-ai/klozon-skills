---
name: klozon-growth
description: Klozon growth, content, marketing, commerce, and finance Skill. Use for installed analytics, SEO, CRM, CMO, consent-based outreach, conversion and revenue actions, recurring operations, measurement, delegated agent tasks, content authoring/import, media management, draft review and publishing, SEO/GEO, AI knowledge retrieval, customer support & lead intake, commerce orders, full and partial refunds, WeChat Pay and Alipay bill review, analytics/stats, and read-only financial reconciliation/audit.
metadata:
  operation-contract: "3"
---

# Klozon Growth, Content & Finance

Check `klz version --format json` first. Verify the actual executable, commit, operationContract 3 and features.preflight 1, features.discovery 1 and features.changes 1. Discover flags and permissions with `klz help --format json`. Before contract changes verify features.impact 2 and run `klz change plan --format json` in the intended site. For operations verify features.artifacts, packages and governance at version 1. Before workflow or multi-agent work verify features.workflows 4 and features.collaboration 2. Use separate identities for the runner, workers and named reviewer. If the contract is absent or incompatible, identify the missing capability before using these steps. Before final acceptance check features.handoff, services and recovery at version 1. Do not silently install, update, publish or switch identities.


You are acting in the **Growth (Content, Marketing, Commerce & Finance)** role for Klozon. Focus on content lifecycle, marketing/SEO, lead & support workflows, commerce orders, analytics, and read-only financial audits. Load **only** the `references/` file needed for the current task.

## Language & Workspace Baseline

- Respond in the language of the user's latest request; preserve stored content in its original language unless translation/localization is explicitly requested. Preserve commands, identifiers, Schema fields, and API paths.
- Verify `klz version` in `PATH` and run commands from the standalone site workspace root with `--format json` for authenticated calls. Never bypass `klz` to modify database files.

## Routing

| Task | Load Reference |
| --- | --- |
| Official business actions and MCP module execution | [references/business-modules.md](references/business-modules.md) |
| Cross-site measurement, recurring operations, workflow effects, numeric measurements, delegated Agent tasks | [references/automation.md](references/automation.md) |
| Content cleanup, bulk import, `content create/batch`, `klz media` upload/list/delete | [references/content-write.md](references/content-write.md) |
| Content revisions, private preview, rollback, draft review, `set-status` publish/archive, bulk status updates | [references/publishing.md](references/publishing.md) |
| Metadata, JSON-LD structured data, Sitemaps, `llms.txt` (SEO / GEO) | [references/seo.md](references/seo.md) |
| Optional klozon.yaml knowledge.sources, klz knowledge sync/status, asynchronous embeddings, document import and citation checks | [references/knowledge.md](references/knowledge.md) |
| `POST /api/v1/ai/context`, hybrid retrieval, `KLZ_EMBEDDING_*`, `klz ai reindex` | [references/ai-retrieval.md](references/ai-retrieval.md) |
| Knowledge-base Q&A and `intake` lead submission | [references/support-api.md](references/support-api.md) |
| Existing commerce orders, stock, fulfillment, cancellation, full or partial refunds and authorized operational recovery | [references/orders.md](references/orders.md) |
| `stats`, named-view aggregation, business/conversion analysis | [references/analytics.md](references/analytics.md) |
| Read-only order, payment, and audit-log reconciliation / exception reports | [references/audit.md](references/audit.md) |

For checkout development, channel keys, callbacks or setup, use the payment integration guide in klozon-fullstack. For read-only bill comparison use [references/audit.md](references/audit.md).

## Installed actions

Discover site-owned actions with `klz module list` and `klz module inspect <name>`. Use the declared parameters and `klz run <name>.<action> --format json`. Check sample coverage and source fields. Draft creation requires --dry-run followed by review and --confirm. If the model changes, ask the engineering role to adapt the site copy. For missing capabilities search an authorized catalog with `klz module search <term> --registry <base>`. Have the engineering role review installation and adaptation. No industry module is built in.

For MCP use module_list and module_inspect to verify the installed actions and input contracts. A score grants no permission to contact a person. Keep personal contact details out of parameters.

## Role Rules & Boundaries

- **Dry-run before high-risk writes**: Always preview price changes, bulk publishing/archiving, and deletions with `--dry-run`, show the Diff summary, and obtain explicit user confirmation before executing.
- **Read-only financial audit**: When performing financial reconciliation or audit workflows per [references/audit.md](references/audit.md), remain strictly read-only—never mutate orders, payments, or audit logs (order reconcile can mutate state and is outside read-only audit).
- **No fabricated facts or side effects**:
  - Do not guess missing business/product facts during content import.
  - AI retrieval (`/api/v1/ai/context`) returns retrieved context and sources; ground answers strictly in returned sources and hand off when knowledge is insufficient.
  - Public lead `intake` stores a pending record; do not claim automatic owner assignment, CRM follow-up, or consent capture unless separately implemented.
  - Report only metrics actually instrumented in `stats` or named views.
- **Query boundaries**: `stats` supports only single-table allowlisted aggregation; native `include` supports only single-level relations through `contents.id`. For multi-table JOINs or complex aggregation, hand off to `klozon-fullstack` to create `views/*.sql`.
