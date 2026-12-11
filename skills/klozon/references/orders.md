# 订单命令与能力边界

## 当前可用 API

以下接口需要 `capabilities.commerce`；订单和购物车接口使用终端用户的 `Authorization: Bearer <session-token>`，不是管理 Agent Token。

```http
GET /api/v1/orders/status?site=<site>
GET /api/v1/orders?site=<site>
GET /api/v1/orders/<id>?site=<site>
POST /api/v1/orders?site=<site>
POST /api/v1/payments?site=<site>
Content-Type: application/json

{"orderId":"<order-id>"}
```

`POST /orders` 从当前用户购物车创建订单；支付创建只属于支付流程，不是履约完成凭证。

## 履约边界

当前接口尚未提供发货、物流、订单取消、退款、后台全量订单查询或履约状态推进路由。若业务需要这些动作，应先在后端补充对应接口并满足以下约束：

- 管理侧鉴权、Agent 站点作用域与 `order:write` 权限校验；
- 明确状态机和非法流转冲突响应；
- dry-run 变更确认单、审计与幂等处理；
- 针对实际行为的测试。

支付 webhook 是支付提供方回调入口，不能作为人工履约或退款接口调用。不要用 `klz content update` 或直接数据库写入伪造订单状态。
