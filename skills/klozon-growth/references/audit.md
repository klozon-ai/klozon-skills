# Financial Reconciliation Commands

## Two separate services

Verify the site content configuration with `klz site describe --format json`. Use the independent klz-shop endpoint for payment status. Its tables are private to that service. Use the scoped read commands below or an authorized redacted reporting projection. Never query svc_ tables through views, routes or migrations. The generic audit log is not a settlement ledger.

## Read-only order evidence

```sh
klz-shop list --limit 20 --offset 0
klz-shop payments --id <id>
```

Use order:read for order summaries and payment:read for payment rows. Page through the actual scope. Compare amount, currency, state, provider and transaction ID. Member HTTP endpoints only show the authenticated member’s orders. Report discrepancies for authorized investigation. Never invoke klz-shop reconcile during an audit because it can settle payments, finish refunds and release inventory.

## Audit Evidence

Non-safe `/api/v1/*` requests are audited by the write-audit middleware with `allowed` / `denied` / `failed` rows plus the permission label; safe methods such as `GET` produce no write audit.

A successful declarative route write produces exactly one `allowed` row inside its own transaction — the middleware deliberately skips 2xx responses on `/api/v1/ext/*`. Never expect two rows for one successful business write, and never read a missing `allowed` row as success when the transaction rolled back: a rolled-back route leaves no `allowed` row, while a denied or failed request is still recorded by the middleware.

Public routes carry no token, so their audit rows have an empty `agent_name` and `token_prefix`. Read the trail through a view whose `role` admits `auditor` (for example `audit_trail`); if no such view exists, report insufficient evidence instead of widening an existing view's role.
