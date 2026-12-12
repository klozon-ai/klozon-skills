# Release Commands

## Migration and Build

```bash
klz db migrate --format json
klz template check --manifest ./template.manifest.json --format json
```

After migration and contract validation pass, run `typecheck`, tests, and `build` using scripts from the current frontend site's `package.json`.

## Service and Smoke Checks

```bash
klz serve --host 127.0.0.1 --port 8080
```

After startup, make requests using actual site content:

```bash
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/singletons/site_config?site=<site>'
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/search?site=<site>&q=<keyword>&types=product,page'
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/orders/status?site=<site>'
```

For a site with `commerce` disabled, the last request must return HTTP 403 and `FEATURE_DISABLED`; with it enabled, the request returns normal capability status. Perform the equivalent check for `auth` through `/api/v1/auth/status?site=<site>`. There is no standalone `/health` route; do not describe capability endpoints as general health checks.

## Cache Headers and Query Contract

Cacheable GET responses derive `Cache-Control` from the server's `--cache-ttl`: `max-age` is the TTL in whole seconds and `stale-while-revalidate` is half of it, rounded down and omitted when it would be 0. Non-cacheable and error responses stay `no-store`. Raising `--cache-ttl` therefore also widens the CDN window — verify the reverse proxy and CDN agree with the configured value instead of assuming a fixed 60s.

Single-record endpoints (`/api/v1/contents/<type>/<slug>` and `/api/v1/singletons/<type>`) reject `sort`, `page`, `pageSize`, and `filter[...]` with `400 INVALID_QUERY`. Only `site`, `fields`, and `include` are accepted. A smoke check that appends a filter to a detail URL is a contract violation, not a silent no-op.

Cache keys include only the parameters the endpoint actually consumes, so tracking parameters such as `utm_source` do not fragment the cache; `site` missing, empty, and explicitly `default` normalize to the same key.

Production release also requires production API addresses, session secrets, backups, and rollback configuration for the target platform. Make these external changes only for a user-specified platform with appropriate authorization.

Enable production contract locking consistently through `--production` or `KLZ_PRODUCTION=1`. This mode loads contracts only from workspace `schemas/` and `views/`, ignores `--schema-dir`, `--views-dir`, `KLZ_SCHEMA_DIR`, and `KLZ_VIEWS_DIR`, and rejects directories/files writable by group/other users, symbolic links, and `klz init`. Before deployment, ensure contract files belong to a trusted account with restricted permissions (typically directories `0755`, files `0644`) and parent directories cannot be replaced by untrusted users. This protection does not defend against actors with database write access, database credentials, or host root privileges; deployment isolation must address those risks.

## Multiple Sites and Isolated Workspaces

- **Start with a specific site directory**: When sites coexist or databases/contracts are outside default paths, explicitly pass `--db` and `--schema-dir`:
  ```bash
  klz --db /path/to/<site>.db --schema-dir /path/to/schemas/<site> serve --host 127.0.0.1 --port 8080
  ```
- **Reverse proxy and process management**: Manage `klz serve` in production with `systemd`, `pm2`, or `docker`, behind an Nginx/Caddy reverse proxy. Never expose `*.db`, `data/`, or `schemas/` beneath a static site root.

## Outbox Event Dispatch and Webhooks

After startup, `klz serve` automatically polls `events_outbox` in the background (2s default interval), triggering query-cache invalidation (in-memory by default, or distributed Redis/Valkey cache with `content.*` / `site.*`) and Webhook delivery. On `SIGINT` or `SIGTERM`, it waits for the current batch before closing the database.

## Media Storage and Distributed Cache Configuration

`klz serve` defaults to process-local caching and local-disk media storage (`./media`, serving `GET /media/{key...}`). Configure alternatives through flags or environment variables:

- **Distributed cache (Redis / Valkey)**: Pass `--cache-redis-url redis://host:6379/0` (or `KLZ_CACHE_REDIS_URL`) for shared multi-instance caching and tag-based `UNLINK` invalidation by `site:type`.
- **Media storage and WebP**:
  - Local mode (default): `--media-storage=local`, `--media-dir=./media`, `--media-webp=true|false` (CGO-free pure-Go WebP transcoding switch), and `--media-max-upload-mb=10`.
  - S3/R2-compatible mode: `--media-storage=s3` with `--media-s3-endpoint`, `--media-s3-region`, `--media-s3-bucket`, `--media-s3-access-key`, and `--media-s3-secret-key`; private deployments such as MinIO can add `--media-s3-path-style`.

Manual inspection or one-time dispatch requires `system:admin`:

```bash
klz events list --pending --format json
klz events dispatch --once --format json
```

Declare Webhook subscriptions in the target site's `site_config.payload.webhooks` array (`event_type`, `url`, and `secret`). Delivery uses `POST` with a 5s timeout and headers `X-Klz-Event`, `X-Klz-Delivery`, and `X-Klz-Signature: sha256=<hex>` (HMAC-SHA256 over the raw body). Non-2xx responses and timeouts record `last_error` and retry with exponential backoff without blocking later events.
