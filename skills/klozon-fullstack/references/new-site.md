# Create a New Site (Fast Path)

Goal: a local site running the user's real content in **≤5 minutes** (Path A) or **~8–12 minutes** with a locked custom design system (Path B). `@klozon-ai/*` packages are public on npm: never vendor or pack SDK tarballs.

## Speed Rules (both paths)

- **Batch independent commands into one tool call**; every extra LLM round-trip costs 5–15s.
- **Do not ask when materials already answer it.** Infer site name, industry, brand color, and contact info from the user's materials. Ask once, in a single message, only for what is truly missing.
- **Facts come only from the materials.** Never invent prices, certifications, cases, or contact data. Omit unknown optional fields instead of writing placeholders.
- **Overlap slow work with LLM work.** Pass `--install=false` where helpful and run `pnpm install` (and later `klz dev`) in the background while you generate schemas, pages, or content.
- Put only content JSON in `.drafts/content/`. Keep media queues in `.inputs/`. Always preview the plan. Existing published slugs can remain published. Confirm price changes, batch publishing, archiving and deletion before writing.
- API-backed dev serves published records only. Review drafts with content get and a diff. Never publish just for preview. Mock data is for explicit frontend-only work. Verify the requested value on both the public API and the rendered page before reporting a visible change.
- **Verify at the smallest level.** Content-only changes need no `klz check`.

## 1. Preflight + Path Choice (one call)

```bash
klz version && klz template list --format json
```

Requires `klz >= v0.1.17` for `klz template init`. If `klz` is missing or older, install/upgrade per [quickstart.md](quickstart.md). For catalog HTTP errors, see [troubleshooting.md](troubleshooting.md).

| Path | Choose when | Style control |
| --- | --- | --- |
| **A — Industry template** | A catalog entry matches the industry and the user accepts its layout | Pick a catalog `styles` entry plus `--accent-color`. Overall layout stays fixed. |
| **B — AI starter** | The user wants a distinctive brand look, no template fits, or the site will keep growing with new features | Lock the design system first. Every later page and feature inherits it. |

If the user did not state a preference: use A when a template matches and speed matters most; use B when the user stresses custom brand style or future extensibility.

## 2. Target Directory + Materials (in parallel with init)

Choose `<dir>` cleanly without `klozon-root/sites/<site>` nesting:
- **Completely empty directory** — use `.`. Even a README or .git makes the directory nonempty. Create an empty child for a new site.
- **Parent / workspace / drive root** (contains other projects or is a multi-project root): `<dir>` is `./<site>` (one folder for the project).

While init/install runs, extract the user's materials into a fact sheet: brand name, slogan, accent color (hex from logo or brand guide), services/products, cases, team, FAQ, and contact details. List any local image files/URLs for a single `klz media batch` upload.

---

## Path A — Industry Template (~6 tool calls)

### A1. Init (into `<dir>`)

By default `klz template init <site>` initializes into `./<site>` in the current working directory (or `--dir <dir>` for `.` / a custom path), and **requires the target directory to already exist and be empty** (use `--root-dir <root>` only when you explicitly want the multi-site `<root>/sites/<site>` layout):

```bash
mkdir -p <dir>
klz template init <site> --dir <dir> --template curated:<id> --style <style> --accent-color <#hex> --all --non-interactive --git=false --format json
```

- `--all` and `--install` default to true for local SQLite. This one call writes the admin token to `.env`, installs dependencies, migrates the DB, and applies the preset/industry schemas. Do **not** repeat `db migrate`, `site init`, or `pnpm install`.
- Examples are optional. Inspect contentCounts and existing slugs. Do not assume any collection is populated.
- Omit `--industry` unless the catalog marks a pack as compatible. Keep `<dir>` outside the Klozon source repository.

### A2. Learn + Media + Preview (from `<dir>`)

```bash
klz site describe --format json
klz media batch --file ./.inputs/media.json --webp --format json   # only when the user supplied images
```

Check coreReady, warnings and recovery. Start `klz dev` after dependencies are installed so the preview is ready when content lands. `site describe` returns schema summaries and optional siteConfig, contentCounts, template.routes, template.editMap and template.generated. Call `klz schema show --type <t>` only when a field constraint is unclear.

`media.json` is a JSON array of `{id, file|url, filename?}`. Map each returned `key` into the media fields of the drafts.

### A3. Write Content (one call)

Write one `.drafts/content/<type>.json` per verified type. Reuse slugs only for intended updates. Inspect changes and obtain any required approvals before repeating the same command without `--dry-run`. Apply this rule on both paths.

```bash
klz content apply --dir ./.drafts/content --dry-run --format json
```

### A4. Report

Content-only changes need no `klz check` or rebuild. For published changes compare the target API field and rendered text, then report Site and URLs. For drafts report the diff and visibility limits.

---

## Path B — AI Starter (Style-First)

The value of this path is a **design system locked before any page is written**, so later pages and features stay visually consistent.

### B1. Init + Workspace Setup + Background Install

```bash
klz starter init <site> --out <dir>/template --format json
cd <dir>
klz starter setup --install=false --git=false --format json
```

- `klz starter setup` with `--install=false` creates the standard workspace layout in place (`klozon.yaml`, `.env`, `./schemas/`, `./presets/`, `./views/`, `./data/`, `./media/`). Do **not** repeat `db migrate` or `site init`.
- From the workspace root start `pnpm install` inside `./template/astro` as a background process right away so it overlaps with design and schema work.
- If the user explicitly wants a **pure frontend site** without a backend API, skip `klz starter setup` (edit `template/astro/src/mock-data.json` and run `klz dev` directly; you can run `klz starter setup` in-place later whenever backend capabilities are needed).
- If already inside a standalone starter (`./template/template.yaml` present, no `klozon.yaml`), skip `klz starter init` (pass `--template-dir .` to `klz starter setup` if `template.yaml` is at the current root).
- **Unstyled blank slate (no preset CSS/Header/Footer)**: when building a fully custom visual design and you want to avoid any starter global CSS or layout overrides, scaffold with `npx @klozon-ai/starter@latest <dir> --template blank --name <site>`, then run `cd <dir> && klz starter setup --install=false --git=false --format json`.

### B2. Lock the Design System (before any page work)

For unstyled blank, skip both token generation and the CSS import and proceed to DESIGN.md. For styled projects, generate the base CSS variables into a **separate** `tokens.css` file — never pass `global.css` to `--out`, because `style apply` overwrites the entire target file and would strip `@import "tailwindcss"` and `.dark` rules:

```bash
klz template style apply --dir ./template --style <style> --accent <#hex> --out ./template/astro/src/styles/tokens.css
```

Import `./tokens.css` in `template/astro/src/styles/global.css` (and adjust `.dark` tokens there if needed). Then write `<dir>/template/DESIGN.md` (≤40 lines) as the contract every later edit reads first:

- **Identity**: style name, accent hex, tone (e.g. "industrial, calm, high-contrast").
- **Tokens**: the color, font, radius, spacing, and shadow CSS variables from `tokens.css` / `global.css`. Components use **only** these (via CSS variables or Tailwind theme) — never hard-code hex colors, px font sizes, or ad-hoc shadows.
- **Tailwind-first styling**: For Astro/React + Tailwind projects, use Tailwind CSS utility classes (with `tokens.css` / `@theme` variables) for layout, spacing, typography, and states. Avoid creating extra `.css` files, component `<style>` blocks, or inline `style` attributes except for `tokens.css` / `global.css` theme rules, complex `@keyframes`, rich-text `.prose` styles, or runtime-computed values (e.g. coordinates, progress).
- **Section patterns**: reusable sections (hero, feature grid, case cards, CTA band, FAQ, contact) and their component files.
- **Component inventory**: UI primitives (button, card, badge, section header). Compose new pages from these; add a primitive only when none fits, and record it here.

### B3. Schemas + Pages + Content (only what the materials need)

- Add or edit content models directly in `./schemas/*.yaml` (single source of truth in a set-up workspace; no DB DDL migration needed for new content types). Export TS types with:
  ```bash
  klz schema export --ts --module @klozon-ai/core --out ./template/astro/src/klozon-types.ts --format json
  ```
- Update `template/astro/src/lib/klozon.ts` to read your content types via `@klozon-ai/core` (see [template-sdk.md](template-sdk.md)) instead of hard-coding copy, so future text edits remain content-only.
- Build pages by composing the section patterns from `DESIGN.md`. Keep the page count minimal: home + one page per real business section in the materials.
- Upload images first, substitute returned keys, then preview and apply as in A3:
  ```bash
  klz media batch --file ./.inputs/media.json --webp --format json   # only when the user supplied images
  klz content apply --dir ./.drafts/content --dry-run --format json
  ```

### B4. Verify + Report

Wait for the background `pnpm install` to finish, then run fast verification and start preview:

```bash
klz check --skip-build --format json
```

Start `klz dev` in the background (run full `klz check` with build before release). Apply the same visibility checks as A4 and report the Site and URLs.
