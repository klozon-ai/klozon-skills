# New site with module preflight and an operations plan

Use this checklist when a single request combines site creation, sample content, localization, module evaluation, payments or an operations handoff. Complete independent checks even if one item is blocked. Keep a separate result for each item. A request to assess a sample prompt permits an isolated trial, not a production rollout.

## 1. Establish the environment and site

- Verify the active Skill files and `klz version --format json` (operationContract 3, preflight 1, discovery 1). Check `klz help --format json` for actual commands, flags and permissions. If missing, follow [quickstart](quickstart.md) and obtain approval before installation. `npx skills add klozon-ai/klozon-skills` installs Skills. Do not run it as a presence check. Distinguish the installed versions from unpublished source changes.
- Resolve the directory once. From the parent use the creation command below. If already in the intended empty site directory, add `--dir .`. For an existing site use [edit-site](edit-site.md). Never nest a new site inside an unrelated existing project.
- Use published sources, record the resolved versions, style, frontend path and site key. Keep the selected template. Only add `--with-examples` if samples are requested. For the following Chinese-only corporate example, require `features.singleLocale=1`, `features.industryExamples=1` and a template that declares support. The examples flag opts in to published sample records in the new local database. Omit it when the user wants a clean start.

```sh
klz new my-site --template corporate-standard --style minimal-light --database sqlite --locale zh-CN --with-examples --format json
cd my-site
klz doctor --intent build --format json
klz site describe --format json
klz module list --format json
klz workflow list --format json
klz schedule list --format json
```

Inspect `klozon.yaml` and the CLI's reported database. For local-only work preserve empty test/prod mode and project fields and any existing targets. Do not configure cloud services, request production secrets, run deploy init or enable schedules. On a multi-part request, preview, role design, module installation, content publication and infrastructure provisioning require distinct decisions.

## 2. Verify the actual public content

- Read the template README and manifest. Check the published counts, titles, bodies, section bindings, product and news records, category relationships, navigation targets and privacy links. Compare `data.exampleCounts` to the live API. The revised corporate-standard sample contains 3 products, 2 categories and 2 news items. Verify category includes, /privacy, /terms and all sitemap URLs. Treat missing examples or incomplete results as a gap. Never invent claims about a real business. For missing industry context, ask or label a fictional example explicitly.
- For Chinese-only sites verify `public.defaultLocale: zh-CN`, `public.singleLocale: true` and the returned `singleLocale`. In frontend-only mode verify the generated public environment setting. Default locale alone does not disable English. Inspect language controls and banners, `/en`, `?lang=en`, canonical and alternate links, sitemap URLs, llms.txt, forms, error states, template labels and stored copy. Use the template's localization layer. Do not change the global reusable template for a single site.
- Prepare missing examples as schema-valid input outside the frontend, then run `klz content apply --dir ./.drafts/content --dry-run --format json` with the intended flags. Show creates, updates, statuses, prices and any affected live records. Validate a single record with `klz content validate --type <type> --file <record.json> --format json`. Review the exact plan again if the flags change. Require explicit approval for batch publication, including in a local database. A local published record is visible to users of that API. Never bypass the API to show drafts.
- Use [the SDK](template-sdk.md) and generated types. Frontend code, SSR, build and packaging scripts must never connect directly to a database, even for read-only access. Check `features.frontendDataAccess` before claiming automatic enforcement. Verify the actual API response and HTML even when it is available.

## Template contracts and HTTP checks

- Start at the workspace root with `klz dev`. Use `klz build` for builds. Verify README commands, manifest paths and actual detail URLs against the generated layout.
- Declare consumed fields in `template.manifest.json` including `i18n`, field sets and `include` relation targets such as `category.title`. Check the manifest against the backend schemas. Undeclared dependencies escape validation.
- Follow `meta.pagination.pageCount` for complete lists, `/sitemap.xml` and `/llms.txt`. Test a server cap below the requested size. Keep explicitly limited homepage selections separate.
- Verify real HTTP status in development and built preview. Missing records and invalid or out-of-range pages return 404 at the route. Page 1 remains valid for an empty collection. Required API failures and timeouts must return 5xx with `Cache-Control: no-store`. Avoid empty fallback lists, mock replacements or false 404s on failure.
- Only in local revision preview, a 404 with PREVIEW_SCOPE_EXCLUDED on site_config permits a minimal preview label with business capabilities disabled. Keep the Agent scope unchanged. An ordinary missing configuration or failed API request must still fail closed.

When database portability or Docker rehearsal is requested, use [database setup](new-site.md#database-portability) and [portable builds](release.md#portable-builds). Use isolated targets only. Verify a real write using synthetic data and compare the same built assets across drivers. Keep the normal SQLite preview local when no such test was requested.

Include every named view for the selected industry. Team variants add task_board and audit_trail. Verify the role boundary, parameter rejection, numeric prices and real boolean values on all selected engines. For Docker use [one SQLite owner](release.md#sqlite-ownership-in-docker). Use the API container for all CLI reads as well as writes because even read commands can record audit events.

## 3. Preflight only the requested modules

Follow [module catalog verification](modules.md#official-catalog-preflight). A planned module list means preflight only unless installation was explicitly approved. A fresh CLI may answer `REGISTRY_REQUIRED`. Use a trusted catalog and independently pinned digest. Report each module's version, compatibility, fields and required permissions, action and route scope, migrations, views, capabilities, deferred checks and conflicts. Distinguish an unavailable source from a schema conflict. Never silently fall back to a developer checkout or `--source-only`.

Preserve an empty module list and absent lock when nothing is installed. Compare the module, workflow and schedule inventories before and after. Do not write migrations, register callers, enable a capability or activate a schedule during this preflight.

## 4. Payment checklist only

Inspect the selected template for the reviewed server adapter. An enterprise site with `commerce` on its roadmap may have neither a payment CLI extension nor callback routes. Do not replace the site, register a foreign extension or provision credentials. For web QR payments, the published ecommerce-store 1.1.0 adapter uses the following checklist. Confirm the adapter version and client mode before integration.

- Use a production HTTPS origin (`PAY_PUBLIC_ORIGIN`) with no path. Do not use localhost for public callbacks.
- WeChat Native QR needs `WECHAT_APP_ID`, `WECHAT_MCH_ID`, `WECHAT_MERCHANT_SERIAL`, `WECHAT_PRIVATE_KEY`, `WECHAT_API_V3_KEY`, `WECHAT_PAY_PUBLIC_KEY_ID` and `WECHAT_PAY_PUBLIC_KEY`. The adapter receives notifications at `/api/payments/wechat`.
- Alipay QR needs `ALIPAY_SELLER_ID`, `ALIPAY_APP_ID`, `ALIPAY_PRIVATE_KEY` and `ALIPAY_PUBLIC_KEY`. The adapter receives notifications at `/api/payments/alipay`.

These are adapter paths. Check that the selected site actually serves them. Follow [payments](payments.md) for different modes, inventory, scoped server tokens and callback verification. Never include credential values in reports.

## 5. Plan ongoing operations

Design only unless account creation is requested. For corporate-standard, scope an editorial role to the actual site and explicitly selected types such as page, product, news and category. Grant `content:<type>:read`, `content:<type>:write` and `content:<type>:publish` for each selected type plus `stats:read`. Content statistics do not grant access to analytics module reports. Exclude lead data, site_config, content deletes, migrations, module management, payment and platform permissions. Avoid wildcard scopes. Have a human review changes to prices and published content.

Check `features.mediaPermissions=1` and the actual command permission map. For the upload-only editorial role add `media:upload`. Never add `media:read`, `media:delete` or `media:*` for this request. Test list and delete preview denials using a scoped test identity. Old versions such as v1.2.8 also permit listing and deletion with `media:upload`. If that contract is active, withhold the grant and explain the gap. Do not run an old CLI with access to the same database and token after the change. A tool allowlist alone cannot narrow CLI privileges.

For an authorized local AI connection use an independently scoped Agent, pin `--as-agent`, and supply `KLZ_TOKEN` via the host secret manager. Never reuse bootstrap credentials. Start with read-only MCP discovery in the site root:

```sh
klz mcp serve --dir . --as-agent site-ops --tools content_list,content_get,stats
```

Confirm the tools exposed by this CLI. Allow `content_create`, `content_patch` and `content_set_status` only when needed. Keep confirmation steps separate. Check for a media tool before proposing it. Use authorized media operations only within the accepted permission boundary. See [MCP](../../klozon-orchestrator/references/mcp.md) and [roles](../../klozon-orchestrator/references/governance.md). Verify denied access to other sites, private leads and administrative operations. Use [revisions](edit-site.md) for edits to published records.

## 6. Handoff

Run `klz check --profile release --format json` on reviewed source. Launch `klz dev` on loopback, read its actual URLs, and verify navigation, localized pages, SDK data, representative detail records and the sitemap. Separate verified results from missing data, untested integrations and pending decisions. Report the preview URL, installed versions, visibility, module preflight outcomes, remaining permissions, and unchanged deployment and schedule state. Never describe a preview or a dry run as an installation, payment integration or deployment.

## CLI 1.3.3 and template alignment

Use the installed `klz` from PATH for every site command, including dev, check, build, preview, MCP and Docker packaging. Keep private binaries, project launchers, developer paths and repository overrides outside the site. Verify `klz version --format json` and `klz doctor --intent build --format json`. The official base, blank and industry 1.3.3 templates require klz 1.3.3 exactly. The framework SDK packages have their own version (1.2.1). If the required release is unavailable, report it and stop. Preserve starter provenance and existing deploy settings. Treat deployment as a separate approved action.

## Workspace and content rules

- Check `requires.engine` and `requires.features` in klozon.yaml before loading contracts. Preserve the starter lock. Review the generated AGENTS.md section with `klz workspace sync --agents --dry-run --format json`. Keep custom policy outside managed markers. After reviewing changes use `klz workspace sync --agents --format json`.
- Use `immutable: true` for permanent payload identifiers. Never recycle a saved model index. Use `media: true` with `assetKind: image` or `assetKind: file` for managed references. Check site, MIME, ready status, draft references and publication graph. Explicitly review all publishCheck changes and verify stored rows before activation.
- SSR must use the configured runtime URL ahead of build-time defaults. Prefer scoped SDK projections. The documented GET /api/v1/content-revision?site=... returns data.revision for public SDK caches. Recheck after loading, evict on change or error, and bypass shared caching for private revision previews. Only an explicit mock opt-in during standalone development may load sample data.
- Require `features.workspaceRequirements`, `features.workspaceAgents`, `features.immutableFields`, `features.managedMedia`, `features.contentRevision` and `features.runtimeIdentity` for these operations. Use the matching runtime supplied by `klz deploy bundle --mode docker`. An explicit binary is an offline or test override. Never distribute the local candidate.

## Official 1.3.3 installation

For a web workspace require Node.js 22.14+ (22.x) or 24.x, pnpm 10.28.2, and Klozon CLI 1.3.3 on PATH. Verify the executable, version and operation contract before creating a site. A missing release is a blocker. Do not fall back to latest, a local template, an engine checkout, an old archive or a hand-written wrapper. Keep the official lockfile and use frozen dependency installs. Docker and database credentials are unnecessary for a default SQLite preview.

The CLI resolves @klozon-ai/starter@1.3.3 for base and blank and reads the v1.3.3 templates.json catalog for industry sites. The SDK has an independent version. Use the four Skills together for cross-role work. When only one is installed, ask for the missing role before following a cross-role reference. Do not substitute a relative path outside the installed skill set.
