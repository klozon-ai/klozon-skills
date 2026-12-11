# SEO / GEO 命令集

## 内容与配置

```bash
klz schema show --type <type> --format json
klz schema show --type site_config --format json
klz content get --site <site> --type site_config --slug site-config --format json
klz content update --site <site> --type <type> --slug <slug> --file ./seo-patch.json --dry-run --format json
klz content update --site <site> --type <type> --slug <slug> --file ./seo-patch.json --format json
```

核对默认与页面级标题、摘要、描述、canonical 所需 slug 及媒体 Key。发布由 publisher 执行。

## 模板输出

复用 `@klozon/sdk` 的 `buildJsonLd`、`buildSitemapXml`、`buildLlmsTxt`；先阅读已安装 `@klozon/sdk` 的类型签名与当前模板用法，不臆造参数。

```bash
klz template check --manifest ./template.manifest.json --format json
```

在生成页面检查唯一标题和描述、语义化正文、有效 JSON-LD、正确绝对 URL，以及 Sitemap 和 `llms.txt` 不含草稿、归档或私有数据。
