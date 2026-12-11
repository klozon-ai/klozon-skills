# Klozon Skills

Klozon 官方 AI Agent 技能包，适用于 **Claude Code、Cursor、Antigravity、Codex** 等支持 Agent Skills 的客户端。安装本 Skill 后，AI 即可在**任意空目录或独立站点目录**中，直接调用全局 `klz` 命令完成建站初始化、Schema 设计、内容管理、MCP 接入与上线部署。

---

## 1. 前置准备：安装 `klz` CLI

确保本机终端已安装独立的 `klz` 命令并加入 `PATH`：

```bash
# 检查是否已安装
klz version
```

如果尚未安装，可通过以下任一方式安装：
- **GitHub Releases**：前往 `MQEnergy/klozon-releases` 下载对应系统/架构的 `klz` 二进制，放到 `/usr/local/bin/klz`（或 `PATH` 目录）并赋予执行权限 `chmod +x`。
- **后续在线升级**：已安装任意版本后，直接运行 `klz upgrade`。

---

## 2. 安装 Klozon Skills

```bash
# 使用 skills CLI 一键安装到当前项目或全局
npx skills add MQEnergy/klozon-skills
```

或者手动克隆并将 `skills/klozon` 复制到你的工具技能目录（如 `~/.agents/skills/klozon` 或 `.agents/skills/klozon`）。

---

## 3. 新手从零开始：直接这样问 AI

安装完成后，打开任意空目录（例如 `mkdir my-site && cd my-site`），直接按顺序把下面几句话发给 AI：

### 第 1 步：初始化站点与数据库
> “请使用 `klozon` skill，帮我在当前目录初始化一个独立站点（类型选 `corporate-showcase`，站点标识 `my-site`），完成引导凭证、数据库迁移和默认 Agent 注册，并告诉我怎么本地启动预览。”

### 第 2 步：按业务调整 Schema 与前端模板（可选）
> “按 `klozon` skill 的规范，帮我在 `schemas/product.yaml` 增加一个 `leadTime` 字段，并导出最新 TypeScript 类型。”

### 第 3 步：开通 MCP 服务（给无终端客户端使用）
> “请使用 `klozon` skill，帮我注册一个 `publisher` 角色的 `mcp-editor` Agent 并签发 Token，生成可直接粘贴到 Cursor / Claude Desktop 的 MCP JSON 配置，并验证 `klz mcp serve` 握手正常。”

### 第 4 步：日常内容与落地页运营
配好 MCP 后，在 AI 客户端里直接说：
> “用 klozon MCP 帮我查一下 `product` 模型字段，并创建一个产品草稿；先 dry-run 预览给我看 `confirm_token`，我确认后再提交发布。”

---

## 4. 技能目录结构

```text
skills/klozon/
├── SKILL.md                  # 统一入口与按需路由表
├── agents/openai.yaml        # 元数据配置
└── references/
    ├── quickstart.md         # 独立工作区安装与从零引导
    ├── site-schema.md        # 站点初始化、能力升级、Schema 与 TS 导出
    ├── governance.md         # RBAC、Agent 生命周期与 Token 治理
    ├── content-write.md      # 内容录入、清洗、校验与媒体上传
    ├── publishing.md         # 草稿审核与受控发布
    ├── landing.md            # page 契约落地页与结构化区块
    ├── mcp.md                # klz mcp serve 配置、Tool 白名单与两阶段确认
    ├── views.md              # 命名 SQL 视图开发与验证
    ├── analytics.md          # stats 聚合统计与跨表趋势分析
    ├── orders.md             # 电商订单核对与履约
    ├── audit.md              # 财务与审计日志只读对账
    ├── support-api.md        # AI 客服检索与线索表单
    ├── seo.md                # SEO / GEO / JSON-LD / Sitemap / llms.txt
    ├── template-sdk.md       # @klozon/sdk 与多框架模板开发
    └── release.md            # 数据库迁移、服务启动、缓存与媒体配置
```
