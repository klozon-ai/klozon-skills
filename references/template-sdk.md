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
