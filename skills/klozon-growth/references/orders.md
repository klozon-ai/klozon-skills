# Commerce orders, payments and refunds

Identify the site, profile, acting identity and integration version. Inspect `klz module inspect commerce --format json` and the installed route selections before acting. For checkout integration or setup use klozon-fullstack. For a read-only report use [audit.md](audit.md). An order_inquiry is only an inquiry. Never infer payment from a QR code, client success or elapsed time.

## Declarative module boundary

Use the declarative `commerce` and `identity` modules from `klozon-modules` (invoked through `klz run commerce.<action>` or `/api/v1/ext/{id}` with `commerce` capability enabled and `Klz-Subject` delegation for member actions). Legacy `klz-shop` (`services/commerce`) has been retired from active releases and applies only to pinned unmigrated sites. Payment channel adapters have zero DB access and never make order, inventory, or refund state decisions; mock providers are forbidden in production.

## Member checkout

Only the site server proxy should handle customer login and member session cookies. Never pass customer passwords, session tokens, or merchant keys to an Agent or browser bundle. Keep one `Idempotency-Key` per checkout and reuse it for identical retries. The trusted order amount is computed atomically in integer minor units from published `product` schemas inside the checkout transaction. Verify `paid` status before shipping.

## Operator actions

Check the requested site, order, currency, amount and current versions. Use the route's idempotency key and --dry-run for preview. For reviewed module writes the confirmation is data.confirm. When the route requires independent approval, a different authorized reviewer must verify the difference and use the matching approval digest before the requester commits. Re-read the result. Do not retry a committed request with a fresh proof or silently switch identities.

- Cart & inventory: `commerce.cart`, `commerce.add`, `commerce.setQuantity`, `commerce.remove`, `commerce.stock`, `commerce.initStock`, `commerce.adjustStock`
- Orders & fulfillment: `commerce.checkout`, `commerce.checkoutCart`, `commerce.orders`, `commerce.order`, `commerce.orderItems`, `commerce.cancel`, `commerce.ship`, `commerce.complete`
- Payments & refunds: `commerce.requestPayment`, `commerce.recordSession`, `commerce.recordPayment`, `commerce.beginClose`, `commerce.confirmClose`, `commerce.requestRefund`, `commerce.recordRefund`, `commerce.recordAnomaly`

Inventory adjustments and cart item removal require independent approval. Confirm channel closure before releasing a pending online payment. Never cancel or release stock based only on a client timeout.

## Refunds in commerce 1.2.0

- Limit refunds to unshipped paid orders. Check paymentContext, settlementOrder and refundBalance. Use commerce.requestRefund for an eligible original full refund. Older orders with no balance cannot use the installment flow.
- Use commerce.requestPartialRefund for installments. Verify paymentId, orderNo, amountMinor (positive integer CNY fen), priorStatus (paid or partial), payment_version, order_version and balance_version. Use a unique refundId consisting of r and 31 lowercase hex digits, stable across retries. Only one installment can be pending. Never exceed the remaining balance.
- Require commerce:refund:write and separate commerce:refund:approve. Confirm the exact approved request. Only then may an authorized private worker submit it. In the template directory the command is `node src/server/payments/worker.ts refund PAYMENT_ID REFUND_ID`. Omit REFUND_ID only for the original full refund. Submission can move real funds.
- If uncertain, retain the hold and original identifiers. An explicitly authorized `node src/server/payments/worker.ts query PAYMENT_ID` can settle an order, finalize a refund and release inventory. It is outside a read-only audit. Do not create a new refund to resolve an unknown result.
- Partial settlement retains inventory. Use the installment workflow for the remaining balance. Only verified final settlement releases all reservations once. A failed or timed-out provider response is not evidence of settlement. Escalate post-shipment returns and item-level restocking. Never fabricate callbacks or manually change database rows.

## Pinned legacy sites only

If the site still uses klz-shop, inspect its exact version and service runbook. Keep SHOP_API_URL server-side and use the original scoped credentials. Never mix old and new writers. Do not assume installment support or migrate a live order during fulfillment.
