# Site and Schema Commands

Run commands from the standalone site workspace root using `klz` from `PATH`; use `--format json` for authenticated CLI calls.

## Initialization

For a new site, first run `klz init <site> --root-dir <root> --format json`. It creates the complete workspace, initializes the database, and applies the Starter's preset. Do not run `db migrate` or `site init` again as a default follow-up. The legacy `klz init --dir` form only copies contracts and is deprecated; do not use it for new sites.

```bash
klz init <site> --root-dir <root> --format json
```

Inspect the generated `site_config`, including `siteType`, `capabilities`, navigation, and default Agents. Select `corporate-showcase`, `commerce-store`, or `member-portal` only when the Starter/preset combination supports the actual requirement; never enable extra capabilities just to bypass authorization.

## Capability Upgrades

```bash
klz site enable-capability --site <site> --feature auth,commerce --format json
```

## Starter Upgrades

```bash
klz site upgrade-starter --to <exact-version> --format json
# Explicitly permit replacement of locally modified frontend files only.
klz site upgrade-starter --to <exact-version> --force-template --format json
```

For a workspace originally locked to a direct HTTPS tarball, also pass `--starter-source <new-tarball-url>` and `--integrity sha256-...`. Use `--offline` only when both installed and target artifacts are already in the verified cache.

The upgrade validates existing schemas, engine/SDK ranges, and actual persisted capabilities before atomically replacing `template/` and the Starter lock. A failed precheck or installation must preserve the database, media, secrets, logs, and site configuration. Never use `--force-template` as permission to overwrite those resources.

Declare only capabilities the user needs, such as `auth` and `commerce`. After execution, verify that menus append only missing items by `id`, role permissions are unioned, existing pages remain unchanged, and only missing Agents are registered.

## Schema and Types

```bash
klz db migrate --format json
klz schema import --sql <dump.sql> --out <site-dir>/schemas --strip-prefix <prefix_> --dry-run --format json
klz schema show --type <entity_type> --format json
klz schema export --ts --module @klozon/core --out <web>/src/klozon-types.ts --format json
```

When importing Schema from existing SQL DDL, inspect field mappings and `advisories` with `--dry-run` first. Native `include` supports only single-level forward relations through `contents.id`; native `stats` supports only `count`/`sum`/`avg` over allowlisted fields in one table. If import reports a many-to-many junction table (`junction_table`), a state-heavy business table (`track_b_candidate`), multi-level nested or reverse 1:N relations, or complex aggregation, follow the advisory and use `views/*.sql` through `klz view run <name>` instead (see [views.md](views.md)).

New fields must include the correct `type`, constraints, and query capability flags. Set `media: true` on media fields and store relative-path keys. After changing Schema, export types into the frontend project and run its `typecheck` and `build` checks.

## Local Debugging and Delivery

When delivering deployment configuration, follow [release.md](release.md) for the target environment.
