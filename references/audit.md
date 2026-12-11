# Financial Reconciliation Commands

## Capabilities and Read-Only Queries

```http
GET /api/v1/singletons/site_config?site=<site>
GET /api/v1/payments/status?site=<site>
GET /api/v1/views/<finance_view>?site=<site>&<declared_params>
```

```bash
klz view run <finance_view> --site <site> --param <key>=<value> --format json
```

Prefer a pre-registered order/payment reconciliation view. Verify that its `role` permits `auditor`, its parameter types are correct, and it includes required amounts, statuses, timestamps, and transaction identifiers.

## Current Access Boundaries

Existing `GET /api/v1/orders` and `/api/v1/orders/{id}` endpoints are scoped to a user session and list only that user's orders; they are not site-wide financial endpoints for an auditor. If there is no public audit-log query command or dedicated financial view, explicitly report insufficient evidence and first implement a read-only view/API protected by the `auditor` role and site scope.

Do not aggregate site-wide orders through user credentials or treat an `order:read` permission declaration as proof that an administrative query endpoint exists. Financial reconciliation reports must distinguish the order amount due, payment intent, and payment callback confirmation status.
