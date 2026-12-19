# Cross-Domain Platform Workflows

Use this guide when a request spans several Klozon domains or clients. Klozon's shared backend, Schemas, capabilities, and governance let different clients reuse one site contract; do not treat a particular site type or frontend as the platform boundary.

## Governed Content-to-Service Loop

1. **Establish scope.** Identify the site, target client(s), content types, enabled capabilities, and the requested outcome. Read the relevant Schemas and verify the installed `klz` version.
2. **Prepare content.** Use [content-write.md](../../klozon-growth/references/content-write.md) to validate source material and create drafts. Do not guess missing business facts.
3. **Review and publish.** Use [publishing.md](../../klozon-growth/references/publishing.md) for human review, `--dry-run`, and explicit approval before publication.
4. **Serve the same contract to each client.** Use [client-integration.md](client-integration.md) for web, app, mini-program, or external-client access. Use [template-sdk.md](template-sdk.md) for supported web SDKs and adapters.
5. **Enable AI support from published knowledge.** Use [ai-retrieval.md](../../klozon-growth/references/ai-retrieval.md) for the published-content context API. The endpoint returns retrieved context and sources; it is not itself a chat UI or an LLM answer service. Ground answers in returned sources and hand off when the available knowledge is insufficient.
6. **Capture and handle leads.** Use [support-api.md](../../klozon-growth/references/support-api.md) to validate and submit a lead. Public intake stores a pending record; do not claim that submission automatically assigns an owner, starts CRM follow-up, or obtains consent unless the site has a separate implementation for it.
7. **Measure only what is instrumented.** Use [analytics.md](../../klozon-growth/references/analytics.md) and named views for available data. Do not claim automatic campaign attribution, support conversion, or response-time metrics unless the site records the required events and fields.
8. **Keep governance continuous.** Follow [governance.md](../../klozon-orchestrator/references/governance.md) for Agent scope, least-privilege Tokens, and lifecycle actions. A client-facing capability switch never grants permission; audit and authorization remain server-side.

## Cross-Client Delivery Checklist

- Keep the backend API and Schema as the shared source of truth.
- Treat web adapters as conveniences; app and mini-program clients can consume documented HTTP contracts without requiring the same frontend framework.
- Use `site_config.capabilities` to shape client experience, while relying on server-side guards for enforcement.
- Keep secrets and privileged Tokens out of shipped clients.
- Verify public reads, feature-disabled behavior, protected operations, error handling, caching, and lead submission in each target client.
- State clearly which steps are built into Klozon and which require a site's Starter, external AI host, CRM, or deployment-specific integration.
