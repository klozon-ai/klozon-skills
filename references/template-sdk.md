# 模板与 SDK 命令集

## 取数与能力

核心包提供 `list`、`get`、`singleton`、`search`、`intake` 及 `buildJsonLd`、`buildSitemapXml`、`buildLlmsTxt`。复用这些接口，不在适配包复制取数逻辑。

```http
GET /api/v1/singletons/site_config?site=<site>
GET /api/v1/contents/<type>?site=<site>&fields=@card&page=1&pageSize=20
GET /api/v1/contents/<type>/<slug>?site=<site>&fields=@detail
```

未内置的命名视图或交易路由可通过标准 `fetch` 调用。检查项目中已安装的 `@klozon/sdk` 及对应框架适配包（`@klozon/astro` / `@klozon/next` / `@klozon/nuxt` / `@klozon/svelte`）类型定义，不依据旧清单假定缺失。

## Manifest 与验收

模板根目录维护 `template.manifest.json`，声明依赖的内容类型、单例属性和字段类型。

```bash
klz template check --manifest ./template.manifest.json --format json
```

在模板所属 workspace 运行其实际 `typecheck`、`test`、`build` 脚本；先读 `package.json`，不要假设所有模板使用同一包名。

## 本地服务

```bash
klz serve --host 127.0.0.1 --port 8080
```

前端通过环境变量配置 API 地址和站点键；以目标模板已有变量名为准。验证禁用功能不会显示对应 UI，且服务端受保护路由返回 `403 FEATURE_DISABLED`。
