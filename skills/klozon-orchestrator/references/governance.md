# Agent and Token Commands

## Registration and Authorization

```bash
klz agent list --format json
klz agent register --name <agent_name> --role <role> --sites <site> --types <type1,type2> --format json
klz agent grant --name <agent_name> --perm <permission> --format json
klz agent revoke-perm --name <agent_name> --perm <permission> --format json
klz token revoke --id <token_id_or_prefix> --format json
```

Omitting `--sites` or `--types` defaults them to `*`, so production Agents must set both explicitly. Never print raw Tokens into agent-readable command output; a human operator should mint Tokens out-of-band in a local terminal and write them directly to `.env` or a secret manager so credentials never enter the model context, shell echo, patches, or public logs. For non-admin Agents sharing a host or workspace, pin `KLZ_AGENT=<agent_name>` (or `--as-agent <agent_name>`) in their runtime environment so `klz` refuses mismatched Tokens (such as an inherited workspace `.env` admin Token); `KLZ_AGENT` is never read from `.env`.

Platform-level permission points (`db:migrate`, `db:migrate:local`, `db:migrate:local:production`, `agent:manage`, `token:manage`, `role:manage`, `site:manage`, `site:starter`, `system:admin`, and wildcards that satisfy them such as `db:*` and `*`) cover the whole database rather than one site. `site:manage` covers `site init` / `site enable-capability`; `site:starter` covers only `site upgrade-template`. Granting one to a non-`admin` Agent requires an explicit `--allow-platform`; without it the command refuses, names the permission point, and changes nothing. A successful grant is written to `audit_logs`. `revoke-perm` is never gated. See [db-permissions.md](../../klozon-fullstack/references/db-permissions.md) and [agent-team-roles.md](agent-team-roles.md).

```bash
klz agent grant --name <agent_name> --perm db:migrate:local --allow-platform --format json
```

## Role Maintenance

Job roles are data in `rbac_roles`. Adding one no longer requires a migration.

For least privilege, check `features.mediaPermissions=1` and verify actual annotations with `klz help --format json`. Grant `media:upload` to uploaders, `media:read` only to inventory readers and `media:delete` only to explicitly authorized removers. Avoid wildcard grants. Scope every identity to its sites and types. Upgrades leave existing grants unchanged and do not backfill permissions. Retire older clients with database access before relying on the split. Under v1.2.8 upload alone also authorizes listing and deletion. Test allowed and denied operations before handoff. Role design alone does not authorize creating an identity.

```bash
klz role list --format json
klz role create --name <role> --perms "<perm1>,<perm2>" --format json
klz role grant --name <role> --perm <permission> --format json
klz role revoke --name <role> --perm <permission> --format json
klz role delete --name <role> --format json
```

Every one of these requires `role:manage`, which is itself platform-level. Granting a platform-level point (including wildcards such as `db:*`) to a role requires `--allow-platform`, exactly like `agent grant`. Permissions are normalized — deduplicated and sorted — on write. `admin` cannot be deleted, and a role still referenced by any Agent, including a `suspended` one, cannot be deleted: token verification joins `rbac_roles`, so deleting it would silently invalidate that Agent's tokens. Register an Agent against a new role with `klz agent register --role <role>`, or declare it in `agents.yaml` and sync.

## Route Permission Points

`route:read` gates `klz route list`, `klz route check` and `klz route export`; `route:write` ships with the `developer` role for contract authoring. Both are site-level points, not platform-level ones. `klz route run <id>` is different: it enforces the permission point declared by the route itself, so CLI and HTTP authorize identically. A route's own point (`refund:create`, `order:approve`, …) is granted with `klz agent grant --perm <domain>:<action>`; see [declarative-routes.md](../../klozon-fullstack/references/declarative-routes.md).

## Declarative Synchronization

Maintain each entry's `name`, `role`, `allowedSites`, `allowedTypes`, `extraPermissions`, and `deniedPermissions` in `agents.yaml`.

```bash
klz agent sync --file agents.yaml --dry-run --format json
klz agent sync --file agents.yaml --format json
```

Synchronization suspends instances absent from the configuration. Inspect this behavior in the Diff and confirm before execution. Declaring a platform-level point in `extraPermissions` for a non-`admin` Agent requires `--allow-platform`, and `--dry-run` reports the same problem without writing anything. Operations Agents should declare `deniedPermissions: ["db:*", "schema:write", "agent:manage", "token:manage"]` so a mistaken grant is still blocked.

## Emergency Response and Removal

```bash
klz agent suspend --name <agent_name> --reason "<reason>" --format json
klz agent activate --name <agent_name> --format json
klz agent uninstall --name <agent_name> --purge-tokens --format json
```

Suspension freezes all associated Tokens. Removal preserves audit history and revokes unexpired Tokens. Confirm that the source of an incident is resolved before reactivation.

For the first deployment, register a one-time bootstrap secret in an empty database, then consume it to create the unique first administrator Token:

```bash
umask 077
openssl rand -hex 32 > ./bootstrap.secret
chmod 600 ./bootstrap.secret
klz token bootstrap-secret --secret-file ./bootstrap.secret --format json
klz token init --secret-file ./bootstrap.secret --format json
```

> On Windows (PowerShell), skip `umask`/`chmod` (Unix-only); create or restrict `./bootstrap.secret` with Windows ACLs if needed, or run `klz token bootstrap-secret` directly as in [quickstart.md](../../klozon-fullstack/references/quickstart.md).

`bootstrap-secret` can be registered only once in a database without Agents, Tokens, or bootstrap state. After successful `token init`, the secret is permanently invalidated without requiring a TTY. Protect the secret and delete its file when security policy permits. Both successful and failed registration and consumption are recorded in `audit_logs`.

## Operational permissions

For commerce 1.2.1 use the reviewed payment setup plan. Keep store-checkout (subject delegation and order creation) separate from store-settlement (commerce:payment:reconcile and commerce:payment:callback). Neither should request or approve refunds. Keep commerce:refund:write with the requester and commerce:refund:approve with an independent reviewer. Never give callback or mutation access to an auditor. Legacy order:read, order:write, payment:read and payment:refund apply only to pinned klz-shop deployments.

deploy backup requires data:export, deploy restore and deploy plan --in require data:import. These data permissions are platform-wide. Dead-letter listing and replay require system:admin.

## Module boundary

Grant module:write only for source installation or packing. Metadata, check and fixture tests use schema:read. Run checks both the action permission and the underlying resource grants. A draft action requires content:<type>:write. Module DDL uses the same local and strict migration tiers as site migrations. Installation is never authorization.

For a Docker SQLite workspace, run jobs and audited CLI operations in the API service with individual scoped credentials. Never open the live SQLite volume from the host. Verify task_board as reader and audit_trail as auditor without returning private audit information.

## Linked catalog operations

When a type declares `publishCheck`, verify `features.publishedChecks=1`. Inspect the site's named views and module fixtures. Keep stable item IDs, allowlisted fields, both ends of references and dependent orderings together. Review draft revisions as a scoped editor. A separate publisher reviews diffs and dry runs, including status transitions. For a coupled batch, verify the complete proposed graph before authorizing any write. Check the current action's output.valid and re-read the public page after an approved change. Never restore an example snapshot over live editorial work.

## Workspace and content rules

- Check `requires.engine` and `requires.features` in klozon.yaml before loading contracts. Preserve the starter lock. Review the generated AGENTS.md section with `klz workspace sync --agents --dry-run --format json`. Keep custom policy outside managed markers. After reviewing changes use `klz workspace sync --agents --format json`.
- Use `immutable: true` for permanent payload identifiers. Never recycle a saved model index. Use `media: true` with `assetKind: image` or `assetKind: file` for managed references. Check site, MIME, ready status, draft references and publication graph. Explicitly review all publishCheck changes and verify stored rows before activation.
- SSR must use the configured runtime URL ahead of build-time defaults. Prefer scoped SDK projections. The documented GET /api/v1/content-revision?site=... returns data.revision for public SDK caches. Recheck after loading, evict on change or error, and bypass shared caching for private revision previews. Only an explicit mock opt-in during standalone development may load sample data.
- Require `features.workspaceRequirements`, `features.workspaceAgents`, `features.immutableFields`, `features.managedMedia`, `features.contentRevision` and `features.runtimeIdentity` for these operations. Use the matching runtime supplied by `klz deploy bundle --mode docker`. An explicit binary is an offline or test override. Never distribute the local candidate.
