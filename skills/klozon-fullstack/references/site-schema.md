# Site and Schema Commands

Run commands from the standalone site workspace root using `klz` from `PATH`; use `--format json` for authenticated CLI calls.

## Initialization

For new workspaces use [new-site.md](new-site.md). The chosen recipe initializes the database automatically. Reserve site init for an explicitly requested database-only operation.

```sh
klz new <site> --dir <dir> --format json
```

Inspect the generated `site_config`, including `siteType`, `capabilities`, navigation, and default Agents. Headless creates a base preset with page and site_config only. Read available presets and schema files before choosing a template. Pair publicIntake with an explicit intakeCapability. Capability flags do not install a service; never enable extra capabilities just to bypass authorization.

## Capability Upgrades

```bash
klz site enable-capability --site <site> --feature <feature> --format json
```

## Capability and Framework Declarations

Capability and framework names are data, not an engine whitelist: the engine validates identifiers generically, so a Starter may declare a new one without rebuilding `klz`.

- In `template.yaml`, `capabilities: {<name>: true}` means the site must already have that capability enabled — otherwise initialization or upgrade fails with an explicit error. `false` means the declaration is optional. Declare a custom capability as `false`, then enable it explicitly with `klz site enable-capability --site <site> --feature <name>`.
- Each `frameworks` entry requires `directory`, `engine` and `sdk`; `configTemplate` and `faviconTemplate` are optional and skipped when the file is missing.
- A switch is data only: it never creates an API, grants RBAC access, or registers an Agent. For a business write endpoint, declare it in `routes/*.yaml` and call `/api/v1/ext/{id}` — see [declarative-routes.md](declarative-routes.md) — instead of asking for a new engine route.

## Starter Upgrades

```bash
klz site upgrade-template --to <exact-version> --format json
# Explicitly permit replacement of locally modified frontend files only.
klz site upgrade-template --to <exact-version> --force-template --format json
```

For a workspace originally locked to a direct HTTPS tarball, also pass `--starter-source <new-tarball-url>` and `--integrity sha256-...`. Use `--offline` only when both installed and target artifacts are already in the verified cache.

The upgrade validates existing schemas, engine/SDK ranges, and actual persisted capabilities before atomically replacing `template/` and the Starter lock. A failed precheck or installation must preserve the database, media, secrets, logs, and site configuration. Never use `--force-template` as permission to overwrite those resources.

Declare only capabilities the user needs. Provision their implementing service separately. After execution, verify that menus append only missing items by `id`, role permissions are unioned, existing pages remain unchanged, and only missing Agents are registered.

## Schema and Types

```bash
klz db migrate --format json
klz schema import --sql <dump.sql> --out <site-dir>/schemas --strip-prefix <prefix_> --dry-run --format json
klz schema show --type <entity_type> --format json
klz schema export --ts --module @klozon-ai/core --out <web>/src/klozon-types.ts --format json
```

When importing Schema from existing SQL DDL, inspect field mappings and `advisories` with `--dry-run` first. Native `include` supports only single-level forward relations through `contents.id`; native `stats` supports only `count`/`sum`/`avg` over allowlisted fields in one table. If import reports a many-to-many junction table (`junction_table`), a state-heavy business table (`track_b_candidate`), multi-level nested or reverse 1:N relations, or complex aggregation, follow the advisory and use `views/*.sql` through `klz view run <name>` instead (see [views.md](views.md)).

New fields must include the correct `type`, constraints, and query capability flags. Set `media: true` on media fields and store relative-path keys. After changing Schema, export types into the frontend project and run its `typecheck` and `build` checks.

## Local Debugging and Delivery

When delivering deployment configuration, follow [release.md](release.md) for the target environment.

Before editing an existing model, follow [contract impact analysis](impact.md). A schema file contains one YAML document. Unknown keys, including field-level default, fail validation. Explicitly populate required values in site-owned writes.

## Workspace and content rules

- Check `requires.engine` and `requires.features` in klozon.yaml before loading contracts. Preserve the starter lock. Review the generated AGENTS.md section with `klz workspace sync --agents --dry-run --format json`. Keep custom policy outside managed markers. After reviewing changes use `klz workspace sync --agents --format json`.
- Use `immutable: true` for permanent payload identifiers. Never recycle a saved model index. Use `media: true` with `assetKind: image` or `assetKind: file` for managed references. Check site, MIME, ready status, draft references and publication graph. Explicitly review all publishCheck changes and verify stored rows before activation.
- SSR must use the configured runtime URL ahead of build-time defaults. Prefer scoped SDK projections. The documented GET /api/v1/content-revision?site=... returns data.revision for public SDK caches. Recheck after loading, evict on change or error, and bypass shared caching for private revision previews. Only an explicit mock opt-in during standalone development may load sample data.
- Require `features.workspaceRequirements`, `features.workspaceAgents`, `features.immutableFields`, `features.managedMedia`, `features.contentRevision` and `features.runtimeIdentity` for these operations. Use the matching runtime supplied by `klz deploy bundle --mode docker`. An explicit binary is an offline or test override. Never distribute the local candidate.
