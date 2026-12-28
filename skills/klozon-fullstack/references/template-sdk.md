# Template and SDK Commands

## Data Access and Capabilities

The core package provides `createKlozonClient`, `list`, `get`, `singleton`, `search`, `intake`, `view`, `route`, `getAiContext`, `mediaUrl`, `resolveMediaUrl`, `buildJsonLd`, `buildProductJsonLd`, `buildArticleJsonLd`, `buildSitemapXml`, and `buildLlmsTxt`. Reuse these interfaces instead of duplicating data-access logic in adapters.

### Rendering and export

Frontend code, SSR, middleware, build and packaging scripts, and static exporters must never connect directly to a database, even for read-only access. Do not use `node:sqlite`, a driver, ORM, database CLI, a copied database or a helper querying `contents`. Keep SQL behind Klozon contracts. Use `list`, `get` and `singleton` for published data, `include` for one relation level and `view` for authorized joins. Use the documented `klz serve` API when no adapter fits.

Use injected `KLOZON_SITE` and `KLOZON_BASE_URL`. Respect `meta.pagination.pageCount` for complete collections. Keep `template.manifest.json` aligned with consumed business fields and regenerate SDK types after schema changes. Only use mock data for an explicitly isolated UI preview. Never fall back to database files or unpublished content on API errors.

For Astro sites, give `/sitemap.xml` an explicit route using `buildSitemapXml` and the configured public URL. Verify the XML content type and canonical entries. Ensure unknown routes return 404. Compare API data with HTML and exported files while the frontend has no database access.

## Template contracts and HTTP checks

- Start at the workspace root with `klz dev`. Use `klz build` for builds. Verify README commands, manifest paths and actual detail URLs against the generated layout.
- Declare consumed fields in `template.manifest.json` including `i18n`, field sets and `include` relation targets such as `category.title`. Check the manifest against the backend schemas. Undeclared dependencies escape validation.
- Follow `meta.pagination.pageCount` for complete lists, `/sitemap.xml` and `/llms.txt`. Test a server cap below the requested size. Keep explicitly limited homepage selections separate.
- Verify real HTTP status in development and built preview. Missing records and invalid or out-of-range pages return 404 at the route. Page 1 remains valid for an empty collection. Required API failures and timeouts must return 5xx with `Cache-Control: no-store`. Avoid empty fallback lists, mock replacements or false 404s on failure.
- Only in local revision preview, a 404 with PREVIEW_SCOPE_EXCLUDED on site_config permits a minimal preview label with business capabilities disabled. Keep the Agent scope unchanged. An ordinary missing configuration or failed API request must still fail closed.

### Client Initialization

```ts
import { createKlozonClient } from "@klozon-ai/core";

const client = createKlozonClient({
  baseUrl: process.env.KLOZON_BASE_URL!, // API base URL
  site: process.env.KLOZON_SITE,         // optional default site key
  mediaBaseUrl: process.env.PUBLIC_MEDIA_BASE_URL, // optional CDN/media origin
  timeoutMs: 8000,                       // optional request timeout
  headers: {},                           // optional default headers
});
```

Every client method shares one pipeline: `timeoutMs`, `headers`, `requestInitFactory`, `onError`, in-flight deduplication for reads, and `fallback` degradation.

- When `fallback` is passed in per-call options and the request fails, the call resolves with `fallback` as `data` and `degraded: true` instead of throwing.
- Without `fallback`, network or parsing failures may throw native errors. An API error envelope throws `KlozonClientError` (`error.code`, `error.status`). Use `isRouteError(error, code?)` to match declarative route error codes (`ROUTE_NOT_FOUND`, `INVALID_ROUTE`, `INVALID_QUERY`, `UNAUTHORIZED`, `FORBIDDEN`, `FEATURE_DISABLED`, `ENGINE_TOO_OLD`, `ROUTE_TIMEOUT`).

Reserve fallback for optional UI only. Only map a confirmed NOT_FOUND on the requested record to 404. Handle required configuration failures as upstream errors. Do not log private preview URLs or credentials.

### Core Content, Search, Intake, and Media Calls

```ts
// 1. Paginated list (fields accepts field array or "@card" / "@detail" preset)
const listRes = await client.list("article", {
  fields: "@card",
  include: ["category"],
  filter: { featured: true },
  sort: "-published_at",
  page: 1,
  pageSize: 12,
});
// listRes.data -> items[], listRes.meta?.pagination -> { page, pageSize, total, pageCount }

// 2. Single record by slug (detail endpoints only accept site, fields, include)
const detailRes = await client.get("article", "hello-klozon", {
  fields: "@detail",
  include: ["category"],
});
// detailRes.data -> record | null

// 3. Singleton record (e.g. site_config)
const configRes = await client.singleton("site_config");

// 4. Full-text search across types
const searchRes = await client.search("wireless", {
  types: ["product", "article"],
  page: 1,
  pageSize: 10,
});

// 5. Public intake submission (leads, inquiries, forms)
const intakeRes = await client.intake("lead", {
  name: "Alice",
  email: "alice@example.com",
  message: "Request a quote",
});

// 6. Media URL resolution
const imageUrl = client.mediaUrl(detailRes.data?.coverImage);
// Or standalone without a client instance:
// import { resolveMediaUrl } from "@klozon-ai/core";
// resolveMediaUrl(key, mediaBaseUrl);
```

### SEO and GEO Helpers

```ts
import {
  buildJsonLd,
  buildProductJsonLd,
  buildArticleJsonLd,
  buildSitemapXml,
  buildLlmsTxt,
} from "@klozon-ai/core";

const productLd = buildProductJsonLd(product, {
  siteUrl: "https://example.com",
  mediaBaseUrl: "https://cdn.example.com",
  url: `https://example.com/products/${product.slug}`,
});

const articleLd = buildArticleJsonLd(article, {
  siteUrl: "https://example.com",
  mediaBaseUrl: "https://cdn.example.com",
  url: `https://example.com/articles/${article.slug}`,
});

// Generic JSON-LD ("Product" | "Article" | "WebSite" | "Organization")
const orgLd = buildJsonLd({
  kind: "Organization",
  siteUrl: "https://example.com",
  mediaBaseUrl: "https://cdn.example.com",
  data: siteConfig,
});

const sitemapXml = buildSitemapXml(
  [{ loc: "/products/p1", lastmod: "2026-01-01", changefreq: "weekly", priority: 0.8 }],
  "https://example.com",
);

const llmsTxt = buildLlmsTxt({
  siteUrl: "https://example.com",
  siteConfig,
  sections: [
    { heading: "Products", items: [{ title: "Item A", url: "/products/a", summary: "..." }] },
  ],
});
```

### Framework Adapters

Use the matching adapter when building templates for a supported framework instead of reimplementing caching or `fetch` wiring:

- **`@klozon-ai/astro`**: `klozon({ baseUrl, site, mediaBaseUrl })` Astro integration and `createAstroKlozonClient(config)`.
- **`@klozon-ai/next`**: `createNextKlozonClient({ ...config, revalidate, tags, tagPrefix })` (auto-derives `next.tags` / `next.revalidate` on `GET` and forces `cache: "no-store"` on writes) and `buildNextMetadata({ title, description, canonical, ogImage })`.
- **`@klozon-ai/nuxt`**: `createNuxtKlozonClient(config)`, `createKlozonNuxtComposables(client)` (`useKlozonList`, `useKlozonGet`, `useKlozonSingleton`, `useKlozonRoute`), and `buildNitroCacheOptions({ maxAge, swr, group, name })`.
- **`@klozon-ai/svelte`**: `fromSvelteLoadEvent(event, config)` (forwards SvelteKit `event.fetch`) and `createSvelteKlozonClient(config, eventFetch)`.

### HTTP Endpoints and Fallback Rule

```http
GET /api/v1/singletons/site_config?site=<site>
GET /api/v1/contents/<type>?site=<site>&fields=@card&page=1&pageSize=20
GET /api/v1/contents/<type>/<slug>?site=<site>&fields=@detail
```

Single-record endpoints (`/api/v1/contents/<type>/<slug>` and `/api/v1/singletons/<type>`) accept only `site`, `fields`, and `include`. `sort`, `page`, `pageSize`, and `filter[...]` are rejected with `400 INVALID_QUERY` instead of being silently ignored, so never append them to a detail URL. List, search, and view endpoints keep their ordering, pagination, and filter parameters.

A requested field or relation with no value is returned as an explicit `null` placeholder, so the response key set matches the requested selection. Do not read a missing key as "not requested".

Use standard `fetch` only for engine endpoints the SDK does not cover (session-scoped commerce and auth routes). Site-declared business endpoints are covered by `route()` below. Inspect the installed `@klozon-ai/core` and framework adapter packages (`@klozon-ai/astro`, `@klozon-ai/next`, `@klozon-ai/nuxt`, or `@klozon-ai/svelte`); do not infer missing features from an outdated list.

## Typed `include`

When the project has run `klz schema export --ts`, `include` is checked at compile time against the generated `ContentMetaMap[T].relations`: an undeclared relation name is a type error, a relation declared `multiple: true` resolves to an array, and a single-valued relation resolves to the target record or `null`. Projects without generated metadata stay permissive. Regenerate types after changing `schemas/*.yaml`.

```ts
const res = await client.list("product", { include: ["category"], fields: ["id", "title"] });
// res.data[0].category is the category record or null, typed from the schema
```

## Named Views

`view()` runs a pre-registered named SQL view through the same request pipeline as `list`/`get` — timeout, in-flight deduplication, `headers`, `requestInitFactory`, and `fallback` degradation all apply.

```ts
const res = await client.view<{ slug: string; price: number }>("top_products", {
  params: { minPrice: 100 },
});
res.data;            // rows
res.meta?.rowCount;  // check rowCount and truncated before reporting a total
```

A restricted (non-`public`) view requires a Bearer Token through `headers`; pass it per call rather than widening the view's `role`. See [views.md](views.md) for the file contract.

## Declarative Business Routes

`route()` calls a site-declared business endpoint at the fixed path `/api/v1/ext/{id}` through the same request pipeline — timeout, `headers`, `requestInitFactory` and `fallback` degradation all apply. The method union covers `GET`, `POST`, `PUT`, `PATCH` and `DELETE`; write requests are never deduplicated in flight and never cached.

```ts
const res = await client.route("createRefund", {
  method: "POST",
  body: { orderNo: "SO-1001", amount: 120.5 },
  headers: { Authorization: `Bearer ${token}` }, // non-public routes need a token
});
res.data; // result of the route's `respond.from` step
```

Run `klz route export --ts --module @klozon-ai/core` (from the site workspace) to fill the open `RouteMap` interface with each route's `method`, `params`, `body` and `result` types; without that augmentation every id and method stays permissive. Regenerate it after changing `routes/*.yaml`. See [declarative-routes.md](declarative-routes.md) for the contract, the SQL whitelist and the stable error codes.

## AI Context

`getAiContext()` returns `meta.mode` exactly as the server reports it — `"fts"` or `"hybrid"` — without rewriting it. Callers do not need to branch on the mode; see [ai-retrieval.md](../../klozon-growth/references/ai-retrieval.md).

```ts
const aiRes = await client.getAiContext({
  query: "warranty policy",
  types: ["article", "faq"],
  limit: 5,
  maxChars: 2000,
});
// aiRes.data.contextText, aiRes.data.sources, aiRes.data.meta.mode
```

## Manifest and Validation

Two companion repositories separate industry starters from the minimal AI base template:
- **`klozon-ai/klozon-templates`**: Industry templates organized by morphology (`web/`, `app/`, `miniprogram/`), published via `templates.json` + versioned `.tgz` artifacts (or npm) and locked by sha256.
- **`klozon-ai/klozon-starter`**: Minimal `npx`-capable AI dev starter (Astro + React + Tailwind + ZH/EN i18n + SEO/GEO baseline) with two variants: `base` (default styled starter) and `blank` (`npx @klozon-ai/starter@latest <dir> --template blank`, unstyled with only `@import "tailwindcss";` and a clean `BaseLayout`, avoiding any global CSS or layout overrides).

Use `klz template list` for published industry templates. For portable installation use the published catalog, a published npm package or a verified HTTPS archive. Never require a local template checkout. Verify the resolved package and SDK versions. Changes under development are unavailable to other machines until distributed.

## Template Authoring Workflow (`klz template scaffold` & `klz template`)

Use `klz template scaffold` and `klz template` for developing standalone templates, and `klz site attach` when ready to upgrade a starter project in-place into a full server-backed workspace:

```bash
# 1. Bootstrap a standalone template from the published Starter
klz template scaffold my-brand --out ./my-brand

# 2. Preview or apply style tokens from styles/*.yaml (optional --accent #hex, --out <css>)
klz template style preview --dir ./my-brand --style default --accent #2563eb
klz template style apply --dir ./my-brand --style default --accent #2563eb --out ./my-brand/astro/src/styles/tokens.css

# 3. Validate template.yaml, styles/*.yaml, referenced templates, and template.manifest.json
klz template check --dir ./my-brand --format json

# 4. Develop, build, and preview standalone templates (template.yaml, no klozon.yaml/DB/KLZ_TOKEN required)
# Without --dir, defaults to the astro directory when declared (else first existing framework).
klz dev
klz dev --dir ./nextjs                 # switch to another framework directory (e.g. nextjs)
klz build --dir ./nextjs
klz preview --dir ./nextjs             # preview a framework directory (or --dir ./static-dist for static HTML)
klz template preview ./my-brand --no-api

# 5. Upgrade the existing starter project in-place with Klozon server-side capabilities
# (preserves ./template and user files; creates klozon.yaml pointing to ./template/<framework>,
# schemas/, presets/, SQLite DB, and .env admin token)
cd ./my-brand
klz site attach --format json
klz dev
```

Version every declaration together: `package.json`, `template.yaml` (both the starter `version` and `frameworks.<name>.version`), the template manifest and any shipped copies, and the curated `templates.json` entry. Curated entries in `templates.json` normally pin an HTTPS `.tgz` URL with a `sha256-...` digest (for example `https://raw.githubusercontent.com/klozon-ai/klozon-templates/v1.3.1/artifacts/web/corporate-standard-<version>.tgz`); version-pinned `npm:` identifiers (such as `npm:@klozon-ai/starter@<version>`) are also accepted by the resolver, while `@latest` (e.g. `@klozon-ai/starter@latest`) resolves dynamically to an exact version and sha256 digest. `pnpm --dir registry test` fails on any version or digest drift.

`template.yaml` may declare any capability and framework name: the engine validates identifiers generically and holds no whitelist, so adding one never requires rebuilding `klz`.

- `capabilities: {<name>: true}` means the site must already have that capability enabled, otherwise initialization or upgrade fails; `false` means the declaration is optional. Declare a custom capability as `false`, then enable it explicitly with `klz site enable-capability --feature <name>`.
- Each `frameworks` entry requires `directory`, `engine` and `sdk`; `configTemplate` and `faviconTemplate` are optional, and generation skips a missing file instead of assuming `astro.config.mjs`.
- A capability switch is data only: it never creates an API, grants RBAC access, or registers an Agent.
- Site rendering must treat `site_config.capabilities` as an open `name: boolean` map too: keep every declared name instead of a fixed field list, and apply template defaults only to the names the template renders.

```bash
klz template check --manifest template/template.manifest.json --format json
klz new starter-check --starter blank --git=false --format json
```

Run the template workspace's actual `typecheck`, `test`, and `build` scripts; read `package.json` first instead of assuming all templates share a package name.

Never rely on Starter install/postinstall scripts for generation. Required capabilities are UI and compatibility declarations only: do not enable a backend feature, alter RBAC, or issue permissions based on the package. Test curated and Other packages against the same integrity, archive-path/link, schema, engine/SDK, and capability checks.

## Template locales and examples

A framework opting into single-language creation declares canonical supported tags under `frameworks.<name>.singleLocales` in template.yaml. Read `PUBLIC_SINGLE_LOCALE` in the template. In single mode, serve the chosen language at the unprefixed URL, hide selectors on desktop and mobile, reject alternate locale paths, and localize metadata, canonical URLs, sitemaps and llms.txt. Preserve normal multilingual behavior without the setting. Test each declared locale against the actual published API.

Industry manifests declare `examples.directory` and `examples.types`. Ship nonempty arrays as `<type>.json`, including unique slugs and explicit published status. Use target slugs for declared relations. Klozon resolves these to IDs on import. Keep multilingual overrides in `i18n` and default pages in the preset. Keep credentials, private intake, real identities and operational records out of examples. Test both the clean and opted-in flows before distributing an archive.

## Local Services

```bash
klz serve --host 127.0.0.1 --port 8080
```

Configure the frontend's API address and site key through environment variables, using the target template's existing variable names. Verify that disabled features do not render corresponding UI and that protected server routes return `403 FEATURE_DISABLED`. If local contract fixes inside `template/` are required to pass `typecheck` or `build` (after running `klz schema export --ts --module @klozon-ai/core`), document them—`klz site upgrade-template` overwrites `template/`, so re-run `typecheck` and `build` after upgrading.

## CLI 1.3.1 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.1 templates require klz 1.3.1 exactly. The framework SDK packages have their own version (1.2.0). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Official 1.3.1 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.1 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.1 for base and blank and reads the v1.3.1 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.
