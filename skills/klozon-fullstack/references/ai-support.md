# AI support and grounded chat

Klozon separates generic inference from optional support business rules:

1. **Public grounded chat (zero modules)**: bind `ai.chat` in `klozon.yaml` and enable its declared capability. Clients call `POST /api/v1/ai/chat` (JSON or SSE). No modules, workflows, support tables, or tools are required.
2. **Independent context retrieval**: bind `ai.context.capability` in `klozon.yaml` (any valid identifier). `POST /api/v1/ai/context` and SDK `getAiContext()` fail closed with `403 FEATURE_DISABLED` when unbound or disabled.
3. **Optional `ai-support` module**: install `klozon-modules/ai-support` (backend-only, `schemaVersion: 2`) when you need session retention (`aiSupportRetention`), satisfaction feedback, consented lead intake, human handoff, or restricted `ai_support_stats` reporting.
   - Apply module migrations (`m_ai_support__*` tables) and explicitly select actions in `routes/modules.yaml`.
   - Select synchronous workflows under `ai.workflows` in `klozon.yaml` and call `POST /api/v1/workflows/stream` from a trusted same-origin server proxy using `Klz-Subject` delegation.
   - Enabling a capability via `klz site enable-capability` never implicitly creates agents or grants permissions; provision the proxy agent explicitly via `klz agent register` / `klz agent grant`.
   - Never fall back private history, member queries, or lead submissions to public `/api/v1/ai/chat`.
4. **Frontend UI (`@klozon-ai/ai-chat` >=1.1.2)**: maintained in `klozon-sdk/packages/ai-chat` (framework-free, zero-dependency `<klozon-chat>` Web Component shipping SSR-safe ESM `createChat()`, standalone IIFE `ai-chat.min.js`, transitional `klozon-chat.js`, and `dist/integrity.json`). Official Web templates dynamically import `@klozon-ai/ai-chat` via `AiChatMount.astro` only when chat capabilities are enabled.
   - **Reuse instead of rebuilding**: do not hand-roll custom chat shells or Markdown parsers in site templates; `@klozon-ai/ai-chat` provides streaming Markdown, clickable `[n]` citation badges, prompt copy/inline edit, retry, and optional thumbs feedback (`feedback` / `onFeedback`).
   - **Styling and business customization**: customize visuals via `variant` (`default` / `soft` / `branded`), `layout` (`floating` / `inline`), `theme`, `position`, `cssVars`, `customCSS`, and `::part(...)`. Inject site-specific controls or lead forms through named `<slot>`s (`launcher`, `header`, `header-title`, `header-actions`, `banner`, `intro`, `suggestions`, `toolbar`, `composer-extra`, `composer-prefix`, `footer`) paired with custom `transport` and `errorMessages`.
   - **Local-first storage & optional DB retention**: conversation history defaults to browser `localStorage` (`storage: "local"`). Only enable `retention: { enabled: true, endpoint }` when the site enables `aiSupportRetention` and exposes a trusted same-origin session proxy; never expose admin-reviewed `sessionPurge` to anonymous browsers.
   - **Live agent replies & non-Klozon sites**: push server/human replies or system notices (`sender: "agent" | "system"`) via `subscribe`, `createPollingSubscriber`, or `instance.pushMessage()`. Non-Klozon sites can integrate via CDN `ai-chat.min.js` with `allowCrossOrigin: true` or a custom `transport`.

## Retrieval policy

Check `features.retrievalModes=1` before using `ai.retrieval`. Keep site policy in klozon.yaml. Full text is the default even when embedding credentials exist. Validate the language, published citations, scope and unsupported questions using the public search and context APIs. The wire mode is `fts`. Do not backfill missing vectors in this mode. Only enable `vector` or `hybrid` after reviewing indexing and query costs. Check `embeddingEnabled`, `embeddingCandidates` and the source-specific task counts before confirming a sync. Never put model secrets in site YAML, frontend code or build output.

Example for a site using document search, after verifying the feature and merging with existing AI bindings:

```yaml
ai:
  retrieval:
    mode: fulltext
    synonyms: [[安装, install], [站点地图, sitemap]]
    weights: {title: 8, heading: 5, keywords: 3, body: 1}
```

Verify the active API returns fts for search and chat. Test at least one question per language and a no-match case. In vector-only mode surface provider failures. In hybrid mode inspect meta.mode to detect fallback. Keep document synchronisation and permission to call a paid generator separate.

## Check command answers and streams

For command answers check the positional site name, requested option values, exclusions and prerequisites against the current CLI and published catalog. Keep unspecified defaults. A network database must be dedicated and empty even in a new directory. Keep KLZ_DB private. Verify each citation against its own language and section. Search can return one hit per document while AI context cites multiple anchors. Treat a stream as complete only after nonempty text and a valid done event. Discard incomplete commands and never retry a paid request automatically.

Exercise a named site with an alternate style, single locale, requested samples and an explicit database. Also ask for a database alone to catch surprise language changes. Test invalid combinations separately. A published example is evidence for its own arguments. Adapt it only when the reference verifies the values and combination. Compare the returned source numbers, option definitions and limits with the rendered anchors. Never execute raw model output. Reconstruct reviewed commands in a disposable workspace.

Check both the basic chat endpoint and any site proxy. Simulate idle comments, an empty answer, missing terminal event, early close and provider error. Count requests and verify there is no automatic replay. Record only safe request IDs, durations, completion state and failure categories. A source list or HTTP 200 alone cannot establish success.

## Live preview and release checks

Use the installed klz 1.3.5. The CLI supplies KLOZON_FRONTEND_PHASE to isolate dev, typecheck and build dependency caches. Preserve the template's phase-specific Vite cacheDir. With dev running, run checks and a build, then open a fresh browser context. Verify the page graphics, actual controls, console and resource responses. An HTTP 200 alone does not validate hydration.

Check features.retrievalModes before AI operations. For multilingual documentation, ai.retrieval.localizedKnowledgeOnly restricts language-qualified retrieval to tagged knowledge. Keep unqualified content queries separate. Verify reverse style lookups, long parameter combinations and numbered citations. Exercise the direct chat SDK and site proxy separately. Reject missing or mismatched terminal IDs, blank answers and interrupted streams without replaying a billed request.

## Model options and command answers

Check `features.modelParameters=1` and `features.chatCommandChecks=1`. Set model options in the private server environment before starting klz. Never accept model controls or credentials from a browser. `KLZ_LLM_THINKING` accepts auto, enabled and disabled. Auto or unset preserves the previous behavior. Only use an explicit override with a compatible provider. `KLZ_LLM_MAX_COMPLETION_TOKENS` is an integer from 1 to 65536 per generation or tool round. Defaults are 1000 for OpenAI-compatible endpoints and 800 for Ollama. Review provider limits and cost. These options do not enable embeddings.

Use a real example identifier such as my-site for an unspecified site name. Preserve default languages unless the user requests a specific site locale. Never place a KLZ_DB assignment, export, DSN or secret placeholder in an example command. Document the private environment and dedicated empty database requirement separately. Validate the complete reply and applicable numbered sources before copying commands. Basic CLI creation replies may be buffered until command checks finish. A completion limit is a failed answer. Do not replay a paid call automatically.

## Docker verification

Require `dockerRuntimeContracts=1` and `dockerSSRLoopback=1` before relying on built-in workflow delivery. Inspect the packaged prompts and read-only API mounts. Keep the server proxy on its injected loopback endpoint. For selected AI workflows provision a fresh site-scoped runner via the runtime-only `KLZ_SUPPORT_TOKEN` binding. Never forward user-supplied credentials. Confirm denial without a runner, invalid requests, cross-origin rejection and a complete stream with sources and a final ID. Use local mock inference unless the user explicitly approves paid tests.
