# Campaign Page Commands

> Prerequisite: an initialized Klozon site workspace with `KLZ_TOKEN`. If none exists, never write standalone HTML; create one via [new-site.md](new-site.md).
>
> Scope note: This file covers single-page campaign/landing pages (`page` type). If the request involves a full multi-page site or custom navigation architecture, combine [new-site.md](new-site.md), [site-schema.md](site-schema.md), and [content-write.md](../../klozon-growth/references/content-write.md).

```bash
klz schema show --type page --format json
klz schema show --type site_config --format json
klz content get --site <site> --type site_config --slug site-config --format json
```

Read the target template's consumption code for `page.template` and `sections` as well. The `page` Schema declares only a generic `array`; concrete section structures must match the template. Also check whether the chosen Starter renders purely from `page.sections` or relies on built-in collection routes (such as topic stories or highlights) before deciding whether to keep multi-topic content inside `page.sections` or split it into collection records.

Create or update a page:

```bash
klz content validate --type page --file ./landing.json --format json
klz content create --site <site> --type page --file ./landing.json --dry-run --format json
klz content create --site <site> --type page --file ./landing.json --format json
klz content update --site <site> --type page --slug <slug> --file ./landing-patch.json --dry-run --format json
klz content update --site <site> --type page --slug <slug> --file ./landing-patch.json --format json
```

Verify that prices, inventory, campaign dates, and benefits in the copy have factual support. If adding a template section:

```bash
klz template check --manifest <site-web>/template.manifest.json --format json
```

Run the template's own type and build checks; before publishing, test that each CTA target works with the site's `capabilities`. When running multiple local sites concurrently, assign a free API port (such as `--port 8081` if `8080` is already bound) and update the frontend API URL env var to match.
