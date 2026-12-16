# Modify an Existing Site

Start from the cheapest layer that satisfies the request. Do not read the whole `template/` tree.

## Decision table

| Request | Change here | Commands |
| --- | --- | --- |
| Copy, prices, FAQ, nav, SEO text, hero text | Content (database) | `klz content get` → patch JSON → `content update --dry-run` → `content update` |
| Brand name, logo, header/footer nav, locale | `site_config` record | same as above, `--type site_config --slug site-config` |
| Colors, fonts, radius, dark/light | `template/src/styles/tokens.css` (then `global.css`) | edit; no schema or type changes |
| Whole visual preset | Starter style | `klz site upgrade-template` / re-init with another `--style` only if the user accepts template replacement |
| New/changed section layout | The one page/component named in `template/README.md` route table | edit that file only |
| New field shown on the page | `schemas/*.yaml` → export types → template | `klz schema export --ts ...`, then typecheck |
| Ranking / join / aggregate | `views/*.sql` | see [views.md](views.md) |
| Write endpoint (form, refund, state change) | `routes/*.yaml` + `sql/*.sql` | see [declarative-routes.md](declarative-routes.md) |

## Rules to save tokens

- Start unfamiliar workspaces with one `klz site describe --format json` call to get `siteConfig`, schema summaries, `routes`, `editMap`, and `generated` files to skip.
- **Never** read or grep files listed in `template.generated` or large generated components in `template/src/components/` (over ~20KB, e.g. hero rigs, `*-body.txt`, `i18n.ts`). Open only the single file mapped to the target route.
- Fetch one record, not full lists: `content get --slug <slug>`; when listing, always project fields: `klz content list --type <t> --fields slug,title,status --limit 10 --format json`.
- Batch multi-record or multi-type edits with `klz content apply --dir ./.drafts --dry-run` then `klz content apply --dir ./.drafts`.
- Content edits take effect without a rebuild in `klz dev`; run `klz check` only after touching `template/`, `routes/`, or `schemas/`.
- Copy or visual tweaks never need `schema show`, `template check`, or `db migrate`.

## Verify (pick the smallest that applies)

- Content only: reload the page via `klz dev`; no build.
- Style/template/schema edit: `klz check --format json` (pass `--skip-build` for fast typecheck-only iterations).
