# 站点与 Schema 命令集

命令从独立站点工作区根目录运行，直接调用 `PATH` 中的独立 `klz` 命令；带凭证的 CLI 调用使用 `--format json`。

## 初始化

新站点目录首次使用先执行 `klz init --format json` 释放默认脚手架（若已初始化可跳过），再按需求选择 `corporate-showcase`、`commerce-store` 或 `member-portal`，不要仅为获得额外功能选择更高权限配方。

```bash
klz db migrate --format json
klz site init --site <site> --preset <preset> --brand "<brand>" --title "<title>" --with-default-agents --format json
```

检查生成的 `site_config`，核对 `siteType`、`capabilities`、导航及默认 Agent。`--force` 会覆盖既有 `site_config`，仅在明确要求重置时使用。

## 能力升级

```bash
klz site enable-capability --site <site> --feature auth,commerce --format json
```

只声明用户需要的 `auth`、`commerce` 等能力。执行后核对：菜单按 `id` 仅追加缺失项，角色权限取并集，已有页面保持不变，仅注册缺失 Agent。

## Schema 与类型

```bash
klz init --dir <site-dir> --format json
klz db migrate --format json
klz schema import --sql <dump.sql> --out <site-dir>/schemas --strip-prefix <prefix_> --dry-run --format json
klz schema show --type <entity_type> --format json
klz schema export --ts --module @klozon/sdk --out <web>/src/klozon-types.ts --format json
```

从既有 SQL DDL 导入 Schema 时，先用 `--dry-run` 检查字段映射与 `advisories` 输出。原生 `include` 仅支持按 `contents.id` 单层正向关联，原生 `stats` 仅支持单表白名单字段的 `count`/`sum`/`avg`；若导入提示存在多对多中间表（`junction_table`）、强状态业务表（`track_b_candidate`）、多层嵌套/反向 1:N 关联或复杂聚合，必须按提示改用 `views/*.sql` 并通过 `klz view run <name>` 执行（详见 [views.md](views.md)）。

新增字段应包含正确的 `type`、约束和查询能力标记；媒体字段设置 `media: true` 并保存相对路径 Key。修改 Schema 后同步导出类型到前端工程，并在前端目录执行对应 `typecheck` 与 `build` 验收。

## 本地调试与交付收尾

交付部署配置时按目标环境参照 [release.md](release.md) 生成。
