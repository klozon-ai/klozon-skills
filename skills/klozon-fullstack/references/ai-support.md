# Configure AI support

## After setup

1. Check `klz version --format json` for `data.features.support = 1`. Inspect `klz new` warnings, `klz site init` and capability notices, then run `klz doctor --format json` in the site root. A ready workspace can still have missing model settings.
2. Read the published `site_config.capabilities.aiSupport`. A preset seeds the value at initialization. Editing YAML alone does not change an existing site. If enabling support is authorized, use `klz site enable-capability --feature aiSupport --format json` with a site manager.
3. When enabled, report missing model settings and the active environment file to the operator. Continue unrelated site work. Keep blank settings blank until a provider is chosen. Klozon never auto-detects, installs, starts or selects Ollama. Do not assume a local model is available on the deployment host.

## Provider settings

The Go process reads shell settings first, including explicitly empty values. Local files load in order from `.env` to `.env.local`. With `-e prod`, only `.env.prod` and then `.env.prod.local` load. Check overrides when switching providers. Keep local keys in untracked `.env` and deployment secrets in `.env.<env>.local` or a secret manager. Never request raw keys in chat, print their values, or put credentials in YAML, browser code or public variables.

| Purpose | Settings | If omitted |
| --- | --- | --- |
| Generate answers | `KLZ_LLM_ENDPOINT`, `KLZ_LLM_MODEL`, `KLZ_LLM_API_KEY`, optional `KLZ_LLM_TIMEOUT` | An enabled chat endpoint returns 503 MODEL_NOT_CONFIGURED when required settings are missing |
| Optional hybrid retrieval | `KLZ_EMBEDDING_ENDPOINT`, `KLZ_EMBEDDING_MODEL`, optional `KLZ_EMBEDDING_API_KEY`, `KLZ_EMBEDDING_DIMENSIONS`, `KLZ_EMBEDDING_TIMEOUT` | Retrieval uses full-text search without the endpoint and model |

For a hosted chat model, use its full HTTPS Chat Completions endpoint, model ID and key. Configure the embeddings endpoint and credentials separately. For an explicitly requested local Ollama test, check `ollama list` on the server and substitute installed model names. Loopback chat permits an empty key.

```dotenv
KLZ_LLM_ENDPOINT=http://127.0.0.1:11434/api/chat
KLZ_LLM_MODEL=<installed-chat-model>
KLZ_EMBEDDING_ENDPOINT=http://127.0.0.1:11434/v1/embeddings
KLZ_EMBEDDING_MODEL=<installed-embedding-model>
```

Restart the relevant `klz dev` or `klz serve` process after changes. For first-time vector setup or a changed embedding model, have an authorized publisher run `klz ai reindex --type page --format json` for page content and repeat for other applicable published types in the selected environment. Check the failed count and verify `data.meta.mode` on `POST /api/v1/ai/context`. A successful context lookup alone cannot verify chat generation.

## Unified knowledge

Check features.knowledge = 1 and features.knowledgeSync = 1 for manifest synchronization. Keep static rendering independent. Only for sites requesting document sync, check features.workspaceKnowledge = 1, declare knowledge.sources in klozon.yaml, require a complete export before sync, and check klz knowledge status separately after asynchronous indexing. For document import use the reviewed knowledge schema and [knowledge sync procedure](../../klozon-growth/references/knowledge.md). Do not configure KLZ_SUPPORT_INDEX_DIR or use a browser index for retrieval. The API reads published content and embeddings from the site database. Use the same types, lang and scope when comparing citations. Provide an isolated business runner token only for explicitly configured business workflows. The workflow declares the Agent. Basic chat must work without a runner and must not enqueue a measurement workflow.

## Site actions through workflows

For business extensions check `data.features.supportBindings = 1`. The base widget uses the published site_config.brandName and reads active collections from the optional knowledge.sources section of klozon.yaml. Without a source list the default is page and any registered knowledge type. Use links on a content source to map specific slugs to site-relative URLs. Never generate a separate root support directory or put site rules in the engine or the shared widget.

Keep browser actions opt-in. Each supported workflow declares a top-level support block. Omit it for internal workflows. The reserved answer action never dispatches a workflow. Only explicitly listed actions can be requested; a workflow name is not an HTTP action. Inspect `klz workflow list --format json` before adding or calling an entry.

```yaml
support:
  actions: [plan]
  mode: generate
  prepare: desk.classify
  measure: measure
```

- Bind a single unconditional module step with no read, view, draft, approval, connector, task, parallel branch, cron or event. Keep existing approval workflows separate. The pure prepare action runs in the same module with the same permission as the step. Declare only necessary inputs. Its object output must match the workflow inputs. Review what it returns because the workflow persists those values.
- For generate, classify into anonymous tags and language before enqueue. The step returns a required string prompt and optional string append. The engine substitutes {{message}} in append only after generation. Keep templates, localized copy and classification rules in the module.
- For intake, configure intake as a registered public intake type and fields as an explicit destination-to-source map. Allowed sources are request.email, request.message, request.topic, request.consent, run.id and required output fields such as output.priority. The preparer may see the topic, message and consent, never the email. It must return only boolean signals. Verify consent and the intake capability, and check the private pending receipt. Never copy form text into workflow inputs or use it for model generation.
- For record, restrict event names and allowed channels in a site module. A successful generation or intake may reference a record workflow through measure. It must use the same runner and cannot chain another measurement. Failure to measure must not trigger duplicate submissions.

Check candidate impact before activation. Preserve existing callers by adding new actions for incompatible schemas. Review schedules, verify `klz module test --format json` and check `klz workflow check --format json` using the runner. Restart the API after changing contracts. Validate a normal answer without credentials, reject unbound actions and test business paths with an authorized, site-scoped token. Use a disposable site for write tests. Keep secrets out of manifests, logs and browser code.

## Delivery check

Check `data.features.moduleFrontend = 1` and inspect installed modules. For first installation from a trusted registry, review `klz add support --dry-run --format json` and the browser code before running `klz add support --format json`. Follow [module installation](modules.md) for catalog integrity and permissions. Mount the returned element and module entry URL only when enabled. Restart the API after installation. The widget uses the same-origin `POST /api/v1/support/chat`. The Go API owns retrieval and inference. Route `/api/v1/*` and `/media/*` at the deployment layer and preserve streaming. Basic Q&A needs no separate support server. Enable plans and contact only with matching site contracts and permissions.

Test with a known published question through the Web port, using JSON and `Accept: text/event-stream`. Verify relevant sources, incremental delta events, and a final done event. A no-match clarification can complete without calling a model. Treat an error event or premature EOF as failure even after HTTP 200. Report 403 FEATURE_DISABLED separately from missing model settings.
