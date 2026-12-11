# Klozon Skills

```text
 _  __ _     ______
| |/ /| |   |__  /
| ' / | |     / /
| . \ | |___ / /__
|_|\_\|_____/_____|
```

**让 AI Agent 帮你构建、管理并交付 Klozon 站点。**

[English](README.md) | **简体中文**

Klozon 官方 AI Agent 技能包，适用于 **Claude Code、Cursor、Antigravity、Codex** 等支持 Agent Skills 的客户端。安装后，AI Agent 可以通过全局 `klz` 命令完成站点初始化、Schema 设计、内容管理、MCP 接入与发布运维。

Skill 指令使用英文编写，以保证跨客户端行为一致。Agent 会按你最近一次请求使用的语言回复；除非你要求翻译或本地化，已有内容会保留原语言。

## 为什么选择 Klozon Skills？

- **统一入口**：从 `klozon` 开始，仅加载当前任务所需的操作指南。
- **覆盖站点全生命周期**：从初始化、Schema 设计到内容发布与部署。
- **更安全的操作**：采用最小权限 Token、Dry-run 预览和高风险写入显式确认。
- **灵活的接入方式**：支持终端 Agent，也可以通过 MCP 接入其他 AI 客户端。

## 能力总览

| 能力 | Agent 可以帮你做什么 | 操作指南 |
| --- | --- | --- |
| 快速开始 | 安装 `klz`、初始化独立站点、引导管理员 | [快速开始](references/quickstart.md) |
| 站点架构 | 初始化站点、启用能力、导入 SQL Schema、导出 TypeScript 类型 | [站点与 Schema](references/site-schema.md) |
| Agent 治理 | 注册 Agent、配置 RBAC、同步权限、管理 Token | [Agent 治理](references/governance.md) |
| 内容创作 | 校验、创建、局部更新和批量导入内容，上传媒体 | [内容创作](references/content-write.md) |
| 内容发布 | 审核草稿，安全地发布、归档或批量更新内容 | [内容发布](references/publishing.md) |
| 落地页 | 构建结构化营销页面、内容区块与转化 CTA | [落地页](references/landing.md) |
| MCP 集成 | 配置 Cursor 或 Claude Desktop、Tool 白名单与两阶段写入 | [MCP 集成](references/mcp.md) |
| 命名 SQL 视图 | 创建并运行可复用视图，处理 JOIN 和复杂聚合 | [命名视图](references/views.md) |
| 数据分析 | 聚合统计数据，分析业务表现与转化 | [数据分析](references/analytics.md) |
| 订单管理 | 检查商城订单并辅助履约 | [订单管理](references/orders.md) |
| 财务审计 | 以只读方式核对订单、支付与审计日志 | [财务审计](references/audit.md) |
| 客服与线索 | 基于知识库回答问题，通过 `intake` 提交线索 | [客服 API](references/support-api.md) |
| AI 检索 | 获取 AI 上下文、配置混合检索、重建向量索引 | [AI 检索](references/ai-retrieval.md) |
| SEO / GEO | 管理元数据、JSON-LD、Sitemap 与 `llms.txt` | [SEO / GEO](references/seo.md) |
| 模板与 SDK | 使用 `@klozon/sdk`、框架适配器和 Manifest 开发模板 | [模板 SDK](references/template-sdk.md) |
| 发布运维 | 迁移数据库、验证构建、配置服务、存储与 Redis | [发布运维](references/release.md) |

## 快速开始

### 1. 安装 `klz` CLI

确认独立的 `klz` 命令已经安装并加入 `PATH`：

```bash
klz version
```

如果尚未安装：

- **GitHub Releases**：从 `MQEnergy/klozon-releases` 下载对应系统和架构的二进制文件，放到 `/usr/local/bin/klz` 或其他 `PATH` 目录，并通过 `chmod +x` 赋予执行权限。
- **后续升级**：已安装任意版本后，运行 `klz upgrade`。

### 2. 安装 Klozon Skills

```bash
# 使用 skills CLI 安装到当前项目或全局
npx skills add MQEnergy/klozon-skills
```

也可以克隆仓库，将仓库根目录（包含 `SKILL.md` 的目录）复制到客户端的 Skill 目录：

```text
~/.agents/skills/klozon/       # 全局安装
.agents/skills/klozon/         # 当前项目安装
```

安装目录必须保留 `SKILL.md`、`agents/` 和 `references/`。本地仓库目录可以使用任意合法名称，不影响 Skill 的发现、任务路由或回复语言。

### 3. 让 Agent 开始建站

打开一个空目录，按顺序发送以下请求。也可以使用其他语言表达同样的需求。

```bash
mkdir my-site
cd my-site
```

**初始化站点与数据库**

> 请使用 `klozon` Skill，在当前目录初始化一个独立站点，使用 `corporate-showcase` 预设，站点标识为 `my-site`。完成管理员引导、数据库迁移和默认 Agent 注册，然后告诉我如何启动本地预览。

**调整 Schema 与前端类型（可选）**

> 按 `klozon` Skill 的规范，在 `schemas/product.yaml` 中增加 `leadTime` 字段，并导出最新的 TypeScript 类型。

**为无终端客户端启用 MCP**

> 请使用 `klozon` Skill 注册一个 `publisher` 角色的 `mcp-editor` Agent 并签发 Token，生成可直接用于 Cursor 或 Claude Desktop 的 MCP JSON 配置，并验证 `klz mcp serve` 握手。

## 使用示例

不需要记住具体的 `klz` 命令。描述你想要的结果，Skill 会自动选择相应的操作指南。

**创建并审核产品草稿**

> 使用 Klozon MCP 查看 `product` 模型字段并创建产品草稿。先展示 Dry-run 预览和 `confirm_token`，等我确认后再提交发布。

**导入现有数据库 Schema**

> 使用 Dry-run 将 `dump.sql` 导入为 Klozon Schema。在修改任何文件之前，先解释字段映射和 advisories。

**分析跨表数据**

> 创建一个命名 SQL 视图，按产品和月份汇总已支付订单。验证视图并展示首批结果。

**提升搜索可见性**

> 检查站点的 SEO 和 GEO 配置，针对元数据、JSON-LD、Sitemap 和 `llms.txt` 给出改进建议。

**准备发布**

> 检查数据库迁移、模板构建、服务配置和媒体存储设置，列出部署前需要解决的阻塞项。

## 仓库结构

仓库根目录就是完整的 Klozon Skill，不包含 `skills/klozon/` 中间目录：

```text
klozon-skills/
├── SKILL.md                  # Skill 入口、任务路由、语言规则与全局约束
├── agents/
│   └── openai.yaml           # Agent 客户端元数据
└── references/               # 按需加载的任务操作指南
    ├── quickstart.md
    ├── site-schema.md
    ├── governance.md
    ├── content-write.md
    ├── publishing.md
    ├── landing.md
    ├── mcp.md
    ├── views.md
    ├── analytics.md
    ├── orders.md
    ├── audit.md
    ├── support-api.md
    ├── ai-retrieval.md
    ├── seo.md
    ├── template-sdk.md
    └── release.md
```

完整的任务路由与操作规则请参阅 [SKILL.md](SKILL.md)。

## 安全说明

- 高风险写入先使用 `--dry-run` 预览，确认 Diff 后再执行。
- 为每个 Agent 分配独立的最小权限 Token，不要共享高权限凭证。
- 使用 MCP Tool 写入时，保留显式人工确认。

## 许可证

基于 [Apache License 2.0](LICENSE) 开源。
