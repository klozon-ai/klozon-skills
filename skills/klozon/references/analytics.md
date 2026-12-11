# 统计与分析命令集

## 单表统计

```bash
klz schema show --type <type> --format json
klz stats --site <site> --type <type> --group-by <field> --metrics count,sum:<field>,avg:<field> --format json
```

`--group-by` 仅支持 `site`、`type`、`status`，或 Schema 中标记为 `filterable`、`sortable`、`aggregatable` 的字段。`sum:`、`avg:` 的字段必须标记 `aggregatable`。仅计数可使用 `--metrics count`。

## 跨表与趋势

```bash
klz view run <view_name> --site <site> --param <key>=<value> --format json
```

先读取对应 `views/*.sql` 头部，使用声明过的参数并遵守 `role`。检查结果中的 `rowCount` 与 `truncated`；达到行数上限时收窄条件或新增聚焦视图，不能把截断结果当作完整总量。

报告至少注明：站点、内容类型/视图、统计字段、筛选参数、查询日期与缺失数据。没有现成视图时，参照 [views.md](views.md) 新建命名视图，不要执行临时原始 SQL 代替受控查询。
