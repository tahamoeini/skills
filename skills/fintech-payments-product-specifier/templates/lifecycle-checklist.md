# Payment lifecycle applicability checklist

For each item, mark **Applies**, **Does not apply**, or **Unknown**. Record the product-specific meaning and source. Do not infer the existence of a stage from this generic list.

| Lifecycle/control area | Applies? | Product-specific behavior or question | Evidence / owner |
|---|---|---|---|
| Customer or merchant intent and initiation | | | |
| Input validation and risk screening | | | |
| Authentication or consent | | | |
| Authorization / decision response | | | |
| Capture, completion, or equivalent | | | |
| Clearing and settlement | | | |
| Reconciliation and unmatched records | | | |
| Cancellation, void, reversal, refund | | | |
| Disputes, chargebacks, or complaints | | | |
| Pending, timeout, unknown outcome, expiry | | | |
| Duplicate requests and duplicate notifications | | | |
| Partial completion and recovery | | | |
| Fraud, abuse, and access controls | | | |
| Privacy and data minimization | | | |
| Audit trail and customer communication | | | |
| Monitoring, support, and incident ownership | | | |
| Availability, capacity, and continuity | | | |
| Provider, scheme, network, and regulatory rules | | | |

## Review questions

- Which system is authoritative for each transaction state?
- When can a customer, merchant, or operator safely retry?
- How is an uncertain outcome resolved without creating a duplicate financial effect?
- Who handles an unmatched or delayed item, and what evidence do they need?
- Which behaviors are verified from current first-party documentation?
