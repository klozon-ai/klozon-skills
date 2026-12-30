# AI Retrieval: Context API and Vector Indexing

## Shared ranking

For features.knowledge = 1 follow [knowledge import](knowledge.md) to load document passages. Search and AI context share a ranker. Supply lang for the document language and scope for a category. Ordinary content remains independent of document language. Use returned href and heading for knowledge citations. Chat performs a read-only lookup without an Agent or workflow. Explicit business requests are authorized separately.

## Context API

```http
POST /api/v1/ai/context?site=<site>
Content-Type: application/json

{"query":"<user-question>","types":["product","faq"],"limit":5,"maxChars":4000}
```

- Requires `site_config.capabilities.aiSupport = true`; otherwise it returns `403 FEATURE_DISABLED`. `site` comes from the request body, then the query parameter, then defaults to `default`.
- Searches only content with `status = published` that is not soft-deleted. `types` must contain registered types or the request returns `400 INVALID_QUERY`. `limit` defaults to 5 with a maximum of 20; `maxChars` defaults to 4000 with a maximum of 16000.
- Response `data` contains `query`, `contextText` (context blocks numbered with `[n]`), `sources[]` (`type/slug/title/snippet/publishedAt`), and `meta{mode,totalCandidates,truncated}`. Responses are not cached (`Cache-Control: no-store`).
- Check `features.retrievalModes=1` in `klz version --format json` before relying on the workspace policy. Older releases may select hybrid implicitly from credentials.
- `ai.retrieval.mode` defaults to `fulltext` (response mode `fts`). No embedding provider is contacted, even with stored credentials. Dialogue generation is separate.
- `vector` returns only semantic hits and reports unavailable providers as errors. `hybrid` uses reciprocal rank fusion and falls back to `fts` if semantic retrieval fails or finds no usable vectors.
- Use `sources[].href` and `heading` to cite the exact passage. Ask for clarification when the sources do not support an answer.
- The query is the retrieval text. Set lang explicitly when limiting document language. Follow the global response-language rule, preserve quoted source text, and translate explanatory prose only as requested.

## Enable Vector Indexing (Optional)

The chat model uses KLZ_LLM_* independently. No provider, including Ollama, is selected automatically. Vector indexing is disabled by default. `klz serve`, `klz events dispatch`, and `klz ai reindex` enable it only after these environment variables are configured; an OpenAI-compatible `/v1/embeddings` service is required:

| Variable | Purpose |
|------|------|
| `KLZ_EMBEDDING_ENDPOINT` | Complete embeddings endpoint URL (required) |
| `KLZ_EMBEDDING_MODEL` | Model name (required) |
| `KLZ_EMBEDDING_API_KEY` | Optional `Bearer` credential |
| `KLZ_EMBEDDING_DIMENSIONS` | Optional requested vector dimensions |
| `KLZ_EMBEDDING_TIMEOUT` | Optional timeout such as `10s` (default 10s) |

Set server credentials only after the site explicitly opts in. A missing provider blocks vector-only retrieval. Hybrid can still serve text matches.

## Backfill and Rebuild

Require explicit vector or hybrid mode and separate cost approval. Never backfill in fulltext mode.

```bash
klz ai reindex --site <site> [--type <type>] [--force] --format json
```

- Requires `content:publish` (`publisher` or `admin`; `reader` and `drafter` are denied and audited).
- Outputs `indexed`, `skipped`, and `failed` counts. Records with unchanged `content_hash` and model are skipped; `--force` regenerates all embeddings.
- Without embedding configuration, the command reports a configuration error and exits nonzero.
- Run once when first enabling vectors or changing `KLZ_EMBEDDING_MODEL`; retrieval uses only vectors from the current model.

## Automatic Synchronization

Only in vector or hybrid mode with a configured provider, content `created`, `updated`, and `status_changed` events asynchronously update vectors through `events_outbox`. Published content creates or updates vectors; changing to `draft` or `archived`, or soft-deleting, removes them. Provider timeouts and non-2xx responses retry with exponential backoff without affecting other events. Observe or manually advance the queue with:

```bash
klz events list --pending --format json
klz events dispatch --once --format json
```

High-cost warning: `reindex --force` calls the paid embedding API for all published content. Estimate the scope from status and a knowledge sync dry run. Even a normal reindex can incur charges.

## Reviewing published answers

Check search, then AI context, then the answer in each language. For CLI questions compare the site name, requested values and incompatible combinations with the released catalog. Verify that each numbered source actually supports the claim at its linked section. Look for extra flags copied from examples. A permission to upload media does not grant inventory or deletion. Verify the permission section and dry-run support of each operation separately.

A stream may return sources before an error. Require nonempty output and done before relying on the answer. Do not execute partial commands. Count retries against the approved budget. In fulltext mode new records can lack embeddings. Verify zero new embedding candidates and no pending tasks before considering any reindex.

## Live preview and release checks

Use the installed klz 1.3.5. The CLI supplies KLOZON_FRONTEND_PHASE to isolate dev, typecheck and build dependency caches. Preserve the template's phase-specific Vite cacheDir. With dev running, run checks and a build, then open a fresh browser context. Verify the page graphics, actual controls, console and resource responses. An HTTP 200 alone does not validate hydration.

Check features.retrievalModes before AI operations. For multilingual documentation, ai.retrieval.localizedKnowledgeOnly restricts language-qualified retrieval to tagged knowledge. Keep unqualified content queries separate. Verify reverse style lookups, long parameter combinations and numbered citations. Exercise the direct chat SDK and site proxy separately. Reject missing or mismatched terminal IDs, blank answers and interrupted streams without replaying a billed request.

## Model options and command answers

Check `features.modelParameters=1` and `features.chatCommandChecks=1`. Set model options in the private server environment before starting klz. Never accept model controls or credentials from a browser. `KLZ_LLM_THINKING` accepts auto, enabled and disabled. Auto or unset preserves the previous behavior. Only use an explicit override with a compatible provider. `KLZ_LLM_MAX_COMPLETION_TOKENS` is an integer from 1 to 65536 per generation or tool round. Defaults are 1000 for OpenAI-compatible endpoints and 800 for Ollama. Review provider limits and cost. These options do not enable embeddings.

Use a real example identifier such as my-site for an unspecified site name. Preserve default languages unless the user requests a specific site locale. Never place a KLZ_DB assignment, export, DSN or secret placeholder in an example command. Document the private environment and dedicated empty database requirement separately. Validate the complete reply and applicable numbered sources before copying commands. Basic CLI creation replies may be buffered until command checks finish. A completion limit is a failed answer. Do not replay a paid call automatically.
