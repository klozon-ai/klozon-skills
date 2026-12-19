# Content Cleanup and Write Commands

## Contracts and Validation

```bash
klz schema show --type <type> --format json
klz content validate --type <type> --file ./draft.json --format json
```

`validate` and `create` accept one JSON object; `batch` accepts a JSON array. Schema extension fields belong at the top level of the input object; the storage layer moves them into `payload`, so manual `payload` nesting is unnecessary.

## Single and Batch Draft Creation

```bash
klz content create --site <site> --type <type> --file ./draft.json --dry-run --format json
klz content create --site <site> --type <type> --file ./draft.json --format json
klz content batch --site <site> --type <type> --file ./drafts.json --dry-run --format json
klz content batch --site <site> --type <type> --file ./drafts.json --format json
```

Batch writes are atomic. First ensure every slug in the array is unique within its site and type, and every status is `draft`. Before retrying, query existing slugs; import commands do not automatically upsert.

For existing published records that need review use [revisions](publishing.md) before any live change. Direct update immediately changes the target. Use a patch JSON object for partial corrections:

```bash
klz content update --site <site> --type <type> --slug <slug> --file ./patch.json --dry-run --format json
klz content update --site <site> --type <type> --slug <slug> --file ./patch.json --format json
klz content get --site <site> --type <type> --slug <slug> --format json
```

## Media Asset Management (Requires `media:upload`)

Content media fields store only relative-path `key` values. Prefer the direct CLI commands (no running `klz serve` required) or the HTTP endpoints, then write the returned `key` into the content field:

### CLI (`klz media`, preferred for local files, URL migration, and cleanup)

```bash
# Upload a local image or fetch a remote URL directly into configured storage (local or s3)
klz media upload --site <site> --file ./hero.png --format json
klz media upload --site <site> --url "https://legacy.example.com/photo.jpg" --webp --format json

# Batch upload/fetch from a JSON array of {id?, url|file, filename?} using a concurrent worker pool
# Returns {total, succeeded, failed, map: {<id>: <key>}, items: [...]}
klz media batch --site <site> --file ./media-queue.json --concurrency 4 --format json

# List and delete media assets
klz media list --site <site> --status ready --limit 50 --format json
klz media delete --id <assetId> --dry-run --format json
klz media delete --key <key> --keep-file --dry-run --format json
```

After explicit confirmation repeat the exact deletion command without --dry-run. If unavailable, stop before deletion.

Optional overrides: `--media-storage local|s3`, `--media-dir <dir>`, `--filename <name>`, `--webp=true|false`, `--max-mb <n>` (defaults come from `KLZ_MEDIA_*` env / `config.yaml`).

### HTTP (`klz serve`, for remote clients and large S3 direct uploads)

- **General direct upload (`local` and `s3`, 10MB default limit)**: `POST /api/v1/media/upload` with `multipart/form-data` fields `file` and `site`. Optional `?webp=true|false` overrides the server's `--media-webp` setting.
- **Direct object-storage upload for large files (`s3` only)**: First call `POST /api/v1/media/presign` with `{"site","filename","contentType"}` to obtain a SigV4 presigned `PUT` URL and upload directly to object storage. Then call `POST /api/v1/media/confirm` with `{"assetId","sizeBytes","width","height"}` to mark the asset `ready`.

## Portable Content and Media Export

```bash
# Export clean content + local media into a portable directory for cross-environment apply
klz content export --dir ./seed --status published --with-media
# Import idempotently on another environment (local or s3); existing ./media/<key> assets are reused
klz content apply --dir ./seed --upload-media --publish --dry-run
```

For multi-type upserts use `klz content apply --dir ./.drafts/content --dry-run --format json`. Keep queues outside this directory. Review retained published statuses. After approval remove --dry-run. The content rows, history and outbox commit together. Media uploads and source file write-back are separate. Compare actual records and uploaded assets before retrying after errors.
