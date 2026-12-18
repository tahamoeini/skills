# Synthetic example

Webhook event schema says event_id optional but consumer deduplicates by event_id. Major finding: no reliable deduplication for missing IDs. Confirm provider guarantee or define alternate idempotency behavior; test replay.
