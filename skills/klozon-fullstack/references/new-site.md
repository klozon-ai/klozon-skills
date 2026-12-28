# Create a site

For combined onboarding, single-language sites, sample content or preflight-only module requests, follow [site acceptance](site-acceptance.md). Check actual data and routes before reporting the preview complete.

For an online store, distinguish order inquiries from collecting payment. For web, mini-program or App checkout, use [payments.md](payments.md) before selecting services or enabling any channel.

Use the user’s materials for names, copy and contact details. Ask once for missing essentials. Omit unverified claims and prices.

Default to a template and only the selected modules. Keep site settings in klozon.yaml. Do not scaffold extra root files for optional features. Only add a knowledge section and passage schema when needed. The CLI maintains lock entries. Use local .env and deployed .env.<name>.local for credentials.

Leave optional directories absent until used. Expect `deploy.envs.test` and `deploy.envs.prod` in new klozon.yaml files with blank mode and project fields. Preserve those placeholders for local preview. Existing sites without profiles remain valid. Configure only the requested target after previewing `klz deploy init` with `--dry-run`. New Starter and industry sites leave AI support disabled. Basic answers do not need `KLZ_SUPPORT_TOKEN`. Only configure a scoped backend token for explicitly bound support workflows.

For a static site, check features.cloudflarePagesOnly=1 and follow [Pages only](release.md#cloudflare-pages-only). Ask about any server-side requirements before suggesting a backend. Never provision a cloud database for a Pages-only request.

For Cloudflare full-stack hosting, keep development on SQLite. Use the [Cloudflare deployment guide](release.md) for D1, Supabase, Neon or MySQL. Check features.cloudflareDatabase before choosing managed PostgreSQL. Check cloudflareMySQL for MySQL, cloudflareR2 for native media, and cloudflarePrepare before offering first-launch setup. Keep the API in Containers and distinguish package-only delivery from a confirmed release.

## 1. Choose the path

Run `klz version`. For an existing directory inspect `klz doctor --dir <dir> --format json`. Read data.issues even on failure. For an existing workspace follow [edit-site.md](edit-site.md). When a standalone Starter already exists and the user wants a backend, run `klz site attach` there. For intentional frontend-only work use `klz template scaffold <site> --out <dir>` followed by `klz dev --no-api` after dependencies are installed.

For a fresh site use one command below. A missing target is created automatically. In a completely empty project use `--dir .`. For directories with metadata or files choose a new child. Use `--git=false` inside an existing repository. Run `klz template list --format json` only when choosing an industry layout.

```sh
klz new <site> --template <id> --format json
klz new <site> --starter base --format json
klz new <site> --starter blank --format json
klz new <site> --headless --format json
```

The default is corporate-standard. For a styled template use `--style <style> --accent "#3366cc"` when known. Use base for a custom bilingual design, blank for no preset CSS or navigation, headless for API-only.

Use the published catalog, npm Starter or a verified published HTTPS package. Do not make setup depend on a local checkout, absolute path or private package cache. Report the resolved source and version. If a requested fix is unpublished, explain what the available version lacks. Do not silently switch templates or install a development copy.

## Database portability

- Check `klz version --format json`. With `features.networkDatabaseInit=1`, `klz new` accepts `--database sqlite` (default), `mysql` or `postgres`. For a network target first verify an authorized empty database. Supply `KLZ_DB` privately in the process environment. Align `KLZ_DB_DRIVER` if set. Never pass a DSN in command arguments or log it. A new full workspace stores the connection and initial credential in private .env. Do not bootstrap twice.
- Changing a connection does not move data. For existing sites export a business bundle with `klz data export --with-media`. Initialize the empty target separately, verify migrations, review `klz data import --dry-run` before approval and test the resulting API. Keep operational identities separate. With `features.bundleContentTimes=1` check IDs, timestamps (including null), order, relation targets, media and draft visibility. Keep the old store until verification.
- Check ordered IDs and field names/types for each supported view. Quote PostgreSQL camelCase aliases. Test tied sort keys and real page boundaries. Never patch a frontend for a database dialect.

For example, use one of these commands in a fresh parent directory after selecting the intended empty database. Do not run both commands for one site.

~~~sh
klz new my-site --template corporate-standard --database mysql --locale zh-CN --format json
klz new my-site --template corporate-standard --database postgres --locale zh-CN --format json
~~~

### Language and sample data

Check `klz version --format json` and `klz help --format json` first. When `features.singleLocale=1`, pass `--locale zh-CN` for Chinese only or `--locale en` for English only. Confirm that the selected framework declares `singleLocales`. Older templates can lack support even with a newer CLI. If unavailable, report the missing version before considering adaptation. Omit the flag to preserve the template's language options. Setting only the default language leaves other languages available.

When `features.industryExamples=1`, use `--with-examples` only if the user wants published fictional samples in a new, authorized preview site. In a fresh workspace this is an explicit opt-in. Do not combine it with headless or frontend-only creation. Read `data.exampleCounts` and warnings, then independently compare with `site describe` and actual links. Starter presets and optional industry samples are separate. Never reapply initial samples over edited content.

```sh
klz new my-site --template corporate-standard --style minimal-light --database sqlite --locale zh-CN --with-examples --format json
```

## 2. Continue from the resulting workspace

Read siteDir, warnings, recovery and next. When install fails after initialization, enter siteDir and follow [troubleshooting.md](troubleshooting.md). Never repeat init, setup or token bootstrap. If you deliberately used `--install=false`, install dependencies in the actual frontend directory while preparing the content.

```sh
klz doctor --intent build --format json
klz site describe --format json
```

If published site_config enables aiSupport, inspect doctor notices and follow [AI support setup](ai-support.md). Report missing model configuration without choosing a provider or blocking other setup.

Use data.frontend from the report. New full sites use template/, existing attached starters commonly use template/astro/. For headless sites skip all frontend tasks. Inventory contentCounts before reusing slugs. Inspect template.routes, editMap and generated only when present.

## 3. Lock custom design before adding pages

For custom sites write template/DESIGN.md. Use existing generated tokens when available. Blank has no preset tokens. Preserve Tailwind imports and dark mode rules.

- **Identity**: style name, accent hex, tone (e.g. "industrial, calm, high-contrast").
- **Tokens**: the color, font, radius, spacing, and shadow CSS variables from `tokens.css` / `global.css`. Components use **only** these (via CSS variables or Tailwind theme) — never hard-code hex colors, px font sizes, or ad-hoc shadows.
- **Tailwind-first styling**: For Astro/React + Tailwind projects, use Tailwind CSS utility classes (with `tokens.css` / `@theme` variables) for layout, spacing, typography, and states. Avoid creating extra `.css` files, component `<style>` blocks, or inline `style` attributes except for `tokens.css` / `global.css` theme rules, complex `@keyframes`, rich-text `.prose` styles, or runtime-computed values (e.g. coordinates, progress).
- **Section patterns**: reusable sections (hero, feature grid, case cards, CTA band, FAQ, contact) and their component files.
- **Component inventory**: UI primitives (button, card, badge, section header). Compose new pages from these; add a primitive only when none fits, and record it here.

## 4. Apply and verify

Use `schemas/*.yaml` and declare the consumed types and fields in `template.manifest.json`. Use the official SDK or documented `klz serve` API for every business model, including feeds and sitemaps. Frontend code, SSR, middleware, build and packaging scripts must never connect directly to a database, even for read-only access.

Keep only content JSON under .drafts/content/. For remote media, upload a separate .inputs/media.json queue with `klz media batch --file ./.inputs/media.json --format json` and substitute returned keys. Local media fields support automatic upload.

```sh
klz content apply --dir ./.drafts/content --dry-run --format json
```

Review changed values and publication status. Existing live records remain live unless explicitly transitioned. For isolated edits of published content follow [edit-site.md](edit-site.md). Obtain confirmation for price changes, batch publication, archiving or deletion. Repeat the reviewed command without --dry-run only when authorized.

Run `klz check --profile quick --format json` for contract feedback and `klz check --profile release --format json` on trusted code after contract or frontend changes. Start `klz dev` or `klz serve` for headless. Verify a published business record against both the API and the rendered page. Verify manifest coverage including `include` targets. Use the [HTTP checks](site-acceptance.md#template-contracts-and-http-checks) for multi-page exports, 404s and 5xx errors. Test the frontend with API access but without database access. For sites with a sitemap, verify `/sitemap.xml` returns XML with canonical URLs. Reject catch-all HTML. Review ordinary drafts through the CLI. Never publish an ordinary draft just for preview. Report the site, URLs, visibility and any unresolved issues.

## CLI 1.3.0 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.0 templates require klz 1.3.0 exactly. The framework SDK packages have their own version (1.2.0). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Official 1.3.0 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.0 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.0 for base and blank and reads the v1.3.0 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.
