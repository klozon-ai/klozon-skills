# Orders and WeChat Pay

Use `klz doctor --format json` in the target workspace. Check site, profile and Agent. Confirm `commerce`. The ecommerce-store template defaults to inquiry collection. WeChat checkout also requires auth and wechatPay, the merchant service, CNY prices and inventory managed by product slug. An order_inquiry record proves only that an inquiry arrived.

## Member checkout

Only the storefront should handle customer login and password. Never pass customer passwords, session tokens or merchant keys to an Agent. Use the member SDK createStorefront for login, checkout, payment and order lookup. Keep one requestKey per checkout and reuse it for identical retries. The trusted order amount comes from the backend. A QR code proves only that prepay succeeded. Verify paid status before shipping.

## Operator actions

```sh
klz order list --limit 20 --offset 0 --format json
klz order get --id <id> --format json
klz order inventory --slug <slug> --format json
klz order inventory --slug <slug> --set <quantity> --dry-run --format json
klz order cancel --id <id> --dry-run --format json
klz order ship --id <id> --carrier <carrier> --tracking <tracking> --dry-run --format json
klz order complete --id <id> --dry-run --format json
klz order refund --id <id> --dry-run --format json
klz order reconcile --id <id> --dry-run --format json
```

Run only the requested action. Show site, order, amount, currency, current and intended states. After explicit approval replace --dry-run with --confirm and re-read the result. Inventory is available units, independent of the display field stock. Avoid sharing shipping details outside fulfillment.

Cancel only pending orders. For WeChat, closing requires gateway confirmation before stock is returned. Ship only paid orders. Mark completed only after delivery evidence. Refund supports the entire paid amount before shipment. For refunding, check status using the same refund reference via order reconcile. A timeout or PROCESSING is not a successful refund. Never fabricate a callback or change database rows. Escalate partial refunds, post-shipping returns or unresolved discrepancies to the merchant.

The read commands require order:read. Inventory and fulfillment require order:write. Refund and reconcile require distinct payment:refund and payment:reconcile permissions. During read-only audit use order payments with payment:read, never order reconcile.
