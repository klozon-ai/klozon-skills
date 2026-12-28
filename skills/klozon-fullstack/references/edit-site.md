# Modify an Existing Site

Start from the cheapest layer that satisfies the request. Do not read the whole `template/` tree.

Use `klz doctor --format json` once to locate the frontend and identify the active Agent. Request only `klz site describe --type <type> --format json` when the target type is known. Resolve <frontend> from klozon.yaml. Common layouts include template and template/astro. The template.routes, template.editMap and template.generated fields are optional. When absent, inspect the template README or the relevant page. Keep upload queues outside the content directory.

Trace the affected business data from the page or export script to the official SDK or documented `klz serve` API. Frontend code, SSR, middleware, build and packaging scripts must never connect directly to a database, even for read-only access. If a legacy reader uses a database file, driver or private snapshot, disclose it and use the supported contract. If migrating would change content visibility, get approval first.

For review before changing live content, prefer `klz content revision create --type <type> --slug <slug> --file patch.json --format json` after a dry run. Preview the resulting ID via `klz content revision preview --type <type> --slug <slug> --id <id> --format json`. Keep the process open and use `klz dev --api-url <apiUrl> --host 127.0.0.1 --web-port 4322` locally. Hand off the ID and diff to the publisher. Never publish to preview. Ordinary unpublished drafts still use CLI review.

Only in local revision preview, a 404 with PREVIEW_SCOPE_EXCLUDED on site_config permits a minimal preview label with business capabilities disabled. Keep the Agent scope unchanged. An ordinary missing configuration or failed API request must still fail closed.

Before renaming a field or changing its meaning, inspect installed actions with `klz module list` and [adapt local modules](modules.md). Confirm sample outputs after editing.

For an existing single-language site, keep all new UI, content, navigation and metadata in `public.defaultLocale`. Preserve `public.singleLocale`. Do not reinitialize to change language, rerun sample seeding, or assume a language setting translates existing content. Review any content conversion separately. For new assets check the [media permissions](../../klozon-growth/references/content-write.md) on the installed CLI.

## Decision table

| Request | Change here | Commands |
| --- | --- | --- |
| Copy, prices, FAQ, nav, SEO text, hero text | Klozon content | `klz content get` → patch JSON → `content update --dry-run` → `content update` |
| Brand name, logo, header/footer nav, locale | `site_config` record | same as above, `--type site_config --slug site-config` |
| Colors, fonts, radius, dark/light | `<frontend>/src/styles/tokens.css` (then `global.css`) | edit; no schema or type changes |
| Whole visual preset | Starter style | `klz site upgrade-template` / re-init with another `--style` only if the user accepts template replacement |
| New/changed section layout | The one page/component named in `template/README.md` route table | edit that file only |
| New field shown on the page | `schemas/*.yaml` → export types → template | `klz schema export --ts ...`, then typecheck |
| Ranking / join / aggregate | `views/*.sql` | see [views.md](views.md) |
| Write endpoint (form, refund, state change) | `routes/*.yaml` + `sql/*.sql` | see [declarative-routes.md](declarative-routes.md) |
| New page/feature on an AI starter site | Compose from `template/DESIGN.md` patterns | read `DESIGN.md` first, then edit only the new files |

## Style consistency (AI starter sites)

When `template/DESIGN.md` exists, the site was built style-first ([new-site.md](new-site.md)). Read it before any page or feature work, and keep every change inside its contract:

- Use only the tokens in `tokens.css` / `global.css` (CSS variables or Tailwind theme). No hard-coded hex colors, px font sizes, or ad-hoc shadows or radii.
- In Astro/React + Tailwind projects, prefer Tailwind CSS utility classes over custom `.css` files, component `<style>` blocks, or inline `style` attributes (reserve custom CSS/inline styles for `tokens.css` / `global.css` theme rules, complex `@keyframes`, `.prose` overrides, or runtime-computed values).
- Build new UI from the listed section patterns and primitives. If a new primitive is truly needed, add it once and record it in `DESIGN.md`.
- To change the whole look, re-run `klz template style apply --out .../styles/tokens.css` (never target `global.css` directly, as `style apply` overwrites the whole file) and update `DESIGN.md`. Do not restyle pages one by one.

## Rules to save tokens

- Start unfamiliar workspaces with one `klz site describe --format json` call to get `siteConfig`, schema summaries, `routes`, `editMap`, and `generated` files to skip.
- **Never** read or grep files listed in `template.generated` or large generated components in `template/src/components/` (over ~20KB, e.g. hero rigs, `*-body.txt`, `i18n.ts`). Open only the single file mapped to the target route.
- Fetch one record, not full lists: `content get --slug <slug>`; when listing, always project fields: `klz content list --type <t> --fields slug,title,status --limit 10 --format json`.
- Batch multi-record or multi-type edits with `klz content apply --dir ./.drafts/content --dry-run` then `klz content apply --dir ./.drafts/content`. Changing a published record requires publish permission even without a status field. Review the plan before executing and obtain explicit confirmation for high-risk changes.
- Content edits take effect without a rebuild in `klz dev`; run `klz check` only after touching `template/`, `routes/`, or `schemas/`.
- **Prefer `klz dev` / `klz check` over raw `pnpm`/`npm` commands** when editing frontend code so the local API and `KLOZON_*` env injection stay connected; only run `pnpm` directly when strictly debugging isolated static UI/styles without data.
- Copy or visual tweaks never need `schema show`, `template check`, or `db migrate`.

## Verify (pick the smallest that applies)

- For published edits compare the expected field on the API and the rendered page. API-backed dev only serves published content. For drafts show the CLI diff, never auto-publish for preview. Static releases require rebuilding.
- Style/template/schema edit: `klz check --format json` (pass `--skip-build` for fast typecheck-only iterations).

For local revision previews require `features.revisionMedia=1` when testing local media. Bind both processes to loopback. Treat the API URL as a private capability. Pass it only to the SSR process through the development session. Use the local gateway for browser assets. Check that a referenced ready asset renders, an unreferenced key returns 404 and rendered HTML contains no private preview URL. Never record preview addresses in screenshots, logs or task inputs.

## Workspace and content rules

- Check `requires.engine` and `requires.features` in klozon.yaml before loading contracts. Preserve the starter lock. Review the generated AGENTS.md section with `klz workspace sync --agents --dry-run --format json`. Keep custom policy outside managed markers. After reviewing changes use `klz workspace sync --agents --format json`.
- Use `immutable: true` for permanent payload identifiers. Never recycle a saved model index. Use `media: true` with `assetKind: image` or `assetKind: file` for managed references. Check site, MIME, ready status, draft references and publication graph. Explicitly review all publishCheck changes and verify stored rows before activation.
- SSR must use the configured runtime URL ahead of build-time defaults. Prefer scoped SDK projections. The documented GET /api/v1/content-revision?site=... returns data.revision for public SDK caches. Recheck after loading, evict on change or error, and bypass shared caching for private revision previews. Only an explicit mock opt-in during standalone development may load sample data.
- Require `features.workspaceRequirements`, `features.workspaceAgents`, `features.immutableFields`, `features.managedMedia`, `features.contentRevision` and `features.runtimeIdentity` for these operations. Use the matching runtime supplied by `klz deploy bundle --mode docker`. An explicit binary is an offline or test override. Never distribute the local candidate.
