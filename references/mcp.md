# MCP 服务与工具接入（`klz mcp serve`）

## 启动与宿主配置

```bash
# 为 MCP 宿主签发最小权限 Token（按需选择 reader / drafter / publisher）
klz agent register --name mcp-editor --role publisher --sites <site> --emit-token --format json

# 启动 stdio MCP 服务（JSON-RPC 2.0，stdout 仅输出协议帧，日志写 stderr）
KLZ_TOKEN=<token> klz mcp serve --db <path/to/klozon.db> --schema-dir <path/to/schemas>
```

- 启动时即校验 Token，无效/过期/吊销会立即非零退出；生产模式（`--production`）同时校验 `schemas` 与 `views` 契约目录权限。
- 每次 `tools/call` 会重新校验 Token 与 Agent 状态（`suspended` 立即生效），并在 `audit_logs` 写入 `mcp:<tool>` 记录。

### Claude Desktop / Cursor 配置示例

使用全局安装的 `klz` 命令（若未加入 `PATH`，`command` 改为 `klz` 的绝对路径）：

```json
{
  "mcpServers": {
    "klozon": {
      "command": "klz",
      "args": [
        "mcp",
        "serve",
        "--db",
        "/绝对路径/klozon.db",
        "--schema-dir",
        "/绝对路径/schemas",
        "--token",
        "klz_your_scoped_token_here"
      ]
    }
  }
}
```

## 暴露的 Tool 白名单

| Tool | 对应命令 | 权限点 | 说明 |
| --- | --- | --- | --- |
| `schema_show` | `schema show` | `schema:read` | 查看内容模型 Schema |
| `content_list` | `content list` | `content:<type>:read` | 列表查询（单站点 Token 自动补全 `site`） |
| `content_get` | `content get` | `content:<type>:read` | 按 `slug` 获取单条内容 |
| `stats` | `stats` | `stats:read` | 白名单聚合统计 |
| `view_run` | `view run` | `view:read` | 执行预注册命名 SQL 视图 |
| `template_check` | `template check` | `template:read` | 校验 `template.manifest.json` |
| `content_validate` | `content validate` | `content:<type>:read` | 仅校验载荷，不写库 |
| `content_create` | `content create` | `content:<type>:write` | 两阶段确认创建 |
| `content_patch` | `content update` | `content:<type>:write` | 两阶段确认局部更新 |
| `content_set_status` | `content set-status` | `content:<type>:publish`（`soft_delete: true` 时为 `content:<type>:delete`） | 两阶段确认状态流转/软删除 |

## 约束与两阶段确认

- 治理与批量命令（`agent`、`agents`、`token`、`db`、`site`、`schema import`、`content batch`）**永不暴露**。
- 写入 Tool（`content_create`、`content_patch`、`content_set_status`）默认 `dry_run: true`，仅返回 Diff 与一次性 `confirm_token`（5 分钟 TTL、绑定参数与 Token 身份、进程内内存存储）。
- 真正落库必须以**完全相同的参数**携带 `dry_run: false` 与 `confirm_token` 再次调用；建议在 MCP 宿主侧对写入 Tool 开启逐次人工审批。
- 读 Tool 超时 `10s`，写 Tool 超时 `30s`，单次返回文本上限 `64 KiB`（超出截断并提示分页）。
