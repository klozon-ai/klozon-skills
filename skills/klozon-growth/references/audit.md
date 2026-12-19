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

## Read-only order evidence

```sh
klz order list --limit 20 --offset 0 --format json
klz order payments --id <id> --format json
```

Use order:read for order summaries and payment:read for payment rows. Page through the actual scope. Compare amount, currency, state, provider and transaction ID. Member HTTP endpoints only show the authenticated member’s orders. Report discrepancies for authorized investigation. Never invoke order reconcile during an audit because it can settle payments, finish refunds and release inventory.

## Audit Evidence

Non-safe `/api/v1/*` requests are audited by the write-audit middleware with `allowed` / `denied` / `failed` rows plus the permission label; safe methods such as `GET` produce no write audit.

A successful declarative route write produces exactly one `allowed` row inside its own transaction — the middleware deliberately skips 2xx responses on `/api/v1/ext/*`. Never expect two rows for one successful business write, and never read a missing `allowed` row as success when the transaction rolled back: a rolled-back route leaves no `allowed` row, while a denied or failed request is still recorded by the middleware.

Public routes carry no token, so their audit rows have an empty `agent_name` and `token_prefix`. Read the trail through a view whose `role` admits `auditor` (for example `audit_trail`); if no such view exists, report insufficient evidence instead of widening an existing view's role.
