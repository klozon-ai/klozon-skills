# Campaign Page Commands

> Prerequisite: Run inside an initialized Klozon site workspace with `klz` installed and `KLZ_TOKEN` configured. If no site workspace or token exists yet, do not generate a standalone HTML file or ask the user to run CLI setup manually—do only lightweight discovery (without reading template source or full content lists of unconfirmed sites), confirm with the user whether to reuse an existing workspace or initialize a new one, then run `klz init` and token bootstrap yourself per [quickstart.md](quickstart.md).
>
> Scope note: This file covers single-page campaign/landing pages (`page` type). If the request involves a full multi-page site or custom navigation architecture, combine [quickstart.md](quickstart.md), [site-schema.md](site-schema.md), and [content-write.md](content-write.md).

```bash
klz schema show --type page --format json
klz schema show --type site_config --format json
klz content get --site <site> --type site_config --slug site-config --format json
```

Read the target template's consumption code for `page.template` and `sections` as well. The `page` Schema declares only a generic `array`; concrete section structures must match the template.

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

Run the template's own type and build checks; before publishing, test that each CTA target works with the site's `capabilities`.
