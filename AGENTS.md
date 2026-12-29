## Official 1.3.4 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.4 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.4 for base and blank and reads the v1.3.4 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.

For slow installs, keep the requested version and verify both archive and executable digests. Distinguish a preflight timeout from an existing partial workspace. Preserve the verified pnpm store and lockfile. Retry creation only after confirming the target was untouched. Check `klz config export` for `starter.pnpmTotalTimeout` before using the pnpm timeout overrides. Never disable integrity checks or expose registry credentials.

For documentation sync, distinguish CLI, template, SDK and module versions. Derive permissions and flags from the verified CLI. Stage site updates for independent review, verify prompt files are included in the checked snapshot and keep credential rotation, paid indexing and deployment separately authorized.

## Retrieval policy

Check `features.retrievalModes=1` before using `ai.retrieval`. Keep site policy in klozon.yaml. Full text is the default even when embedding credentials exist. Validate the language, published citations, scope and unsupported questions using the public search and context APIs. The wire mode is `fts`. Do not backfill missing vectors in this mode. Only enable `vector` or `hybrid` after reviewing indexing and query costs. Check `embeddingEnabled`, `embeddingCandidates` and the source-specific task counts before confirming a sync. Never put model secrets in site YAML, frontend code or build output.

For command answers check the positional site name, requested option values, exclusions and prerequisites against the current CLI and published catalog. Keep unspecified defaults. A network database must be dedicated and empty even in a new directory. Keep KLZ_DB private. Verify each citation against its own language and section. Search can return one hit per document while AI context cites multiple anchors. Treat a stream as complete only after nonempty text and a valid done event. Discard incomplete commands and never retry a paid request automatically.

## Live preview and release checks

Use the installed klz 1.3.4. The CLI supplies KLOZON_FRONTEND_PHASE to isolate dev, typecheck and build dependency caches. Preserve the template's phase-specific Vite cacheDir. With dev running, run checks and a build, then open a fresh browser context. Verify the page graphics, actual controls, console and resource responses. An HTTP 200 alone does not validate hydration.

Check features.retrievalModes before AI operations. For multilingual documentation, ai.retrieval.localizedKnowledgeOnly restricts language-qualified retrieval to tagged knowledge. Keep unqualified content queries separate. Verify reverse style lookups, long parameter combinations and numbered citations. Exercise the direct chat SDK and site proxy separately. Reject missing or mismatched terminal IDs, blank answers and interrupted streams without replaying a billed request.

## Model options and command answers

Check `features.modelParameters=1` and `features.chatCommandChecks=1`. Set model options in the private server environment before starting klz. Never accept model controls or credentials from a browser. `KLZ_LLM_THINKING` accepts auto, enabled and disabled. Auto or unset preserves the previous behavior. Only use an explicit override with a compatible provider. `KLZ_LLM_MAX_COMPLETION_TOKENS` is an integer from 1 to 65536 per generation or tool round. Defaults are 1000 for OpenAI-compatible endpoints and 800 for Ollama. Review provider limits and cost. These options do not enable embeddings.

Use a real example identifier such as my-site for an unspecified site name. Preserve default languages unless the user requests a specific site locale. Never place a KLZ_DB assignment, export, DSN or secret placeholder in an example command. Document the private environment and dedicated empty database requirement separately. Validate the complete reply and applicable numbered sources before copying commands. Basic CLI creation replies may be buffered until command checks finish. A completion limit is a failed answer. Do not replay a paid call automatically.

When using a custom pnpm store, set the same absolute npm_config_store_dir for dependency installation and klz change check. Populate both lockfiles in a trusted workspace. The isolated install uses frozen dependencies offline and fails on a cache miss. Never forward registry tokens to a candidate.

## Docker runtime and integration tests

Read the actual feature flags in `klz version --format json`. Do not assume an installed patch has these capabilities.

- With `dockerRuntimeContracts=1`, verify read-only API mounts for the site's routes, SQL, workflows, connectors and referenced prompts. Check the unpacked bundle and the running workflow list. Do not fix missing files by mounting a developer checkout.
- With `dockerSSRLoopback=1`, standalone SSR uses the injected loopback API in the API container's network namespace. Keep the site origin check. Only a server-side workflow proxy may receive a separate site-scoped `KLZ_SUPPORT_TOKEN` at runtime. Keep admin, database and provider secrets out of Node and Nginx. Never publish resolved Compose settings.
- With `moduleFixtureDialects=1`, integration examples run in a fresh database per case. MySQL and PostgreSQL need local Docker. A failed fixture or unavailable engine blocks release verification. Never reuse the workspace connection or silently substitute SQLite.

Run `python3 scripts/verify-cli.py --require-docker-runtime` when checking a build that claims these three capabilities. Verify workflow behavior separately in a running bundle.
