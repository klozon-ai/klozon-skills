# Import public knowledge and verify hybrid retrieval

Check `klz version --format json` for `data.features.knowledge = 1` and run `klz doctor --format json` in the selected workspace. Confirm the site and profile. For file-based imports only, if `klz schema show --type knowledge --format json` fails, use the full-stack change procedure to review the schema from the engine's docs/examples/knowledge.yaml. Keep the site's existing schemas. For one-off document import, use a separate site-scoped publisher limited to knowledge.

## Sync a declared collection

Only set up knowledge synchronization for sites that need it. Check `data.features.workspaceKnowledge = 1` and `data.features.knowledgeSync = 1`. Declare optional `knowledge.sources` in the existing klozon.yaml. Omit the entire section when unused. A missing declaration yields configured=false and skipped=true, without changing data. Legacy workspaces may have a standalone knowledge.yaml. Never keep both declarations. Preserve source IDs and compare previews when migrating. Preserve static rendering and source documents. The separate schemas/knowledge.yaml validates imported passages only. Use schema:read, per-type read and publish, plus content:knowledge:write for file sources. Restrict the identity to the target site and types. Use --source to limit scope. A status check needs only schema and relevant content read permissions.

```yaml
knowledge:
  sources:
    - id: official
      format: json
      path: template/dist/knowledge
      requiredLanguages: [zh, en]
    - id: pages
      format: content
      type: page
```

File formats include markdown, text and json. Select reviewed workspace-relative paths. Use basePath and lang for file sources. Native content refers to an existing published collection, with no copy. On engines with supportBindings, enabled sources also determine support retrieval. Use the optional links map on a content source to map slugs to site-relative citation URLs. Do not use a singleton or intake type. A missing path, empty snapshot or absent required language is a blocker. Never substitute a partial snapshot to unblock synchronization.

```sh
klz knowledge sync --dry-run --format json
klz knowledge sync --source official --dry-run --format json
klz knowledge sync --source official --confirm <reviewed-digest> --format json
klz knowledge status --source official --format json
```

For the official site build once and sync both languages from that same build. Report site, profile, sources, change counts, affected links and embeddingCandidates. Obtain approval for publication and archival after preview. Use the same --source, environment, model and snapshot with the exact approved digest. To retire a file source keep its ID and set enabled: false, then preview and confirm before removing the entry. Never treat an omitted source as retired. Do not disable native content to withdraw published records.

Plain sync previews content changes; if none remain it may queue missing embeddings. Only --dry-run is always read-only for content and tasks. Check dryRun before claiming changes. A committed transaction invalidates obsolete vectors and search results. queued counts new background tasks, never finished vectors. The source index counts in a sync report are pre-commit. Run status separately using the worker's embedding settings. Check vectorsReady, published, indexed, pending, retrying and missing. No model means deferred work; keep full-text search available. Use a configured klz serve or an authorized dispatcher, and upgrade all consumers together. Do not print secrets. After repairing the provider re-run the preview to verify idempotence and identify missing work. Do not auto-publish on build.

## One-off import

Accept only reviewed, public Markdown, UTF-8 text or JSON document arrays. Import from a dedicated directory. Each JSON document needs a name and a site-relative href. It may include lang, scope, group, detail, aliases, keywords and sections with heading, anchor and text. Keep language and link stable. Choose a stable source name for each independently synchronized collection.

```sh
klz knowledge import ./docs --source handbook --base-path /docs --lang en --dry-run --format json
klz knowledge import ./docs --source handbook --base-path /docs --lang en --confirm <digest> --format json
```

New passages default to draft. Existing status is preserved without --publish. Preview again after any change to the files, flags, environment or stored contents. Review changes before updating existing published records. Never include secrets, unpublished material, visitor submissions or personal data in a public import.

## Publish a reviewed snapshot

```sh
klz knowledge import ./public-docs --source handbook --publish --sync --dry-run --format json
klz knowledge import ./public-docs --source handbook --publish --sync --confirm <digest> --format json
klz ai reindex --type knowledge --format json
```

Use --sync only with a complete snapshot of the selected source. Omitted published passages of that source will be archived, including omitted languages. For a partial update omit --sync. Report site, source, counts and changed links. Obtain explicit approval after the preview for bulk publication or archival. Use the reviewed digest, never silently refresh it. Publishing and deployment are separate. For a named environment append `-e <env>` consistently.

The official site's build produces temporary import input in template/dist/knowledge. Use --source official for the entire bilingual snapshot. Runtime search and chat use the database. Building a template alone never updates published knowledge.

## Verify

- Re-run the exact preview. Check that created, updated and archived are zero and unchanged equals passages.
- Embedding is optional. Run reindex with the intended provider after first setup or a model change. Check failed=0. Indexed plus skipped should match published passages for the selected type. For normal writes the outbox maintains embeddings when the configured worker processes events.
- Compare GET /api/v1/search and POST /api/v1/ai/context with the same site, query, types, lang and scope. GET uses q and comma-separated types. POST uses query and an array. Check meta.mode and data.meta.mode respectively. Verify matching leading citations and language. Expect fts without usable semantic candidates and hybrid when vector retrieval contributes. Never claim semantic retrieval from an HTTP 200 alone.
- With aiSupport enabled, verify SSE chat with a known published question and no business runner. Require sources, incremental deltas, done and workflow=false. Check that business actions reject missing or mismatched runner credentials. Never create a lead or contact a person as an implicit test.
