# AI Retrieval: Context API and Vector Indexing

## Context API

```http
POST /api/v1/ai/context?site=<site>
Content-Type: application/json

{"query":"<user-question>","types":["product","faq"],"limit":5,"maxChars":4000}
```

- Requires `site_config.capabilities.aiSupport = true`; otherwise it returns `403 FEATURE_DISABLED`. `site` comes from the request body, then the query parameter, then defaults to `default`.
- Searches only content with `status = published` that is not soft-deleted. `types` must contain registered types or the request returns `400 INVALID_QUERY`. `limit` defaults to 5 with a maximum of 20; `maxChars` defaults to 4000 with a maximum of 16000.
- Response `data` contains `query`, `contextText` (context blocks numbered with `[n]`), `sources[]` (`type/slug/title/snippet/publishedAt`), and `meta{mode,totalCandidates,truncated}`. Responses are not cached (`Cache-Control: no-store`).
- `meta.mode`:
  - `fts`: Database full-text search, used when vectors are not configured, no vectors exist for the site/model, or query embedding fails; fallback does not return 5xx.
  - `hybrid`: FTS and vector cosine similarity fused with RRF, allowing semantic recall without keyword overlap.
- Base answers only on content in `sources`; callers do not need to distinguish modes or handle fallback.
- The `query` language controls retrieval, not response language. Follow the global response-language rule, preserve quoted source text, and translate explanatory prose only as requested.

## Enable Vector Indexing (Optional)

Vector indexing is disabled by default. `klz serve`, `klz events dispatch`, and `klz ai reindex` enable it only after these environment variables are configured; an OpenAI-compatible `/v1/embeddings` service is required:

| Variable | Purpose |
|------|------|
| `KLZ_EMBEDDING_ENDPOINT` | Complete embeddings endpoint URL (required) |
| `KLZ_EMBEDDING_MODEL` | Model name (required) |
| `KLZ_EMBEDDING_API_KEY` | Optional `Bearer` credential |
| `KLZ_EMBEDDING_DIMENSIONS` | Optional requested vector dimensions |
| `KLZ_EMBEDDING_TIMEOUT` | Optional timeout such as `10s` (default 10s) |

Missing either required variable selects FTS mode with no additional overhead.

## Backfill and Rebuild

```bash
klz ai reindex --site <site> [--type <type>] [--force] --format json
```

- Requires `content:publish` (`publisher` or `admin`; `reader` and `drafter` are denied and audited).
- Outputs `indexed`, `skipped`, and `failed` counts. Records with unchanged `content_hash` and model are skipped; `--force` regenerates all embeddings.
- Without embedding configuration, the command reports a configuration error and exits nonzero.
- Run once when first enabling vectors or changing `KLZ_EMBEDDING_MODEL`; retrieval uses only vectors from the current model.

## Automatic Synchronization

Content `created`, `updated`, and `status_changed` events asynchronously update vectors through `events_outbox`. Published content creates or updates vectors; changing to `draft` or `archived`, or soft-deleting, removes them. Provider timeouts and non-2xx responses retry with exponential backoff without affecting other events. Observe or manually advance the queue with:

```bash
klz events list --pending --format json
klz events dispatch --once --format json
```

High-cost warning: `reindex --force` calls the paid embedding API for all published content. Estimate the scope first with a run without `--force`.
