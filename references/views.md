# 视图命令集

## 文件契约

在 `views/<view_name>.sqlite.sql` 顶部声明：

```sql
/* ---
name: <view_name>
role: public|reader|operator|auditor|admin
cacheTtl: 60s
maxRows: 500
timeoutMs: 3000
params:
  - name: site
    type: string
    required: false
    default: default
  - name: minPrice
    type: number
    required: false
    default: 0
--- */
SELECT ... WHERE site = :site AND ... >= :minPrice
```

只查询已声明物理列及必要 `payload` 字段，使用 `:param` 占位符。公开内容视图应约束 `status = 'published'` 和 `deleted_at IS NULL`。按最小可见范围选择 `role`，并设置合理的行数与超时上限。

数据库特定 JSON、日期和类型转换分别放进 `<view_name>.sqlite.sql`、`<view_name>.postgres.sql` 等方言文件；仅添加文件并不代表后端已支持该数据库。

## 执行验证

```bash
klz view run <view_name> --site <site> --param minPrice=100 --param limit=20 --format json
```

每个非默认参数用单独的 `--param key=value`。非生产模式可通过 `--views-dir <dir>` 或 `KLZ_VIEWS_DIR` 指定视图目录；生产模式固定使用工作区 `views/`，并拒绝对同组或其他用户可写或为符号链接的契约路径。

HTTP 消费方式：

```http
GET /api/v1/views/<view_name>?site=<site>&minPrice=100&limit=20
```

验证时使用 `klz view run <view_name> --site <site> --format json` 与 HTTP 端点实测参数校验、角色限制与返回行数。
