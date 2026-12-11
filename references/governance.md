# Agent and Token Commands

## Registration and Authorization

```bash
klz agent list --format json
klz agent register --name <agent_name> --role <role> --sites <site> --types <type1,type2> --emit-token --ttl 24h --format json
klz agent grant --name <agent_name> --perm <permission> --format json
klz agent revoke-perm --name <agent_name> --perm <permission> --format json
klz token create --agent <agent_name> --ttl 24h --format json
klz token revoke --id <token_id_or_prefix> --format json
```

Omitting `--sites` or `--types` defaults them to `*`, so production Agents must set both explicitly. A raw Token appears only in the creation response; when storing it in `.env` or a secret manager, prevent exposure through shell echo, patches, and public logs.

## Declarative Synchronization

Maintain each entry's `name`, `role`, `allowedSites`, `allowedTypes`, `extraPermissions`, and `deniedPermissions` in `agents.yaml`.

```bash
klz agents sync --file agents.yaml --dry-run --format json
klz agents sync --file agents.yaml --format json
```

Synchronization suspends instances absent from the configuration. Inspect this behavior in the Diff and confirm before execution.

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

`bootstrap-secret` can be registered only once in a database without Agents, Tokens, or bootstrap state. After successful `token init`, the secret is permanently invalidated without requiring a TTY. Protect the secret and delete its file when security policy permits. Both successful and failed registration and consumption are recorded in `audit_logs`.
