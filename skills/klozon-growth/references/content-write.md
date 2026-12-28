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

For single-language sites author titles, body text, navigation and SEO fields in `public.defaultLocale`. Use the API record IDs for live relations. Treat generated `content/` examples as initial data, never as a synchronization job. Review fictional examples, prices, privacy text and links before any public release.

## Media Asset Management

Check `features.mediaPermissions=1` and the command permission map. `media:upload` permits upload, batch upload, presign and confirm. `media:read` permits inventory listing within the site scope. `media:delete` is needed both for deletion preview and deletion. Use an explicit site for scoped lists. No existing upload grant gains inventory or deletion. In legacy versions such as v1.2.8 the single upload grant covers all three. Do not give an upload-only identity that legacy permission. Always preview deletions and obtain approval before applying them.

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

After a database switch, compare the same slugs, publish times, tied sort keys, relations and media URLs. Only an authorized `klz data import` should restore historical timestamps. Report differences before approving publication. Keep drafts private and respect the scoped operator identity on the target.

For a Docker SQLite site use the API service CLI with the authorized operator identity or a permitted API. Never mount its data into a local tool. Stop on a database integrity error. Report mistyped view columns to the backend owner.

## Linked catalog operations

When a type declares `publishCheck`, verify `features.publishedChecks=1`. Inspect the site's named views and module fixtures. Keep stable item IDs, allowlisted fields, both ends of references and dependent orderings together. Review draft revisions as a scoped editor. A separate publisher reviews diffs and dry runs, including status transitions. For a coupled batch, verify the complete proposed graph before authorizing any write. Check the current action's output.valid and re-read the public page after an approved change. Never restore an example snapshot over live editorial work.

For local revision previews require `features.revisionMedia=1` when testing local media. Bind both processes to loopback. Treat the API URL as a private capability. Pass it only to the SSR process through the development session. Use the local gateway for browser assets. Check that a referenced ready asset renders, an unreferenced key returns 404 and rendered HTML contains no private preview URL. Never record preview addresses in screenshots, logs or task inputs.

## Workspace and content rules

- Check `requires.engine` and `requires.features` in klozon.yaml before loading contracts. Preserve the starter lock. Review the generated AGENTS.md section with `klz workspace sync --agents --dry-run --format json`. Keep custom policy outside managed markers. After reviewing changes use `klz workspace sync --agents --format json`.
- Use `immutable: true` for permanent payload identifiers. Never recycle a saved model index. Use `media: true` with `assetKind: image` or `assetKind: file` for managed references. Check site, MIME, ready status, draft references and publication graph. Explicitly review all publishCheck changes and verify stored rows before activation.
- SSR must use the configured runtime URL ahead of build-time defaults. Prefer scoped SDK projections. The documented GET /api/v1/content-revision?site=... returns data.revision for public SDK caches. Recheck after loading, evict on change or error, and bypass shared caching for private revision previews. Only an explicit mock opt-in during standalone development may load sample data.
- Require `features.workspaceRequirements`, `features.workspaceAgents`, `features.immutableFields`, `features.managedMedia`, `features.contentRevision` and `features.runtimeIdentity` for these operations. Use the matching runtime supplied by `klz deploy bundle --mode docker`. An explicit binary is an offline or test override. Never distribute the local candidate.
