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

Use a patch JSON object for partial corrections:

```bash
klz content update --site <site> --type <type> --slug <slug> --file ./patch.json --dry-run --format json
klz content update --site <site> --type <type> --slug <slug> --file ./patch.json --format json
klz content get --site <site> --type <type> --slug <slug> --format json
```

## Media Asset Upload (Requires `media:upload`)

Content media fields store only relative-path `key` values. Upload through the `klz serve` media endpoints with an Agent Bearer Token, then write the returned `key` into the content field:

- **General direct upload (`local` and `s3`, 10MB default limit)**: `POST /api/v1/media/upload` with `multipart/form-data` fields `file` and `site`. Optional `?webp=true|false` overrides the server's `--media-webp` setting.
- **Direct object-storage upload for large files (`s3` only)**: First call `POST /api/v1/media/presign` with `{"site","filename","contentType"}` to obtain a SigV4 presigned `PUT` URL and upload directly to object storage. Then call `POST /api/v1/media/confirm` with `{"assetId","sizeBytes","width","height"}` to mark the asset `ready`.
