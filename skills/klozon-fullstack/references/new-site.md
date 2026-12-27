# Create a site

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

The default is corporate-standard. For a styled template use `--style <style> --accent "#3366cc"` when known. Use base for a custom bilingual design, blank for no preset CSS or navigation, headless for API-only. For local development use `--from-dir <template-root>` or `--starter blank --from-dir <starter-repo>`. See [quickstart.md](quickstart.md) for advanced sources.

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

Use schemas/*.yaml and the SDK for data-backed edits. Keep only content JSON under .drafts/content/. For remote media, upload a separate .inputs/media.json queue with `klz media batch --file ./.inputs/media.json --format json` and substitute returned keys. Local media fields support automatic upload.

```sh
klz content apply --dir ./.drafts/content --dry-run --format json
```

Review changed values and publication status. Existing live records remain live unless explicitly transitioned. For isolated edits of published content follow [edit-site.md](edit-site.md). Obtain confirmation for price changes, batch publication, archiving or deletion. Repeat the reviewed command without --dry-run only when authorized.

Run `klz check --profile quick --format json` for contract feedback and `klz check --profile release --format json` on trusted code after contract or frontend changes. Start `klz dev` or `klz serve` for headless. Verify the target API field and rendered content where applicable. Never publish an ordinary draft just for preview. Report the site, URLs, visibility and any unresolved issues.
