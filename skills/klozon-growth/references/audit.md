# Financial Reconciliation Commands

## Daily commerce reconciliation

Check site, profile, permitted scope and the installed integration. For commerce 1.2.0 and ecommerce-store 1.1.0, run from the template directory with authorized read access to commerce.ledgerEvents. Use a complete verified merchant bill for one China Standard Time business day. Keep files and reports private. Local files replace only the provider download. The batch command still calls the configured KLOZON_BASE_URL to read the ledger. For a strictly offline review, compare a previously authorized redacted ledger snapshot and the local provider bill by event kind, provider trade or refund ID, payment ID, currency and amount. Without both inputs, report the missing evidence.

```sh
node src/server/payments/batch.ts wechat 2026-01-01 qr ./trade.csv
node src/server/payments/batch.ts alipay 2026-01-01 app ./trade.zip
```

The mode qr, mini or app selects download credentials. Only replace the filename with --download if provider access is authorized. Compare the whole merchant scope with the site's provider ledger. Review cross-day posting delays and mixed-app coverage. Report duplicate, provider-only, local-only, order and amount mismatches. Exit 0 means matched, 2 means differences, 1 means no complete report. Net is payments minus refunds in fen, excluding fees. This does not establish bank settlement.

Never run worker.ts query or refund, replay notifications or repair records during a read-only audit. The general audit log is not a payment ledger.

## Pinned legacy klz-shop only

Use its own service endpoint and scoped credentials only when the site actually runs that service. Never access its private tables.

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
