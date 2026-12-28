# SEO / GEO Commands

## Content and Configuration

```bash
klz schema show --type <type> --format json
klz schema show --type site_config --format json
klz content get --site <site> --type site_config --slug site-config --format json
klz content update --site <site> --type <type> --slug <slug> --file ./seo-patch.json --dry-run --format json
klz content update --site <site> --type <type> --slug <slug> --file ./seo-patch.json --format json
```

Verify default and page-level titles, summaries, descriptions, canonical slugs, and media keys. A publisher performs publication.

## Template Output

Reuse `buildJsonLd`, `buildSitemapXml`, and `buildLlmsTxt` from `@klozon-ai/core`. Read the installed SDK type signatures and current template usage first; do not invent parameters.

```bash
klz template check --manifest template/template.manifest.json --format json
```

On generated pages, verify a unique title and description, semantic body content, valid JSON-LD, correct absolute URLs, and that the Sitemap and `llms.txt` exclude drafts, archives, and private data.

Run the manifest command from the generated full site root. Verify relation targets and localized fields. Compare the last published page with sitemap and llms.txt under a smaller API page limit. Verify missing details and out-of-range pages return HTTP 404. On an isolated test server, check required upstream errors produce a non-cacheable 5xx. Do not accept empty 200 responses or index false 404s.
