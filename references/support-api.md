# 检索与 Intake 命令集

## 前置发现

```bash
klz schema show --type <lead_type> --format json
```

```http
GET /api/v1/singletons/site_config?site=<site>
GET /api/v1/search?site=<site>&q=<keyword>&types=product,faq,page&page=1&pageSize=20
GET /api/v1/contents/<type>/<slug>?site=<site>&fields=@detail
```

`types` 仅传实际注册的类型。`/api/v1/search` 基于 SQLite FTS5（`contents_fts`）按 `bm25` 相关度排序，仅检索已发布且未软删除的内容并自动转义特殊查询字符。`leadForm` 未开启时停止线索提交并说明该功能未启用。

知识库问答的上下文接口 `POST /api/v1/ai/context`（含向量混合检索与降级）见 [ai-retrieval.md](ai-retrieval.md)。

## 校验与提交

```bash
klz content validate --type <lead_type> --file ./lead.json --format json
```

```bash
curl --fail-with-body -X POST 'http://<host>/api/v1/intake/<lead_type>?site=<site>' \
  -H 'Content-Type: application/json' \
  --data-binary @./lead.json
```

请求体是符合线索 Schema 的扁平 JSON 对象。服务端忽略客户端提供的状态和发布时间，保存为 `pending`；slug 可留空由系统生成。确认 `ok: true` 后只记录必要的线索标识，不在公共日志保存完整个人信息。

遇到 `VALIDATION_ERROR`，按实际字段错误修正；遇到 `403 FEATURE_DISABLED` 或 `404 NOT_FOUND`，停止提交并检查能力和类型配置。
