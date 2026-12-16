# Create a New Site (Fast Path)

Goal: a running site in ~8 tool calls. `@klozon-ai/core` and `@klozon-ai/astro` are public on npm, so a plain `pnpm install` works — never vendor or pack SDK tarballs.

## 1. Preflight (one call)

```bash
klz version && klz template list --format json
```

If `klz` is missing, install it per [quickstart.md](quickstart.md). If the catalog returns an HTTP error, see [troubleshooting.md](troubleshooting.md).

## 2. Ask the user once

Ask a single question covering only what you cannot infer: site name, purpose/industry, and (optionally) style. Pick the Starter yourself from the live catalog by matching the purpose to the Starter `id`/description; use the catalog `default` when unsure. Pick a `--style` from that Starter's `styles`. Do not ask about framework, database, industry, or directory — use defaults.

## 3. Init (one call)

```bash
klz init <site> --template curated:<id> --style <style> --root-dir <root> --all --non-interactive --git=false --format json
# Or for an AI-customized site starting from klozon-starter:
# klz init <site> --starter --root-dir <root> --all --non-interactive --git=false --format json
cd <root>/sites/<site>

# If already inside a standalone starter project (./template/template.yaml, no klozon.yaml),
# upgrade it in-place with server-side capabilities instead of running klz init:
# klz starter setup --format json
```

`--all` and `--install` default to true for local SQLite workspaces, so `klz init` bootstraps the admin token into `.env`, installs frontend dependencies, migrates the DB, and applies the preset/industry schemas. Do **not** repeat `db migrate`, `site init`, or `pnpm install`. Omit `--industry` unless the catalog says a pack is compatible. Keep `<root>` outside the Klozon source repository so its `AGENTS.md` is not loaded.

## 4. Learn the site (one call)

```bash
klz site describe --format json
```

This single call returns `siteConfig` (including `capabilities`), compact summaries of all schemas, content counts, and the template's `routes` / `editMap` / `generated` list. Call `klz schema show --type <t>` only when you need detailed constraints for a specific type.

## 5. Write content in bulk (upsert)

Put one JSON file per type in `./.drafts/` (named `<type>.json`, object or array), then apply across all types at once:

```bash
klz content apply --dir ./.drafts --dry-run --format json
klz content apply --dir ./.drafts --format json
```

`content apply` validates and upserts (creates missing slugs, merges patches into existing ones such as `site_config` or `home`). Add `--publish` only after the user approves publishing. Prefer `--with-examples` at init and patch over writing every record from scratch.

## 6. Verify once

```bash
klz check --format json
klz dev
```

`klz check` runs `schema export --ts`, `template check`, `route check`, `typecheck`, and `build` in one call with compact output. Report only the Site, API URL, and Web URL from `klz dev`.
