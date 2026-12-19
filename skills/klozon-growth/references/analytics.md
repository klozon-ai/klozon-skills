# Statistics and Analytics Commands

## Single-Table Statistics

```bash
klz schema show --type <type> --format json
klz stats --site <site> --type <type> --group-by <field> --metrics count,sum:<field>,avg:<field> --format json
```

`--group-by` supports only `site`, `type`, `status`, or Schema fields marked `filterable`, `sortable`, or `aggregatable`. Fields used by `sum:` and `avg:` must be marked `aggregatable`. Use `--metrics count` for count-only aggregation.

## Cross-Table and Trend Analysis

```bash
klz view run <view_name> --site <site> --param <key>=<value> --format json
```

Read the corresponding `views/*.sql` header first, use declared parameters, and honor its `role`. Check `rowCount` and `truncated` in the result. At the row limit, narrow the filters or add a focused view; do not report a truncated result as a complete total.

Reports must include at least the site, content type or view, measured fields, filter parameters, query date, and missing data. If no suitable view exists, create a named view following [views.md](../../klozon-fullstack/references/views.md) instead of substituting ad hoc raw SQL for a controlled query.
