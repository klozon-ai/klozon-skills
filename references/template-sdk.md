# Template and SDK Commands

## Data Access and Capabilities

The core package provides `list`, `get`, `singleton`, `search`, `intake`, `buildJsonLd`, `buildSitemapXml`, and `buildLlmsTxt`. Reuse these interfaces instead of duplicating data-access logic in adapters.

```http
GET /api/v1/singletons/site_config?site=<site>
GET /api/v1/contents/<type>?site=<site>&fields=@card&page=1&pageSize=20
GET /api/v1/contents/<type>/<slug>?site=<site>&fields=@detail
```

Use standard `fetch` for named views or transaction routes not included in the SDK. Inspect the installed `@klozon/sdk` and framework adapter packages (`@klozon/astro`, `@klozon/next`, `@klozon/nuxt`, or `@klozon/svelte`); do not infer missing features from an outdated list.

## Manifest and Validation

Maintain `template.manifest.json` in the template root, declaring required content types, singleton attributes, and field types.

```bash
klz template check --manifest ./template.manifest.json --format json
```

Run the template workspace's actual `typecheck`, `test`, and `build` scripts; read `package.json` first instead of assuming all templates share a package name.

## Local Services

```bash
klz serve --host 127.0.0.1 --port 8080
```

Configure the frontend's API address and site key through environment variables, using the target template's existing variable names. Verify that disabled features do not render corresponding UI and that protected server routes return `403 FEATURE_DISABLED`.
