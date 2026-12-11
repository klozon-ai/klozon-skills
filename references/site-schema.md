# Site and Schema Commands

Run commands from the standalone site workspace root using `klz` from `PATH`; use `--format json` for authenticated CLI calls.

## Initialization

For a new site directory, first run `klz init --format json` to generate the default scaffold unless it is already initialized. Select `corporate-showcase`, `commerce-store`, or `member-portal` according to actual requirements; do not select a more privileged preset solely to obtain extra features.

```bash
klz db migrate --format json
klz site init --site <site> --preset <preset> --brand "<brand>" --title "<title>" --with-default-agents --format json
```

Inspect the generated `site_config`, including `siteType`, `capabilities`, navigation, and default Agents. `--force` overwrites an existing `site_config`; use it only when a reset is explicitly requested.

## Capability Upgrades

```bash
klz site enable-capability --site <site> --feature auth,commerce --format json
```

Declare only capabilities the user needs, such as `auth` and `commerce`. After execution, verify that menus append only missing items by `id`, role permissions are unioned, existing pages remain unchanged, and only missing Agents are registered.

## Schema and Types

```bash
klz init --dir <site-dir> --format json
klz db migrate --format json
klz schema import --sql <dump.sql> --out <site-dir>/schemas --strip-prefix <prefix_> --dry-run --format json
klz schema show --type <entity_type> --format json
klz schema export --ts --module @klozon/sdk --out <web>/src/klozon-types.ts --format json
```

When importing Schema from existing SQL DDL, inspect field mappings and `advisories` with `--dry-run` first. Native `include` supports only single-level forward relations through `contents.id`; native `stats` supports only `count`/`sum`/`avg` over allowlisted fields in one table. If import reports a many-to-many junction table (`junction_table`), a state-heavy business table (`track_b_candidate`), multi-level nested or reverse 1:N relations, or complex aggregation, follow the advisory and use `views/*.sql` through `klz view run <name>` instead (see [views.md](views.md)).

New fields must include the correct `type`, constraints, and query capability flags. Set `media: true` on media fields and store relative-path keys. After changing Schema, export types into the frontend project and run its `typecheck` and `build` checks.

## Local Debugging and Delivery

When delivering deployment configuration, follow [release.md](release.md) for the target environment.
