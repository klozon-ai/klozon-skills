# AI 检索：上下文接口与向量索引

## 上下文接口

```http
POST /api/v1/ai/context?site=<site>
Content-Type: application/json

{"query":"<用户问题>","types":["product","faq"],"limit":5,"maxChars":4000}
```

- 需要站点 `site_config.capabilities.aiSupport = true`，否则返回 `403 FEATURE_DISABLED`；`site` 以请求体为准，缺省取查询参数，再缺省为 `default`。
- 仅检索 `status = published` 且未软删除的内容；`types` 必须是已注册类型，否则 `400 INVALID_QUERY`。`limit` 上限 20（默认 5），`maxChars` 上限 16000（默认 4000）。
- 响应 `data`：`query`、`contextText`（带 `[n]` 编号的上下文块）、`sources[]`（`type/slug/title/snippet/publishedAt`）、`meta{mode,totalCandidates,truncated}`。响应不缓存（`Cache-Control: no-store`）。
- `meta.mode`：
  - `fts`：数据库全文检索（未配置向量、该 site/model 无向量、或查询向量化失败时的降级结果，不会返回 5xx）。
  - `hybrid`：FTS 与向量余弦相似度经 RRF 融合；可召回无关键词重叠的语义相关内容。
- 回答时只引用 `sources` 中的内容；调用方无需区分模式，也无需处理降级。

## 启用向量索引（可选）

向量索引默认关闭。设置以下环境变量后，`klz serve`、`klz events dispatch` 与 `klz ai reindex` 才会启用（需 OpenAI 兼容的 `/v1/embeddings` 服务）：

| 变量 | 说明 |
|------|------|
| `KLZ_EMBEDDING_ENDPOINT` | embeddings 接口完整 URL（必填） |
| `KLZ_EMBEDDING_MODEL` | 模型名（必填） |
| `KLZ_EMBEDDING_API_KEY` | 可选，作为 `Bearer` 凭证 |
| `KLZ_EMBEDDING_DIMENSIONS` | 可选，请求的向量维度 |
| `KLZ_EMBEDDING_TIMEOUT` | 可选，如 `10s`（默认 10s） |

任一必填项缺失即为 FTS 模式，无额外开销。

## 回填与重建

```bash
klz ai reindex --site <site> [--type <type>] [--force] --format json
```

- 权限 `content:publish`（`publisher` / `admin` 可用，`reader` / `drafter` 被拒绝并记入审计）。
- 输出 `indexed` / `skipped` / `failed` 计数；`content_hash` 与 model 均未变化的记录跳过，`--force` 强制重新 embedding。
- 未配置 embedding 时命令报配置错误并非零退出。
- 首次启用向量或更换 `KLZ_EMBEDDING_MODEL` 后必须执行一次（检索只使用当前 model 的向量）。

## 自动同步

内容的 `created` / `updated` / `status_changed` 事件经 `events_outbox` 异步更新向量：发布内容会生成或更新向量；改为 `draft` / `archived` 或软删除会清除向量。服务商超时或非 2xx 时事件按指数退避重试，不影响其他事件。可手动推进并观察：

```bash
klz events list --pending --format json
klz events dispatch --once --format json
```

高危提示：`reindex --force` 会对全部已发布内容调用付费 embedding 接口，先用不带 `--force` 的结果评估规模。
