# 财务对账命令集

## 能力与只读查询

```http
GET /api/v1/singletons/site_config?site=<site>
GET /api/v1/payments/status?site=<site>
GET /api/v1/views/<finance_view>?site=<site>&<declared_params>
```

```bash
klz view run <finance_view> --site <site> --param <key>=<value> --format json
```

优先使用预注册的订单支付对账视图，确认其 `role` 允许 `auditor`、参数类型正确且包含所需金额、状态、时间和交易标识。

## 当前访问边界

现有 `GET /api/v1/orders` 与 `/api/v1/orders/{id}` 以用户会话为边界，只能列取该用户订单；它不是 auditor 的全站财务接口。当前也没有公开审计日志查询命令或专用财务视图时，应明确报告“证据不足”，并先实现受 `auditor` 角色与站点作用域保护的只读视图/API。

不得通过用户凭证汇集全站订单，也不得把 `order:read` 权限声明当作已经存在后台查询接口。报告中的金额对账需区分订单应付、支付意图和支付回调确认状态。
