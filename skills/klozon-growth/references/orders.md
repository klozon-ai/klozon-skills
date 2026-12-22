# Commerce orders, payments and refunds

Identify the site, profile, acting identity and integration version. Inspect `klz module inspect commerce --format json` and the installed route selections before acting. For checkout integration or setup use klozon-fullstack. For a read-only report use [audit.md](audit.md). An order_inquiry is only an inquiry. Never infer payment from a QR code, client success or elapsed time.

## Declarative module boundary

Use the site's selected commerce actions with scoped permissions. Member actions require server-verified subject delegation. Keep the payment adapter free of database access. Never send passwords, private keys, tokens, raw callback bodies or payment session references to a model. Never run mock providers in production.

## Member checkout

Reuse one requestKey for identical retries. The backend calculates the order amount from published products in integer minor units. Use the authoritative inventory record for each product slug. Ship only confirmed paid orders and mark completed only with delivery evidence.

## Operator actions

Check the requested site, order, currency, amount and current versions. Use the route's idempotency key and --dry-run for preview. For reviewed module writes the confirmation is data.confirm. When the route requires independent approval, a different authorized reviewer must verify the difference and use the matching approval digest before the requester commits. Re-read the result. Do not retry a committed request with a fresh proof or silently switch identities.

- Cart and inventory use commerce.cart, add, setQuantity, remove, stock, initStock and adjustStock. Inventory adjustments and cart item removal require independent approval.
- Orders use checkout, checkoutCart, orders, order, orderItems, cancel, ship and complete. Verify that each action is selected before use.
- Confirm channel closure before releasing a pending online payment. Never cancel or release stock based only on a client timeout.

## Refunds in commerce 1.2.0

- Limit refunds to unshipped paid orders. Check paymentContext, settlementOrder and refundBalance. Use commerce.requestRefund for an eligible original full refund. Older orders with no balance cannot use the installment flow.
- Use commerce.requestPartialRefund for installments. Verify paymentId, orderNo, amountMinor (positive integer CNY fen), priorStatus (paid or partial), payment_version, order_version and balance_version. Use a unique refundId consisting of r and 31 lowercase hex digits, stable across retries. Only one installment can be pending. Never exceed the remaining balance.
- Require commerce:refund:write and separate commerce:refund:approve. Confirm the exact approved request. Only then may an authorized private worker submit it. In the template directory the command is `node src/server/payments/worker.ts refund PAYMENT_ID REFUND_ID`. Omit REFUND_ID only for the original full refund. Submission can move real funds.
- If uncertain, retain the hold and original identifiers. An explicitly authorized `node src/server/payments/worker.ts query PAYMENT_ID` can settle an order, finalize a refund and release inventory. It is outside a read-only audit. Do not create a new refund to resolve an unknown result.
- Partial settlement retains inventory. Use the installment workflow for the remaining balance. Only verified final settlement releases all reservations once. A failed or timed-out provider response is not evidence of settlement. Escalate post-shipment returns and item-level restocking. Never fabricate callbacks or manually change database rows.

## Pinned legacy sites only

If the site still uses klz-shop, inspect its exact version and service runbook. Keep SHOP_API_URL server-side and use the original scoped credentials. Never mix old and new writers. Do not assume installment support or migrate a live order during fulfillment.
