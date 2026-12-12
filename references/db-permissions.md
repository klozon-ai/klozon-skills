# Database Schema Change Permissions

Site-local migrations let a site evolve its own business tables without waiting
for an engine release. They are also the only path that can reshape a database,
so `klz` splits the permission into three ranked tiers instead of a single
`db:migrate` point.

## Probe the binary first

Before planning any local migration, confirm the installed `klz` actually
implements the tiers:

```bash
klz version
klz db migrate --help
klz agent grant --help
```

The capability is present when `klz db migrate --help` lists `--migrations-dir`
**and** `klz agent grant --help` lists `--allow-platform`. If either flag is
missing, the installed binary predates this capability.

**If the binary does not support it, say so plainly and name the upgrade as the
only fix.** Report that the running `klz` needs to be upgraded to a version that
includes the database schema change permission tiers. Do not work around the gap:
do not grant `admin` to make a migration run, do not edit database files or run
DDL outside `klz`, do not hand-edit `db/schema.snapshot.sql` or migration
history, and do not relax contract directory permissions to get past a check.
A missing capability is a blocker to report, not a problem to route around.

## Permission tiers

`klz db migrate` requires the strictest tier that applies to the invocation:

| Permission point | Required when |
| --- | --- |
| `db:migrate` | no `--migrations-dir` (engine embedded migrations only) |
| `db:migrate:local` | `--migrations-dir` set, non-production |
| `db:migrate:local:production` | `--migrations-dir` set, production mode (`--production` or `KLZ_PRODUCTION=1`) |

The tiers never satisfy each other. Holding `db:migrate:local` does not
authorize production local DDL, and holding `db:migrate` does not authorize
site-local migrations. Granting `db:migrate:local:production` on its own is
sufficient — there is no need to also grant the lower tier.

```bash
klz db migrate --migrations-dir ./migrations --format json
klz db migrate --production --migrations-dir ./migrations --format json
```

In production mode `--migrations-dir` must live inside the workspace and pass
the same permission and symlink checks as the contract directories: nothing
writable by group or others, no symbolic links, regular files only. There is no
flag or environment variable that bypasses this gate.

## What local migrations may touch

A site-owned table may go through its full lifecycle: `CREATE TABLE`,
`ALTER TABLE`, `DROP TABLE`, `CREATE [UNIQUE] INDEX`, `DROP INDEX`, `INSERT`,
`UPDATE`, `DELETE`. Reading engine tables is allowed, for example
`INSERT INTO order_snapshots (order_id, total) SELECT id, total_amount FROM orders`.

Engine-owned tables must never be written to or reshaped. They carry
permissions, audit, migration history, event delivery and content lifecycle, and
a broken engine table cannot be repaired by replaying migrations. Rejected
statements include `ALTER TABLE orders`, `DROP TABLE audit_logs`,
`INSERT INTO audit_logs`, `DELETE FROM contents`, `CREATE TRIGGER`,
`CREATE VIEW`, `PRAGMA`, `ATTACH`, `VACUUM`, and a `REFERENCES` clause pointing
at an engine table. Anything whose statement type, target object, or ownership
cannot be determined is rejected too.

Every local file is validated before anything executes: one illegal file blocks
the whole local batch, records no migration version, and leaves embedded
migration idempotency untouched. The check is lexical rather than a full SQL
parser, so it does not promise to defeat deliberately obfuscated SQL. The rules
apply identically in development and production.

## Granting platform-level points

`db:migrate`, `db:migrate:local`, `db:migrate:local:production`,
`agent:manage`, `token:manage`, `site:manage` and `system:admin` are
platform-level, as are wildcards that satisfy them (`db:*`, `*`). Handing one to
a non-`admin` agent requires an explicit switch:

```bash
klz agent grant --name <agent_name> --perm db:migrate:local --allow-platform --format json
klz agents sync --file agents.yaml --allow-platform --format json
```

Without `--allow-platform` the command refuses, names the permission point, and
changes nothing; `agents sync --dry-run` reports the same problem. A successful
grant is recorded in `audit_logs`. `klz agent revoke-perm` is never gated —
denying a permission only reduces access.

Platform-level commands (`db`, `token`, `agent`, `site`, `serve`, `events`)
carry no `--site` flag, so they perform no site or entity-type scope check:
authorization depends on the permission point alone, and the point affects the
entire database. Site-to-site isolation comes from deployment — each site owns
its own database — not from an engine-enforced scope.

## Operations agents

Operations agents should never touch schema commands. Declare the refusal
explicitly in `agents.yaml` so an accidental grant is still blocked:

```yaml
agents:
  - name: ops-bot
    role: reader
    deniedPermissions: ["db:*", "schema:write", "agent:manage", "token:manage"]
```

`HasPermission` checks `denied_permissions` before granted permissions, so this
is a backstop against a mistaken grant rather than a duplicate role definition.

## Reporting a rejection

When a local migration is rejected, report the exact statement and the engine
table named in the error, and state that no local migration was applied. When
production mode refuses an agent, name the required permission point
`db:migrate:local:production` and note that the attempt was audited as `denied`.
Do not retry with a broader role or a different flag hoping to get through.
