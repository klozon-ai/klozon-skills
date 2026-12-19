# Site business actions

Start with `module_list` and `module_inspect` on MCP or `klz module list` and `klz module inspect <name>` in a site workspace. Resolve contract issues before work. These names refer to the official catalog. A site can rename or replace any action. Prefer the site's actual input contract and permitted data sources.

| Goal | Installed action | Inputs and interpretation |
| --- | --- | --- |
| Analytics | analytics.report | Anonymous sessions for one window. Distinct visitor IDs, positive page views and session conversion flags. Keep attribution consistent. |
| SEO | seo-audit.audit | Up to 100 published pages. Verify actual HTML, locale and metadata fallbacks before recommending edits. page-review.propose creates new drafts only. |
| CRM | crm.queue and crm.update | Record IDs, stage, owner, opt-in, version and UTC epoch days. Review overdue records first. Update returns a proposed record. Persist only through authorized version-checked writeback. |
| CMO | cmo.plan | Same currency and attribution window. Use per-channel caps, minimum sessions and one total budget in minor units. Treat allocations as proposed experiments. |
| Proactive acquisition | outreach.prepare | Use only consented, channel-specific, screened prospects with opaque IDs. Verify suppression data, cooldown, segment, copy and volume. lead-triage.assess can prioritize manual review. |
| Conversion | funnel-review.analyze | Ordered stages from a single cohort. Counts cannot increase. An absent ratio has no valid denominator. |
| Revenue | revenue.report | Unique settled capture, refund and fee events in integer minor units. Report each currency separately. Net receipts exclude other business expenses. |

## Execution

For example, call MCP module_run using this synthetic input.

```json
{"action":"funnel-review.analyze","params":{"stages":[{"name":"visit","count":100},{"name":"join","count":10}]}}
```

A read returns data.output. For a draft, inspect the preview and obtain approval, then repeat the same arguments with dry_run=false, confirm_token and digest from data.digest. Never invent customer records, settlement events or tracking history. Missing data means a measurement gap. Keep credentials and personal contact details out of tool arguments and logs.

## Delivery

When a site has adopted the crm-sync or outreach-review workflow, inspect workflow_list before enqueueing it. Confirm the worker identity, key and payload. Have an independent reviewer inspect the destination, fields and proposed batch in approval_list. The destination must check actual consent and suppression at delivery time and deduplicate. Report a completed writeback or delivery only with a verified receipt. Never claim an integration is live merely because its module is installed.
