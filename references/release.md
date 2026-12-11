# 发布命令集

## 迁移与构建

```bash
klz db migrate --format json
klz template check --manifest ./template.manifest.json --format json
```

迁移与契约校验通过后，再按当前站点前端 `package.json` 中的脚本运行 `typecheck`、测试与 `build`。

## 服务与冒烟检查

```bash
klz serve --host 127.0.0.1 --port 8080
```

服务启动后，用实际站点与内容执行请求：

```bash
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/singletons/site_config?site=<site>'
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/search?site=<site>&q=<keyword>&types=product,page'
curl --fail-with-body 'http://127.0.0.1:8080/api/v1/orders/status?site=<site>'
```

关闭 `commerce` 的站点，最后一个请求应返回 HTTP 403 和 `FEATURE_DISABLED`；开启时应返回正常能力状态。对 `auth` 使用 `/api/v1/auth/status?site=<site>` 做同类检查。当前没有独立 `/health` 路由，不把能力状态接口描述成通用健康检查。

生产发布还需要按目标平台配置生产 API 地址、会话密钥、备份与回滚；这些外部变更须基于用户指定平台与授权执行。

启用生产契约锁定时，统一通过 `--production` 或 `KLZ_PRODUCTION=1` 启动；该模式固定从工作区 `schemas/`、`views/` 加载契约，忽略 `--schema-dir`、`--views-dir` 及 `KLZ_SCHEMA_DIR`、`KLZ_VIEWS_DIR` 覆盖，并拒绝目录/文件对同组或其他用户可写、符号链接及 `klz init`。部署前应确保契约文件归属可信账号且权限收敛（通常目录 `0755`、文件 `0644`），并确保父目录本身不允许非可信用户替换。此保护不防御拥有数据库写权限、数据库凭据或主机 root 权限的主体；这些仍属于部署隔离责任。

## 多站点与隔离工作区

- **指定站点目录启动**：当多个站点并存或数据库/契约不在默认路径时，显式传入 `--db` 与 `--schema-dir`：
  ```bash
  klz --db /path/to/<site>.db --schema-dir /path/to/schemas/<site> serve --host 127.0.0.1 --port 8080
  ```
- **反向代理与进程托管**：生产环境可通过 `systemd`、`pm2` 或 `docker` 托管 `klz serve`，前置 Nginx/Caddy 反向代理；严禁将 `*.db`、`data/` 或 `schemas/` 暴露在静态站点根目录下。

## Outbox 事件分发与 Webhook

`klz serve` 启动后会在后台自动轮询 `events_outbox`（默认 2s 间隔），触发查询缓存失效（默认内存或 Redis/Valkey 分布式缓存，`content.*` / `site.*`）与 Webhook 投递，并在收到 `SIGINT`/`SIGTERM` 时等待当前批次完成后再关闭数据库。

## 媒体存储与分布式缓存配置

`klz serve` 默认使用进程内缓存与本地磁盘媒体存储（`./media`，挂载 `GET /media/{key...}`），可按需通过 Flag 或环境变量切换：

- **分布式缓存（Redis / Valkey）**：传入 `--cache-redis-url redis://host:6379/0`（或 `KLZ_CACHE_REDIS_URL`），支持多实例共享缓存与按 `site:type` tag 使用 `UNLINK` 批量失效。
- **媒体存储后端与 WebP**：
  - 本地模式（默认）：`--media-storage=local`、`--media-dir=./media`、`--media-webp=true|false`（CGO-free 纯 Go WebP 转码默认开关）、`--media-max-upload-mb=10`。
  - S3/R2 兼容模式：`--media-storage=s3` 配合 `--media-s3-endpoint`、`--media-s3-region`、`--media-s3-bucket`、`--media-s3-access-key`、`--media-s3-secret-key`（私有部署如 MinIO 可加 `--media-s3-path-style`）。

人工巡检或单次手动分发（需 `system:admin` 权限）：

```bash
klz events list --pending --format json
klz events dispatch --once --format json
```

Webhook 订阅配置在目标站点 `site_config.payload.webhooks` 数组中声明（`event_type`、`url`、`secret`）。投递使用 5s 超时 `POST`，请求头包含 `X-Klz-Event`、`X-Klz-Delivery` 与 `X-Klz-Signature: sha256=<hex>`（raw body 的 HMAC-SHA256）；非 2xx 或超时会记录 `last_error` 并按指数退避重试，不阻塞队列中后续事件。
