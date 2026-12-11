# 审核与发布命令集

```bash
klz schema show --type <type> --format json
klz content list --site <site> --type <type> --status draft --limit 100 --offset 0 --format json
klz content get --site <site> --type <type> --slug <slug> --format json
```

超过 100 条时使用 `--offset` 翻页，并汇总实际审核范围。

发布或归档前先试算：

```bash
klz content set-status --site <site> --type <type> --slug <slug> --to published --dry-run --format json
klz content set-status --site <site> --type <type> --slug <slug> --to published --format json
klz content set-status --site <site> --type <type> --slug <slug> --to archived --dry-run --format json
klz content set-status --site <site> --type <type> --slug <slug> --to archived --soft-delete --format json
```

`--soft-delete` 只用于明确要求软删除的归档。CLI 没有批量状态子命令时，先列出精确 slug 清单并展示每条 dry-run Diff，确认后逐项执行；任一失败即停止剩余批量操作并报告已完成项。

公开验证：

```http
GET /api/v1/contents/<type>/<slug>?site=<site>
GET /api/v1/search?site=<site>&q=<keyword>&types=<type>
```
