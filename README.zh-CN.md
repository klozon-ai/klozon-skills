# Klozon Skills

```text
  _  __ _     ______
| |/ /| |   |__  /
| ' / | |      / /
| . \ | |___  / /__
|_|\_\|_____|/_____|
```

**面向 Klozon 的 AI Agent 技能：以 Schema 为契约、以治理为内核，让网站、App、小程序和 AI 客户端复用同一套后端服务。**

[English](README.md) | **简体中文**

Klozon 官方 AI Agent 技能包，适用于 **Claude Code、Cursor、Antigravity、Codex** 等支持 Agent Skills 的客户端。Klozon 将服务契约和治理能力收敛在统一后端，让不同客户端复用同一站点数据与 API。安装后，AI Agent 可以通过全局 `klz` 命令完成站点初始化、Schema 设计、内容管理、客户端接入、MCP 集成与运营运维。

Skill 指令使用英文编写，以保证跨客户端行为一致。Agent 会按你最近一次请求使用的语言回复；除非你要求翻译或本地化，已有内容会保留原语言。

## 为什么选择 Klozon Skills？

- **统一入口**：从 `klozon` 开始，仅加载当前任务所需的操作指南。
- **统一后端，多种客户端**：网站、App、小程序和 AI 客户端可复用同一套受治理的服务契约。
- **覆盖平台全生命周期**：从初始化、Schema 设计到客户端接入、内容发布与运营。
- **更安全的操作**：采用最小权限 Token、Dry-run 预览和高风险写入显式确认。
- **灵活的接入方式**：支持终端 Agent，也可以通过 MCP 接入其他 AI 客户端。

## 能力总览

| 能力 | Agent 可以帮你做什么 | 操作指南 |
| --- | --- | --- |
| 新建站点（快速路径） | 从实时 Starter 选型、批量内容写入到一次性验证，端到端快速建站 | [新建站点](skills/klozon-fullstack/references/new-site.md) |
| 修改已有站点 | 按最低成本层级修改文案、样式、版块或字段，避免扫描大型模板源码 | [修改站点](skills/klozon-fullstack/references/edit-site.md) |
| 快速开始 | 安装 `klz`、使用自定义/离线 Starter 源以及本地 `klz dev` / `build` / `preview` | [快速开始](skills/klozon-fullstack/references/quickstart.md) |
| 站点架构 | 初始化站点、安全升级 Starter、启用能力、导入 SQL Schema、导出 TypeScript 类型 | [站点与 Schema](skills/klozon-fullstack/references/site-schema.md) |
| 客户端接入 | 让网站、App、小程序及其他 HTTP 客户端复用 Klozon 服务契约 | [客户端接入](skills/klozon-fullstack/references/client-integration.md) |
| Agent 治理 | 注册 Agent、配置 RBAC、同步权限、管理 Token，并用 `klz role` 维护岗位角色 | [Agent 治理](skills/klozon-orchestrator/references/governance.md) |
| Agent 团队角色 | 使用 `orchestrator` / `developer` 角色，通过独立租约并行派发任务、验收汇合结果并单独重试失败分支 | [Agent 团队角色](skills/klozon-orchestrator/references/agent-team-roles.md) |
| 内容创作 | 校验、创建、局部更新和批量导入内容，上传媒体 | [内容创作](skills/klozon-growth/references/content-write.md) |
| 内容发布 | 审核草稿，安全地发布、归档或批量更新内容 | [内容发布](skills/klozon-growth/references/publishing.md) |
| 落地页 | 构建结构化营销页面、内容区块与转化 CTA | [落地页](skills/klozon-fullstack/references/landing.md) |
| 官方业务模块 | 使用分析、SEO、CRM、CMO、主动拓客、转化与收入模块 | [官方业务模块](skills/klozon-growth/references/business-modules.md) |
| 多站点治理 | 分站诊断、分组变更预览、隔离执行与部分失败恢复 | [多站点治理](skills/klozon-orchestrator/references/fleet.md) |
| MCP 集成 | 配置 Cursor 或 Claude Desktop、Tool 白名单与两阶段写入 | [MCP 集成](skills/klozon-orchestrator/references/mcp.md) |
| 命名 SQL 视图 | 创建并运行可复用视图，处理 JOIN 和复杂聚合 | [命名视图](skills/klozon-fullstack/references/views.md) |
| 数据分析 | 聚合统计数据，分析业务表现与转化 | [数据分析](skills/klozon-growth/references/analytics.md) |
| 可编辑模块 | 搜索目录、检查契约、适配源码并分发测试过的归档 | [模块指南](skills/klozon-fullstack/references/modules.md) |
| 持续运营 | [编写契约](skills/klozon-fullstack/references/automation.md)、[认领任务](skills/klozon-growth/references/automation.md)、检查用量与恢复执行 | [调度与审批](skills/klozon-orchestrator/references/automation.md) |
| 跨域业务工作流 | 协同内容、AI 客服、线索、客户端交付、治理与效果衡量 | [平台工作流](skills/klozon-fullstack/references/platform-workflows.md) |
| 接入微信支付、支付宝 | 网站扫码、小程序支付、App 支付、渠道预检及回调验证 | [支付接入](skills/klozon-fullstack/references/payments.md) |
| 商城订单 | 库存、履约、全额和部分退款、旧站识别 | [订单管理](skills/klozon-growth/references/orders.md) |
| 财务审计 | 以只读方式核对订单、支付与审计日志 | [财务审计](skills/klozon-growth/references/audit.md) |
| 客服与线索 | 基于知识库回答问题，通过 `intake` 提交线索 | [客服 API](skills/klozon-growth/references/support-api.md) |
| AI 检索 | 获取 AI 上下文、配置混合检索、重建向量索引 | [AI 检索](skills/klozon-growth/references/ai-retrieval.md) |
| SEO / GEO | 管理元数据、JSON-LD、Sitemap 与 `llms.txt` | [SEO / GEO](skills/klozon-growth/references/seo.md) |
| 模板与 SDK | 使用 `@klozon-ai/core`、框架适配器和 Manifest 开发模板 | [模板 SDK](skills/klozon-fullstack/references/template-sdk.md) |
| 发布运维 | 迁移数据库、验证构建、配置服务、存储与 Redis | [发布运维](skills/klozon-fullstack/references/release.md) |
| 声明式业务路由 | 用 `routes/*.yaml` + `sql/*.sql` 声明业务接口、校验并调用 `/api/v1/ext/{id}` | [声明式路由](skills/klozon-fullstack/references/declarative-routes.md) |
| 数据库结构变更 | 执行站点本地迁移、应用 `db:migrate` 权限分档、保护引擎表、管控生产 DDL | [数据库权限](skills/klozon-fullstack/references/db-permissions.md) |

## 快速开始

### 1. 安装 `klz` CLI

确认独立的 `klz` 命令已经安装并加入 `PATH`：

```bash
klz version
```

如果尚未安装：

- **GitHub Releases**：从 [`klozon-ai/klozon-releases`](https://github.com/klozon-ai/klozon-releases) 下载对应系统和架构的二进制文件，放到 `/usr/local/bin/klz` 或其他 `PATH` 目录，并通过 `chmod +x` 赋予执行权限。
- **后续升级**：已安装任意版本后，运行 `klz upgrade`。

### 2. 安装 Klozon Skills

```bash
# 查看仓库内所有可安装的 Skill
npx skills add klozon-ai/klozon-skills --list

# 一键安装全部 Skill（klozon / klozon-fullstack / klozon-growth / klozon-orchestrator）
npx skills add klozon-ai/klozon-skills --all

# 或按角色单独安装
npx skills add klozon-ai/klozon-skills --skill klozon-growth
```

也可以克隆仓库，将 `skills/` 下对应的角色目录复制到客户端的 Skill 目录：

```text
~/.agents/skills/klozon-fullstack/       # 全局安装（按角色）
.agents/skills/klozon-growth/         # 当前项目安装（按角色）
```

每个安装的角色目录内须保留各自的 `SKILL.md`、`agents/` 和 `references/`。

### 3. 让 Agent 开始建站

打开一个空的站点项目目录（或工作区父目录），按顺序发送以下请求。也可以使用其他语言表达同样的需求。当前目录为空时，直接在当前目录 `.` 初始化；在父目录时，仅创建一层 `./my-site` 项目目录。

```bash
mkdir my-site
cd my-site
```

**初始化站点与数据库**

> 请使用 `klozon` Skill，在当前空目录通过 `klz new my-site --dir . --format json` 创建独立站点。使用官方已发布的默认模板，说明实际获取的版本，并用 `klz dev` 验证页面。不要输出凭据。

需要基础或空白模板时，分别加上 `--starter base` 或 `--starter blank`。这些命令只能获取已发布的版本。若所需改动尚未发布，先说明限制，再确认是否调整方案。

前端、SSR、构建和打包脚本严禁直连数据库，只读查询也不例外。必须通过官方 SDK 或 `klz serve` 提供的公开契约读取站点数据，并核对 API 与页面中的实际业务内容。

如需仅中文的企业官网和本地示例，先核对 `features.singleLocale=1`、`features.industryExamples=1` 以及模板支持的语言，再按[组合建站验收](skills/klozon-fullstack/references/site-acceptance.md)执行。所有媒体角色单独检查 `features.mediaPermissions=1`。仅上传角色只授予 `media:upload`，不附加清单或删除权限。

**调整 Schema 与前端类型（可选）**

> 按 `klozon` Skill 的规范，在 `schemas/product.yaml` 中增加 `leadTime` 字段，并导出最新的 TypeScript 类型。

**为无终端客户端启用 MCP**

> 请使用 `klozon` Skill 注册一个 `publisher` 角色的 `mcp-editor` Agent 并签发 Token，生成可直接用于 Cursor 或 Claude Desktop 的 MCP JSON 配置，并验证 `klz mcp serve` 握手。

### 可选的 AI 客服

`aiSupport: true` 启用客服能力。后端默认不加载 Ollama，也不会自动选择模型。建站后运行 `klz doctor --format json` 查看提示。本地在站点根目录的 `.env` 配置文本模型 `KLZ_LLM_ENDPOINT`、`KLZ_LLM_MODEL`，托管模型还需要 `KLZ_LLM_API_KEY`。向量模型 `KLZ_EMBEDDING_*` 可选，留空时使用全文检索。生产执行 `klz serve -e prod` 时单独配置 `.env.prod.local`。修改后重启服务。详见 [客服配置与验证](skills/klozon-fullstack/references/ai-support.md)。

站点专属的推荐规则、提示词、询盘分级和渠道校验放在 modules。工作流通过 `support.actions` 显式开放入口并声明执行身份和字段映射。品牌读取 site_config，引用链接按需归入 klozon.yaml 的 knowledge.sources。详见[站点客服扩展](skills/klozon-fullstack/references/ai-support.md#site-actions-through-workflows)。

### 站点知识库

知识库按需启用。使用时在 `klozon.yaml` 的 `knowledge.sources` 中声明来源，不创建额外的根目录清单。运行 `klz knowledge sync --dry-run` 审阅差异，确认后后台异步向量化。用 `klz knowledge status` 核实就绪状态。静态构建不会自动发布内容。使用 [知识导入流程](skills/klozon-growth/references/knowledge.md) 将经审核的 Markdown、TXT 或 JSON 文档切分入库。搜索、AI 上下文和客服共用混合检索。基础问答无需 Agent 或工作流凭证，业务操作独立鉴权。批量发布或归档前须预览并取得确认。

## AI 角色与使用示例

你可以把同一个 Klozon Skill 当作不同业务角色的 AI 助手。不需要记住 `klz` 命令：选择一个场景，替换示例中的名称，说明你想要的结果即可。

| 你的角色 | AI 可以做什么 | 典型产出 |
| --- | --- | --- |
| 网站创建者 | 从空目录创建企业站、商城或会员站点 | 站点配置、数据库、初始内容结构和本地预览 |
| 开发者 | 设计 Schema、开发模板、接入前端数据、验证发布 | Schema 文件、TypeScript 类型、前端组件和构建检查 |
| 客户端集成者 | 将网站、App、小程序接入同一套 Klozon API 契约 | 客户端 API 集成方案，不重复建设后端规则 |
| 内容运营 | 创建和更新产品、文章、页面、媒体与发布流程 | 可审核的草稿、落地页和受控发布 |
| SEO / 增长运营 | 提升搜索可见性、AI 检索和活动转化 | 元数据、JSON-LD、Sitemap、`llms.txt` 和活动页面 |
| 销售与拓客 | 整理产品及 FAQ 知识、制作获客页面、接入线索收集 | 可检索知识、线索表单和待跟进线索 |
| 数据分析 | 查询业务数据、构建可复用的跨表报表 | 统计汇总、命名 SQL 视图和异常报告 |
| 站点管理员 | 配置 Agent 权限、MCP 接入、服务与部署 | 最小权限 Token、客户端配置、审计与发布检查 |

这些是 **使用场景中的角色**，不是固定的用户身份。一个人可以使用全部能力；但每个 AI Agent 都应拥有独立、最小权限的 Klozon Token。

### 从零创建网站

适用于目前只有一个空目录和一个业务想法的情况。

> 我经营一家工业设备公司。请使用 `klozon` Skill，在当前目录创建企业网站，站点标识为 `acme-industrial`。我需要产品列表、公司新闻、关于我们和联系表单。请选择合适的预设，初始化数据库和默认 Agent，并创建所需 Schema。修改前先说明计划，然后配置本地预览，最后汇总管理员登录方式和后续步骤。

**预期结果：** 一个可以运行的站点工作区，包含产品、新闻、页面和联系相关的数据结构，以及清晰的预览和管理说明。

### 开发者：开发产品详情页

适用于站点结构已经存在，需要进行前端或 Schema 开发的情况。

> 请在产品 Schema 中添加 `leadTime`、`warrantyMonths` 和 `gallery` 媒体字段，导出最新的 TypeScript 类型，并修改现有前端模板以展示产品详情页，同时加入产品 JSON-LD。运行模板的 typecheck 和 build。不要修改无关内容，也不要发布任何内容。

**预期结果：** 更新后的 Schema 和类型、可用的产品详情模板，以及可供审核的验证结果。

### App / 小程序：复用 Klozon 服务

适用于让 App 或小程序与网站共用站点内容和业务契约的场景。

> 请基于现有 Klozon 服务契约，为我们的小程序接入产品目录和线索表单。先检查站点 Schema 与 capabilities，使用已文档化的 HTTP API；不要把高权限 Token 放进客户端，也不要猜测认证或业务路由。先给出调用方案和测试计划，不要修改后端，也不要提交真实个人信息。

**预期结果：** 基于同一套受治理站点服务的客户端接入方案，并明确公开读取、受保护操作和线索提交的边界。

### 内容运营：准备新品发布

适用于需要人工审核的重复性内容工作。

> 请根据 `launch-brief.md` 中的产品资料，创建一个产品草稿和三篇相关 FAQ 草稿。按照当前 Schema 检查所有字段，上传所需媒体，所有内容保持草稿状态。向我展示校验结果和变更摘要，在我明确批准前不要发布。

**预期结果：** 通过校验、可供审核的内容草稿，包含媒体引用，不会发生未经批准的发布。

### 增长运营：制作活动页面并优化 SEO

适用于需要完成具体营销活动，而不只是做技术审计的情况。

> 请为春季工业设备活动制作一个落地页，目标客户是工厂采购负责人。只能使用 `campaign-brief.md` 中有依据的宣传信息和价格。添加明确的咨询 CTA、活动元数据和适当的结构化数据，检查 Sitemap 和 `llms.txt`，然后校验页面并展示草稿预览，暂时不要发布。

**预期结果：** 包含明确 CTA 方案、搜索元数据和校验结果的活动落地页草稿。

### 销售拓客：收集并筛选销售线索

适用于将现有站点内容转化为获客流程的情况。

> 请查看已发布的产品和 FAQ，为需要设备选型帮助的客户制作咨询页面。表单包含公司、联系方式、设备需求、预算范围和预计采购时间。检查线索类型及 `leadForm` 能力是否已配置，使用测试数据验证一次提交，并说明团队在哪里查看待跟进线索。不要使用或提交真实个人信息。

**预期结果：** 一套获客流程，包含经过校验的 Schema、可用的线索提交配置和清晰的线索查看步骤。

### 电商开发 · 微信支付与支付宝

> 在现有 Klozon 项目接入网站扫码、微信小程序和支付宝 App 支付。先核对 CLI、模板和 commerce 版本，列出各端要配置的变量名。只做预检，不输出密钥、不改生产、不发起交易。

**预期结果**　AI 识别新旧交易架构，按端检查服务端适配器、登录授权、客户端 SDK、路由、回调和库存。列出待确认操作与商户联调事项。[中文接入指南](https://klozon.pages.dev/docs/payments)

### 数据分析：按产品统计销售情况

适用于单表统计无法满足需求的情况。

> 请生成一份只读报表，按产品和月份汇总最近六个月的已支付订单。如果需要跨表聚合，请创建并验证命名 SQL 视图。展示汇总数据，指出异常变化，不要修改订单、支付或客户记录。

**预期结果：** 可复用的报表或命名视图，包含聚合结果和值得关注的趋势。

### 管理员：安全接入 AI 客户端

适用于 AI 客户端需要访问站点，但不应拥有完整管理员权限的情况。

> 请为 `acme-industrial` 站点创建名为 `content-mcp` 的 Agent，仅允许访问产品、FAQ 和页面内容，只授予创建草稿所需权限，并签发具有适当有效期的 Token。生成 Cursor MCP 配置并验证连接，同时说明如何吊销 Token。不要在文档或日志中暴露 Token。

**预期结果：** 一个权限受限的 AI 集成，仅可访问指定站点和内容，MCP 连接经过验证，并提供凭证吊销方法。

## 仓库结构

所有 Skill 均位于 `skills/` 目录下（仓库根目录不放 `SKILL.md`，以便 `npx skills add` 识别为标准多 Skill 仓库）：

```text
klozon-skills/
└── skills/
    ├── klozon/                       # 轻量角色路由与全局基线
    │   ├── SKILL.md
    │   └── agents/openai.yaml
    ├── klozon-fullstack/                   # 站点初始化、Schema、落地页、模板 SDK、路由、视图、DB 与发版
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   └── references/               # new-site, edit-site, troubleshooting, quickstart, site-schema, landing, template-sdk, client-integration, declarative-routes, views, db-permissions, release, platform-workflows
    ├── klozon-growth/                   # 内容、发布、SEO、拓客线索、订单、分析与财务审计
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   └── references/               # content-write, publishing, seo, ai-retrieval, support-api, orders, analytics, audit
    └── klozon-orchestrator/                  # Agent 团队角色、RBAC 治理、Token 与 MCP 集成
        ├── SKILL.md
        ├── agents/openai.yaml
        └── references/               # governance, agent-team-roles, mcp
```

角色路由与全局基线请参阅 [skills/klozon/SKILL.md](skills/klozon/SKILL.md)。

## 安全说明

- 高风险写入先使用 `--dry-run` 预览，确认 Diff 后再执行。
- 为每个 Agent 分配独立的最小权限 Token，不要共享高权限凭证。
- 使用 MCP Tool 写入时，保留显式人工确认。

## 许可证

基于 [Apache License 2.0](LICENSE) 开源。

## 预检 Skill 与 CLI

在本仓库执行 `python3 scripts/verify-cli.py --klz /path/to/klz`，核对实际可执行文件、提交、操作契约、功能版本及文档中 CLI 路径和参数。可加 `--installed ~/.agents/skills` 比较已安装的 Markdown 文件。检查只读，版本不符合或发现差异时退出非零。命令语法核验不替代真实站点与权限测试。 如已安装独立交易服务，加 `--shop /path/to/klz-shop` 核验其命令示例。

在临时工作区用 `python3 scenarios/lifecycle.py --klz /path/to/klz` 验证建站、首次交付、防误报、契约变化与身份挂起。报告记录调用次数和耗时，不估算模型成本。

可加 `--payment-extension /绝对路径/cli.mjs` 验证已审核的支付扩展。默认只校验扩展命令语法，不执行站点代码。

## 1.3.5 契约

正式用户在 PATH 中安装同版 klz。base、blank、八个行业及团队版统一声明精确版本 1.3.5，SDK 使用独立版本 1.2.1。项目不携带 CLI、私有路径或开发者仓库依赖。先检查 klz version 和 klz doctor，再使用 klz dev。旧版不能识别契约时停止并报告缺少的能力。修订预览不得发布，生产部署须单独确认。

标准工具链为 Node.js 22.14 以上的 22.x 或 24.x、pnpm 10.28.2、klz 1.3.5。使用 npx skills add klozon-ai/klozon-skills --all 安装全部角色。核对实际安装的四份 SKILL.md 和引用文件，缺失角色时停止对应环节。
