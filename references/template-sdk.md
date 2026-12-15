# Template and SDK Commands

## Data Access and Capabilities

The core package provides `createKlozonClient`, `list`, `get`, `singleton`, `search`, `intake`, `view`, `route`, `getAiContext`, `mediaUrl`, `resolveMediaUrl`, `buildJsonLd`, `buildProductJsonLd`, `buildArticleJsonLd`, `buildSitemapXml`, and `buildLlmsTxt`. Reuse these interfaces instead of duplicating data-access logic in adapters.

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
- Without `fallback`, failures throw `KlozonClientError` (`error.code`, `error.status`). Use `isRouteError(error, code?)` to match declarative route error codes (`ROUTE_NOT_FOUND`, `INVALID_ROUTE`, `INVALID_QUERY`, `UNAUTHORIZED`, `FORBIDDEN`, `FEATURE_DISABLED`, `ENGINE_TOO_OLD`, `ROUTE_TIMEOUT`).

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
  fallback: [],
});
// listRes.data -> items[], listRes.meta?.pagination -> { page, pageSize, total, pageCount }

// 2. Single record by slug (detail endpoints only accept site, fields, include)
const detailRes = await client.get("article", "hello-klozon", {
  fields: "@detail",
  include: ["category"],
  fallback: null,
});
// detailRes.data -> record | null

// 3. Singleton record (e.g. site_config)
const configRes = await client.singleton("site_config", {
  fallback: null,
});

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

Use standard `fetch` only for engine endpoints the SDK does not cover (session-scoped commerce and auth routes). Site-declared business endpoints are covered by `route()` below. Inspect the installed `@klozon-ai/core` and framework adapter packages (`@klozon-ai/astro`, `@klozon-ai/next`, `@klozon-ai/nuxt`, or `@klozon-ai/svelte`); do not infer missing features from an outdated list. If `@klozon-ai/*` packages are not yet published on npm, see [Unpublished SDK Fallback](#unpublished-sdk-fallback) below.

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

Run `klz routes export --ts --module @klozon-ai/core` (from the site workspace) to fill the open `RouteMap` interface with each route's `method`, `params`, `body` and `result` types; without that augmentation every id and method stays permissive. Regenerate it after changing `routes/*.yaml`. See [declarative-routes.md](declarative-routes.md) for the contract, the SQL whitelist and the stable error codes.

## AI Context

`getAiContext()` returns `meta.mode` exactly as the server reports it — `"fts"` or `"hybrid"` — without rewriting it. Callers do not need to branch on the mode; see [ai-retrieval.md](ai-retrieval.md).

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

Maintain `template.yaml`, `template.manifest.json`, the complete framework implementation, industry schemas/presets/views, styles, and engine/SDK/capabilities metadata in the independently versioned Starter package (`klozon-ai/klozon-starter`). `klz` embeds no frontend: every Starter is resolved remotely — the curated list published in `klozon-releases`, or Other by npm package/HTTPS tarball — and locked by sha256. Use `--starter-dir` for local validation and `klz starter list` to inspect curated entries and Other; there is no built-in entry.

Version every declaration together: `package.json`, `template.yaml` (both the starter `version` and `frameworks.<name>.version`), both `template.manifest.json` copies, and the curated `starters.json` entry. The curated `source` stays the version-pinned npm identifier (`npm:@klozon-ai/starter-corporate-standard@<version>`), written even before that version resolves on npm; whichever channel serves the bytes, the digest is the same, so switching from a transitional HTTPS artifact to npm never changes what a client verifies. `pnpm --dir registry test` fails on any version or digest drift.

`template.yaml` may declare any capability and framework name: the engine validates identifiers generically and holds no whitelist, so adding one never requires rebuilding `klz`.

- `capabilities: {<name>: true}` means the site must already have that capability enabled, otherwise initialization or upgrade fails; `false` means the declaration is optional. Declare a custom capability as `false`, then enable it explicitly with `klz site enable-capability --feature <name>`.
- Each `frameworks` entry requires `directory`, `engine` and `sdk`; `configTemplate` and `faviconTemplate` are optional, and generation skips a missing file instead of assuming `astro.config.mjs`.
- A capability switch is data only: it never creates an API, grants RBAC access, or registers an Agent.
- Site rendering must treat `site_config.capabilities` as an open `name: boolean` map too: keep every declared name instead of a fixed field list, and apply template defaults only to the names the template renders.

```bash
klz template check --manifest ./template.manifest.json --format json
klz init starter-check --starter-dir <package-directory> --root-dir <temporary-root> --git=false --install=false --format json
```

Run the template workspace's actual `typecheck`, `test`, and `build` scripts; read `package.json` first instead of assuming all templates share a package name.

Never rely on Starter install/postinstall scripts for generation. Required capabilities are UI and compatibility declarations only: do not enable a backend feature, alter RBAC, or issue permissions based on the package. Test curated and Other packages against the same integrity, archive-path/link, schema, engine/SDK, and capability checks.

## Unpublished SDK Fallback

Install `@klozon-ai/core` and any framework adapter from npm first. Only when npm returns `404` because the packages are not yet published, fall back to pre-packed tarballs from `klozon-ai/klozon-sdk`:

- **Do not** copy `klozon-sdk` source files into the website's `src/` directory or rewrite imports to relative paths — doing so breaks module augmentation generated by `klz schema export --ts --module @klozon-ai/core` and `klz routes export --ts --module @klozon-ai/core`.
- **Do not** point `npm` directly at `file:../klozon-sdk/packages/<adapter>`: `klozon-sdk` is a pnpm monorepo whose `dist/` is gitignored and whose adapters declare `"@klozon-ai/core": "workspace:*"`.

If pre-packed `.tgz` assets are available on `klozon-sdk` GitHub Releases (`https://github.com/klozon-ai/klozon-sdk/releases/download/v<version>/klozon-ai-<pkg>-<version>.tgz`, with `SHA256SUMS.txt`), verify the sha256 checksum against `SHA256SUMS.txt` and download them into `<web>/vendor/` (or reference the release URLs directly, still keeping `overrides` for `@klozon-ai/core`). Otherwise, clone `klozon-sdk` outside the website repo, build it, and pack only the needed packages into `<web>/vendor/`:

```bash
git clone --depth 1 https://github.com/klozon-ai/klozon-sdk.git <temp-dir>/klozon-sdk
cd <temp-dir>/klozon-sdk
pnpm install --frozen-lockfile
pnpm build

mkdir -p <web>/vendor
pnpm --filter @klozon-ai/core pack --pack-destination <web>/vendor
# Pack the framework adapter if needed (@klozon-ai/astro, @klozon-ai/next, @klozon-ai/nuxt, or @klozon-ai/svelte):
pnpm --filter @klozon-ai/astro pack --pack-destination <web>/vendor
```

In `<web>/package.json`, install the packed tarballs via `file:` and pin `@klozon-ai/core` in `overrides` (npm) so adapter transitive dependencies do not hit the npm registry. When `<web>` includes `pnpm-workspace.yaml` (the default for generated Starter templates on pnpm v10+), also set `overrides` in `pnpm-workspace.yaml` so pnpm applies the override at the workspace root:

```json
{
  "dependencies": {
    "@klozon-ai/core": "file:./vendor/klozon-ai-core-<version>.tgz",
    "@klozon-ai/astro": "file:./vendor/klozon-ai-astro-<version>.tgz"
  },
  "overrides": {
    "@klozon-ai/core": "file:./vendor/klozon-ai-core-<version>.tgz"
  }
}
```

```yaml
# <web>/pnpm-workspace.yaml
overrides:
  "@klozon-ai/core": "file:./vendor/klozon-ai-core-<version>.tgz"
```

Once `@klozon-ai/*` is published to npm, delete `<web>/vendor/`, remove the `overrides` entries from both `package.json` and `pnpm-workspace.yaml`, and switch dependencies back to semver ranges without touching application imports. For lightweight integrations that do not need the SDK, call the public HTTP endpoints directly with standard `fetch` per [client-integration.md](client-integration.md).

## Local Services

```bash
klz serve --host 127.0.0.1 --port 8080
```

Configure the frontend's API address and site key through environment variables, using the target template's existing variable names. Verify that disabled features do not render corresponding UI and that protected server routes return `403 FEATURE_DISABLED`. If local contract fixes inside `template/` are required to pass `typecheck` or `build` (after running `klz schema export --ts --module @klozon-ai/core`), document them—`klz site upgrade-starter` overwrites `template/`, so re-run `typecheck` and `build` after upgrading.
