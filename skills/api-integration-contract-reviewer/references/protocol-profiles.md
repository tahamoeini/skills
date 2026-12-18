# Protocol-specific contract review profiles

Select only the relevant profile. Pin the exact specification/version used in the review. The schema or document is evidence of declared behavior; examples alone do not prove production guarantees.

| Profile | Review focus |
|---|---|
| HTTP REST / OpenAPI | Method and resource semantics, status/error contracts, schema requiredness and nullability, pagination, auth scopes, idempotency, conditional requests, rate limits and version compatibility. Compare document with implementation evidence when supplied. |
| GraphQL | Schema nullability, field authorization, input validation, pagination, query complexity/depth limits, error shape, partial data behavior, deprecation and N+1/resource risks. |
| Webhooks | Signature and key rotation, timestamp/replay window, delivery retry policy, duplicate delivery, ordering, acknowledgement meaning, timeout, dead-letter/replay and receiver idempotency. HTTP 2xx alone does not establish completion of a business process. |
| Events and brokers | Event identity, schema evolution, key/partition ordering, delivery semantics, consumer idempotency, replay/retention, poison messages, dead-letter policy, transaction boundaries and compatibility. |
| gRPC / Protocol Buffers | Field-number and wire compatibility, presence/default semantics, deadlines, cancellation, status codes, metadata, retries and streaming backpressure. |
| Batch and file exchange | File naming/version, encoding, schema, completeness marker, atomic handoff, checksums, duplicate/replay handling, late/partial files, retention and reconciliation. |
| Database integration | Ownership, consistency, transaction/isolation expectations, change capture, schema migration, permissions, PII handling, backfill and rollback. Direct shared-table access needs explicit owner and lifecycle. |

## Evidence and tools

Record the source version, checked sections, parser/linter used and its version. A successful schema validation does not establish runtime conformance, authorization correctness or operational delivery guarantees. Do not make live calls or run active tests without scope and authorization.

Official references: [OpenAPI specifications](https://spec.openapis.org/oas/), [GraphQL specification editions](https://spec.graphql.org/), [gRPC deadline guidance](https://grpc.io/docs/guides/deadlines/), and [Protocol Buffers editions](https://protobuf.dev/programming-guides/proto3/). Verify the applicable version for each target system.
