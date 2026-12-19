# Orders and WeChat Pay

Use `klz doctor --format json` in the target workspace. Check site, profile and Agent. Confirm `commerce`. The ecommerce-store template defaults to inquiry collection. WeChat checkout also requires auth and wechatPay, the merchant service, CNY prices and inventory managed by product slug. An order_inquiry record proves only that an inquiry arrived.

## Service boundary

Use the optional standalone klz-shop executable from klozon-modules/services/commerce. Check `klz-shop --help`, the selected workspace, separate service origin and the intended Agent credential. Stop if missing. Never route storefront calls to the content API or access private service tables directly. The service uses its own SHOP_* configuration and a dedicated scoped KLZ_TOKEN in the process environment. Run from the target root or supply --dir and --env explicitly. Output is JSON.

## Member checkout

Only the storefront should handle customer login and password. Never pass customer passwords, session tokens or merchant keys to an Agent. Use the optional @klozon-ai/storefront SDK createStorefront for login, checkout, payment and order lookup. Keep one requestKey per checkout and reuse it for identical retries. The trusted order amount comes from the backend. A QR code proves only that prepay succeeded. Verify paid status before shipping.

## Operator actions

```sh
klz-shop list --limit 20 --offset 0
klz-shop get --id <id>
klz-shop inventory --slug <slug>
klz-shop inventory --slug <slug> --set <quantity> --dry-run
klz-shop cancel --id <id> --dry-run
klz-shop ship --id <id> --carrier <carrier> --tracking <tracking> --dry-run
klz-shop complete --id <id> --dry-run
klz-shop refund --id <id> --dry-run
klz-shop reconcile --id <id> --dry-run
```

Run only the requested action. Show site, order, amount, currency, current and intended states. After explicit approval replace --dry-run with --confirm <digest> using data.digest and re-read the result. Inventory is available units, independent of the display field stock. Avoid sharing shipping details outside fulfillment.

Cancel only pending orders. For WeChat, closing requires gateway confirmation before stock is returned. Ship only paid orders. Mark completed only after delivery evidence. Refund supports the entire paid amount before shipment. For refunding, check status using the same refund reference via klz-shop reconcile. A timeout or PROCESSING is not a successful refund. Never fabricate a callback or change database rows. Escalate partial refunds, post-shipping returns or unresolved discrepancies to the merchant.

The read commands require order:read. Inventory and fulfillment require order:write. Refund and reconcile require distinct payment:refund and payment:reconcile permissions. During read-only audit use klz-shop payments with payment:read, never klz-shop reconcile.
