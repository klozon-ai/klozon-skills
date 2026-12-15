---
name: klozon
description: Lightweight router for Klozon's role-based Skills (klozon-product, klozon-ops, klozon-builder, klozon-admin). Use when a Klozon task spans multiple roles or when no specific role Skill is already active. Prefer invoking the matching role Skill directly.
---

# Klozon Platform Router

Klozon provides a shared, Schema-driven backend and governance plane consumed by websites, apps, mini-programs, and AI clients.

To keep context focused, Klozon instructions are split by **team role** under `skills/`. **Route to and load only the single role Skill (and specific `references/` file) required for the current task.**

## Language Rule

Respond in the language of the user's latest request. Preserve commands, identifiers, Schema fields, API paths, and stored content language unless translation is requested.

## Role Routing

| Role Skill | When to Use | Path |
| --- | --- | --- |
| `klozon-product` | `klz` install, `klz init`, Starters, Schema design/import, TS types, landing page planning, cross-domain overview | [skills/klozon-product/SKILL.md](skills/klozon-product/SKILL.md) |
| `klozon-ops` | Content authoring/import, media, publishing (`--dry-run`), SEO/GEO, AI retrieval, support & leads (`intake`), orders, analytics, read-only financial audit | [skills/klozon-ops/SKILL.md](skills/klozon-ops/SKILL.md) |
| `klozon-builder` | Templates & `@klozon-ai/core`, app/mini-program integration, declarative routes (`routes/*.yaml`), named SQL views (`views/*.sql`), DB migrations, `klz build` / `preview` / release | [skills/klozon-builder/SKILL.md](skills/klozon-builder/SKILL.md) |
| `klozon-admin` | Agent registration, RBAC & Tokens, `klz role`, team roles (`orchestrator`/`developer`, `goal`/`task`), MCP integration | [skills/klozon-admin/SKILL.md](skills/klozon-admin/SKILL.md) |

## Global Baseline

1. **Verify CLI first**: Run `klz version` before any workflow; run commands from the standalone site workspace root and use `--format json` for authenticated calls.
2. **No DB bypass**: Never bypass `klz` to edit database files directly.
3. **Dry-run high-risk writes**: Preview price changes, bulk publishing, refunds, and deletions with `--dry-run` and obtain confirmation before execution.
4. **No fallback HTML on uninitialized workspaces**: If `klz` is missing or the workspace is uninitialized, follow [skills/klozon-product/SKILL.md](skills/klozon-product/SKILL.md) instead of writing standalone HTML.
5. **Respect role boundaries**: Load only the needed `references/<file>.md` inside the target role directory.
