---
name: klozon
description: Klozon 平台统一操作入口。覆盖新手从零建站、站点初始化与 Schema 架构、Agent 治理与 RBAC、内容录入/发布/迁移、订单履约、财务审计、数据分析、客服线索、SEO/GEO、活动落地页、命名 SQL 视图、模板与 SDK 开发、MCP 服务接入、发布运维。任何涉及 klz CLI、Klozon 站点内容或业务数据的任务都先使用本 Skill，再按路由表加载对应 references 文件。
---

# Klozon 统一操作手册

本 Skill 是 Klozon 全部岗位能力的统一入口。各岗位领域知识收编在 `references/` 目录，**按任务只加载需要的那一个文件**，不要一次全读。

## 使用方式

1. 在下表定位当前任务对应的领域。
2. 只读取对应的 `references/<file>.md`，严格按其中的命令与约束执行。
3. 涉及多个领域时，按主任务选一个为主，需要时再补读第二个。

## 路由表

| 任务领域 | 触发场景 | 加载文件 |
| --- | --- | --- |
| 新手引导 | 首次安装 `klz`、从零在空目录初始化独立站点（`klz init`）、引导管理员凭证 | [references/quickstart.md](references/quickstart.md) |
| 站点架构 | 建站、`klz site init`、能力升级、SQL 导入 Schema（`schema import`）、Schema 设计、TS 类型导出 | [references/site-schema.md](references/site-schema.md) |
| Agent 治理 | Agent 注册、grant/revoke、`agents sync`、挂起卸载、Token | [references/governance.md](references/governance.md) |
| 内容录入 | 资料清洗、批量导入、旧站迁移、`content create/batch`、媒体上传（`/api/v1/media/*`） | [references/content-write.md](references/content-write.md) |
| 内容发布 | 草稿审核、`set-status` 发布/归档、批量状态变更 | [references/publishing.md](references/publishing.md) |
| 订单履约 | 交易站订单核对与履约操作 | [references/orders.md](references/orders.md) |
| 财务审计 | 订单/支付/审计日志只读对账、异常报告 | [references/audit.md](references/audit.md) |
| 数据分析 | `stats`、命名视图聚合、经营/转化分析 | [references/analytics.md](references/analytics.md) |
| 客服线索 | 知识库问答、`intake` 线索提交 | [references/support-api.md](references/support-api.md) |
| AI 检索 | `POST /api/v1/ai/context`、混合检索、`KLZ_EMBEDDING_*` 配置、`klz ai reindex` 向量回填 | [references/ai-retrieval.md](references/ai-retrieval.md) |
| SEO / GEO | 元数据、结构化数据、Sitemap、`llms.txt` | [references/seo.md](references/seo.md) |
| 活动落地页 | page 契约专题页、结构化 sections、转化 CTA | [references/landing.md](references/landing.md) |
| 命名视图 | `views/*.sql` 创建/修改/验证、跨表 JOIN 聚合 | [references/views.md](references/views.md) |
| 模板开发 | `@klozon/sdk`、框架适配、`template.manifest.json` | [references/template-sdk.md](references/template-sdk.md) |
| MCP 接入 | `klz mcp serve`、Claude Desktop / Cursor 配置、MCP Tool 白名单与两阶段确认 | [references/mcp.md](references/mcp.md) |
| 发布运维 | `db migrate`、构建验收、服务启动、媒体存储与 Redis 缓存配置、capability 检查、`klz events` | [references/release.md](references/release.md) |

## 全局纪律（所有领域通用）

- 命令从独立站点工作区根目录运行，直接调用 `PATH` 中的 `klz`；带凭证的调用统一 `--format json`。
- 高危写操作（改价、批量发布、退款、删除）先 `--dry-run` 输出 Diff 摘要，确认后执行。
- 严禁绕过 `klz` 直接修改数据库文件；写 SQL 或 `views/*.sql` 前必读工作区 `db/schema.snapshot.sql`（由 `klz db migrate` 生成）与 `schemas/*.yaml`。
- 每个 Agent 使用自己的最小权限 Token，不共用高权限凭证；遇 `403 FEATURE_DISABLED` 先核对站点 `capabilities`。
- 原生 `include` 仅支持按 `contents.id` 单层关联，`stats` 仅支持单表白名单聚合；遇多对多中间表、多层/反向关联、跨表 `JOIN` 或复杂聚合（包括 `schema import` 的 `advisories` 提示），必须转用 `views/*.sql` + `klz view run`。

