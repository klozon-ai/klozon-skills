# Template and SDK Commands

## Data Access and Capabilities

The core package provides `list`, `get`, `singleton`, `search`, `intake`, `getAiContext`, `view`, `mediaUrl`, `buildJsonLd`, `buildProductJsonLd`, `buildArticleJsonLd`, `buildSitemapXml`, and `buildLlmsTxt`. Reuse these interfaces instead of duplicating data-access logic in adapters.

```http
GET /api/v1/singletons/site_config?site=<site>
GET /api/v1/contents/<type>?site=<site>&fields=@card&page=1&pageSize=20
GET /api/v1/contents/<type>/<slug>?site=<site>&fields=@detail
```

Single-record endpoints (`/api/v1/contents/<type>/<slug>` and `/api/v1/singletons/<type>`) accept only `site`, `fields`, and `include`. `sort`, `page`, `pageSize`, and `filter[...]` are rejected with `400 INVALID_QUERY` instead of being silently ignored, so never append them to a detail URL. List, search, and view endpoints keep their ordering, pagination, and filter parameters.

A requested field or relation with no value is returned as an explicit `null` placeholder, so the response key set matches the requested selection. Do not read a missing key as "not requested".

Use standard `fetch` for transaction routes not covered by the SDK. Inspect the installed `@klozon/core` and framework adapter packages (`@klozon/astro`, `@klozon/next`, `@klozon/nuxt`, or `@klozon/svelte`); do not infer missing features from an outdated list.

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

## AI Context

`getAiContext()` returns `meta.mode` exactly as the server reports it — `"fts"` or `"hybrid"` — without rewriting it. Callers do not need to branch on the mode; see [ai-retrieval.md](ai-retrieval.md).

## Manifest and Validation

Maintain `template.yaml`, `template.manifest.json`, the complete framework implementation, industry schemas/presets/views, styles, and engine/SDK/capabilities metadata in the independently versioned Starter package. `klz` embeds only the fixed official Corporate Standard fallback; new Curated/Other versions remain independently published. Use `--starter-dir` for local validation and `klz starter list` to inspect Built-in, curated entries, and Other.

```bash
klz template check --manifest ./template.manifest.json --format json
klz init starter-check --starter-dir <package-directory> --root-dir <temporary-root> --git=false --install=false --format json
```

Run the template workspace's actual `typecheck`, `test`, and `build` scripts; read `package.json` first instead of assuming all templates share a package name.

Never rely on Starter install/postinstall scripts for generation. Required capabilities are UI and compatibility declarations only: do not enable a backend feature, alter RBAC, or issue permissions based on the package. Test curated and Other packages against the same integrity, archive-path/link, schema, engine/SDK, and capability checks.

## Local Services

```bash
klz serve --host 127.0.0.1 --port 8080
```

Configure the frontend's API address and site key through environment variables, using the target template's existing variable names. Verify that disabled features do not render corresponding UI and that protected server routes return `403 FEATURE_DISABLED`.
