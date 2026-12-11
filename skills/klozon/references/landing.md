# 活动页命令集

```bash
klz schema show --type page --format json
klz schema show --type site_config --format json
klz content get --site <site> --type site_config --slug site-config --format json
```

同时读取目标模板对 `page.template`、`sections` 的消费代码；`page` Schema 本身只声明通用 `array`，具体区块结构须与模板一致。

创建或更新页面：

```bash
klz content validate --type page --file ./landing.json --format json
klz content create --site <site> --type page --file ./landing.json --dry-run --format json
klz content create --site <site> --type page --file ./landing.json --format json
klz content update --site <site> --type page --slug <slug> --file ./landing-patch.json --dry-run --format json
klz content update --site <site> --type page --slug <slug> --file ./landing-patch.json --format json
```

检查文案中的价格、库存、活动期限和权益有真实依据。若新增模板区块：

```bash
klz template check --manifest <site-web>/template.manifest.json --format json
```

运行模板自身的类型和构建检查；发布前按 `capabilities` 实测 CTA 目标可用。
