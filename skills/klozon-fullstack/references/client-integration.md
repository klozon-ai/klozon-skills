# Client-Neutral Service Integration

For WeChat Pay or Alipay, use [payments.md](payments.md). Route checkout through the trusted site adapter. The direct HTTP guidance below applies to ordinary API calls.

Klozon's service API is the shared contract for website, app, mini-program, and AI clients. A first-party SDK or framework adapter is optional; do not assume that every runtime has a dedicated package.

## Choose the Client Path

- For supported web frameworks, use the installed `@klozon-ai/core` and framework adapter where they fit. See [template-sdk.md](template-sdk.md).
- For native apps, mini-programs, external websites, or other HTTP clients, consume the documented `klz serve` API directly.
- Treat `@klozon-ai/core` as a Web Fetch API client, not as a guaranteed native mobile SDK. Verify runtime compatibility before reusing it.
- Frontend code, SSR, middleware, build and packaging scripts must never connect directly to a database, even for read-only queries. Keep shared business rules in Klozon contracts.

## Discover the Site Contract

Before implementing a client:

1. Run `klz version` and confirm the installed engine supports the required endpoints and capabilities.
2. Read `site_config` to discover the site's `siteType` and `capabilities`; inspect the registered Schema for each content type rather than guessing fields.
3. Identify which operations are public reads, public intake, authenticated user operations, or Agent-governed business writes. Use only documented routes for the installed engine.

Common public service endpoints include:

| Purpose | Endpoint |
| --- | --- |
| Site configuration and capabilities | `GET /api/v1/singletons/site_config?site=<site>` |
| Content list and detail | `GET /api/v1/contents/<type>` and `GET /api/v1/contents/<type>/<slug>` |
| Published-content search | `GET /api/v1/search?site=<site>&q=<query>&types=<type>` |
| AI retrieval context | `POST /api/v1/ai/context?site=<site>` |
| Schema-declared public intake | `POST /api/v1/intake/<type>?site=<site>` |

Use the site's declared fields, filters, pagination, and response contract. List queries have a server-side page-size limit; detail endpoints do not accept list-only parameters. See [template-sdk.md](template-sdk.md), [support-api.md](../../klozon-growth/references/support-api.md), and [ai-retrieval.md](../../klozon-growth/references/ai-retrieval.md) for endpoint-specific rules.

## Capabilities Are Not Authorization

Use `site_config.capabilities` to decide which optional UI or client flows to show. This is a presentation hint, not a security boundary: the server must enforce feature gates and permissions. If a capability is disabled, do not work around the gate by calling another endpoint.

For Agent-authorized writes, use a dedicated least-privilege Token only from a trusted server-side component. **Never embed an Agent, admin, or long-lived service Token in a browser bundle, app package, or mini-program client.** For a site-specific business operation, use its declared `/api/v1/ext/{id}` route and its own permission contract; do not invent an engine endpoint. See [declarative-routes.md](declarative-routes.md).

Do not infer authentication behavior from a capability name. Before implementing login, account, or other private-data flows, verify the exact documented API and token lifecycle for the installed engine and target deployment.

## Client Verification

Test with the actual target runtime and a non-production site. Verify:

- The selected client can reach the configured API origin and sends the correct `site`.
- Disabled capabilities are hidden in the UI and rejected by the server.
- Responses follow the `{ok, data, meta, error}` envelope; handle stable error codes instead of treating an HTTP response as success by itself.
- Public content, authenticated data, and writes use appropriate cache behavior; never cache private or write responses.
- Test lead submissions use synthetic contact details. Do not put real personal information in sample payloads, logs, or screenshots.

If a needed endpoint or client SDK is not documented or available in the installed packages, report that gap rather than inventing a contract.
