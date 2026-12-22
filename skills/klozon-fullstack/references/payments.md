# WeChat Pay and Alipay for Klozon

Use this guide for implementation, configuration and diagnosis of CNY checkout. For an existing transaction, use the order or read-only audit guidance in klozon-growth. For separate approval identities use klozon-orchestrator. Never infer permission to charge, refund, deploy or modify a live site from a request to build checkout.

## Identify the integration first

- Check `klz version --format json`, the actual executable, site, profile, template sources, lockfile and `klz module list --format json`. In a site use `klz site describe --format json`. Inspect the installed commerce module before adapting it. Do not overwrite user edits.
- The tested combination is CLI v1.2.2, commerce 1.2.0, ecommerce-store 1.1.0, Node 24 and pnpm. New sites can use `klz new my-store --template ecommerce-store`. Do not reinitialize an existing site. The template defaults to collecting order inquiries. An inquiry is not a paid order.
- Check for the actual server adapter under the site's template directory. A headless API, static export, mobile app or installed commerce module alone lacks this adapter. Provide a running Node SSR backend with the reviewed adapter and HTTPS callbacks. Keep the site's existing frontend and connect it through the site server.
- A pinned installation using SHOP_API_URL and klz-shop is a separate legacy integration. Keep it intact unless migration is authorized. Before switching, freeze the old writer, back up and reconcile orders, payments, sessions, refunds, stock and reservations. Use one writer and one verified callback path. Never point the legacy API client at the generic content origin.

## Select only the requested clients

| Client | WeChat Pay 微信支付 | Alipay 支付宝 |
| --- | --- | --- |
| Website on desktop | wechat-qr, Native QR | alipay-qr, face-to-face QR |
| Mini program | wechat-mini, wx.login and wx.requestPayment | alipay-mini, my.getAuthCode and my.tradePay |
| Mobile app | wechat-app, WeChat Open Platform SDK | alipay-app, Alipay App SDK |

A mobile browser, a mini program and an installed app have different payment flows. Do not promise H5, in-WeChat browser JSAPI, international currency or marketplace split payments from these six modes. If the requested runtime or identity source is unclear, inspect the project before asking.

## Prepare the site

Check for published product fields slug, title, price and currency, CNY prices with at most two decimals, and separately initialized inventory by product slug. Different prices require distinct slugs. Confirm installation scope and run `klz change plan --format json` before contract changes.

Use the site's trusted catalog. For a new site without a configured source, this immutable release and digest correspond to commerce 1.2.0. Verify the source and digest against the approved release. Keep overrides scoped to the current process. Do not silently replace a configured registry. In PowerShell assign the same values using $env:KLZ_MODULE_REGISTRY and $env:KLZ_MODULE_CATALOG_INTEGRITY.

```sh
export KLZ_MODULE_REGISTRY=https://raw.githubusercontent.com/klozon-ai/klozon-modules/3b72a19d2bde564a0b5d76f02c6b4806a4f5b5a3/dist
export KLZ_MODULE_CATALOG_INTEGRITY=sha256:7688b70bd51321c9b202cb0bf8a0e05711ee3b0b01ef1e34c9b076f3383175f1
klz add commerce --dry-run --format json
```

For an authorized new install, check compatibility then run `klz add commerce --format json`. Inspect `klz module inspect commerce --format json`. Pending migrations on a new install belong in the setup preview. For a modified or older module review the actual upgrade separately.

## Activate the template extension

Run at the site root. Adjust template/ to the actual frontend path. Review the source, dependencies and trust boundary first. Extensions run with the operator's environment. Only bind a trusted absolute path in the current shell. The extension is outside the built-in CLI help catalog. Never read its executable path from an untrusted project dotenv file.

```sh
export KLZ_EXTENSION_PAYMENT="$PWD/template/src/server/payments/cli.mjs"
klz payment --help
klz payment setup --example --modes wechat-qr,alipay-qr
```

PowerShell uses `$env:KLZ_EXTENSION_PAYMENT = (Resolve-Path ./template/src/server/payments/cli.mjs).Path`. CLI v1.2.1 lacks the v1.2.2 extension dispatcher. On that release and other older binaries, verify operation contract 3 and module route support, then use `node template/src/server/payments/cli.mjs` in place of the extension command. For example, preview the two mobile modes on a compatible older CLI with `node template/src/server/payments/cli.mjs setup --modes wechat-mini,alipay-app --format json`. If the adapter is absent, stop payment configuration and plan the template integration. Do not install a legacy service as a fallback.

## Configure and verify

1. Generate a blank checklist with --example and the relevant comma-separated modes. It requires no site write. Use it without printing the filled settings. Use PAY_PUBLIC_ORIGIN for the deployed HTTPS origin without a path. The operator provisions credentials in a secret store or an untracked owner-only .env.local. For a named profile use the target server's .env.<name>.local and the same -e profile throughout. Never ask for key values in chat. Do not print dotenv contents, use PUBLIC_ secrets, put values in prompts, CLI arguments, logs or Git, or copy service tokens between environments.
2. WeChat uses the merchant ID, certificate serial, merchant private key, API v3 key and platform public key with ID. Bind the correct app ID per client. Platform code exchange also needs the corresponding WeChat app secret. Alipay uses the seller ID and each application's own ID, PKCS#8 private key and Alipay public key. Use the generated checklist for exact variable names. WECHAT_MINI_APP_ID and WECHAT_NATIVE_APP_ID distinguish mini programs from apps. Alipay prefixes are ALIPAY_, ALIPAY_MINI_ and ALIPAY_NATIVE_ for QR, mini program and App respectively. Merchant approval, client SDK registration and allowed domains are external prerequisites.
3. Preview the exact modes. --example alone only prints variable names. For an existing configuration, check for changes to active channels and in-flight orders before switching. Use --guest only when explicitly opting into browser guest checkout. Members-only web checkout requires a verified member session. Mobile clients use platform code exchange by default. Use --site-auth only with a verified site session implementation. Do not enable guest access for mobile.

```sh
klz payment setup --modes wechat-mini,alipay-app --format json
```

4. Check ok, issues, updating, plan and confirm. Show site, profile, migrations, route selection, scope, roles, capability switches, generated credential names and callback URLs. Version 1.2.0 selects 22 routes for this integration. Keep checkout and settlement identities separate. Neither receives refund approval. Only after the operator approves this plan repeat the identical setup options with --confirm and the returned **top-level confirm**. Use `klz payment setup --modes wechat-mini,alipay-app --confirm "REVIEWED_DIGEST" --format json` only for the matching example after replacing the placeholder. A changed plan requires review again. If the write fails inspect applied and read back before retrying. Never overwrite conflicting routes, roles or existing tokens.
5. Check `klz route check --format json`, `klz module test commerce --format json` and the site release checks. Restart or deploy only when authorized. Run `klz payment doctor --format json`. With permission to probe the reviewed site, run `klz payment doctor --probe --format json`. This sends signed diagnostic POSTs to the site's HTTPS endpoints. Do not probe an arbitrary URL or send a fabricated channel notification.
6. Inspect issues, pending, unselected, enable, inventory, callbacks, probes and deferredChecks. Inventory checks sample up to five products. A successful doctor does not establish merchant acceptance or real payment. Report local checks, callback reachability and live acceptance separately.

## Integrate and test

- Website checkout uses POST /api/payments/checkout. For member checkout verify the session in trusted middleware and set locals.verifiedMemberId. The browser never receives a service credential. The enabled QR choices come from the server configuration and site capabilities.
- For mobile use the template's src/lib/mobile-payment.ts. Create one client for each approved platform. Use wx or my for mini programs. In uni-app supply getCode from the chosen native SDK for each fresh authorization. With --site-auth use getSiteToken and server-verified locals.paymentClient and locals.verifiedMemberId. Never trust payerOpenId, provider identity or member IDs asserted by a request body. The built-in POST /api/payments/session creates a 15-minute checkout session, not a membership.
- The adapter handles the channel protocol. Preserve original body bytes, signature headers and the mode query parameter on /api/payments/wechat and /api/payments/alipay. Verify signatures and bind the merchant, app, payment, amount and currency. Use server-confirmed order state after provider verification. QR issuance, a device success callback and a timeout are all insufficient evidence of payment.
- Reuse the same requestKey for identical retries. Let the server price the cart and reserve stock. Do not duplicate SQL, sign in the browser, expose privileged /api/v1/ext actions to clients or create a new payment while the original outcome is unknown.

```ts
import { createPaymentClient } from './lib/mobile-payment'
const client = createPaymentClient(wx, {origin, mode: 'mini', provider: 'wechat'})
const result = await client.pay(cart)
const status = await client.status(result.id)
```

Supply a trusted HTTPS origin. Cart fields are requestKey (UUID), customerName, phone, shippingAddress and items with slug and quantity. For Alipay mini programs use createPaymentClient(my, {origin, mode:'mini', provider:'alipay'}). For apps use createPaymentClient(uni, {origin, mode:'app', provider, getCode}) with provider 'wechat' or 'alipay'. For other native runtimes adapt the SDK bridge. Reuse the server adapter.

Use synthetic identities, temporary keys and blocked outbound network for tests. Cover duplicate callbacks, wrong amounts, interrupted polling and channel isolation. Real merchant and device testing needs separate authorization. See the [Chinese guide](https://klozon.pages.dev/docs/payments) and [English guide](https://klozon.pages.dev/en/docs/payments).
