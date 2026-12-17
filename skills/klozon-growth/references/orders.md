# Order Commands and Capability Boundaries

## Available APIs

These endpoints require `capabilities.commerce`. Order and cart endpoints are authenticated by the end-user storefront/BFF session (never an administrative Agent Token, and never pass raw user session tokens through the AI agent context).

```http
GET /api/v1/orders/status?site=<site>
GET /api/v1/orders?site=<site>
GET /api/v1/orders/<id>?site=<site>
POST /api/v1/orders?site=<site>
POST /api/v1/payments?site=<site>
Content-Type: application/json

{"orderId":"<order-id>"}
```

`POST /orders` creates an order from the current user's cart. Payment creation belongs to the payment flow and is not proof of completed fulfillment.

## Fulfillment Boundaries

Current endpoints do not provide shipping, logistics, order cancellation, refunds, administrative all-order queries, or fulfillment-state transitions. If the business needs these actions, implement corresponding backend endpoints first with these constraints:

- Administrative authentication, Agent site scope, and `order:write` permission checks;
- An explicit state machine and conflict responses for invalid transitions;
- Dry-run change confirmations, auditing, and idempotency;
- Tests covering actual behavior.

A payment webhook is a payment-provider callback entry point, not an endpoint for manual fulfillment or refunds. Do not use `klz content update` or direct database writes to fabricate order states.
