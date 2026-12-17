# Designed evaluation cases: workflow-failure-analysis

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These are designed prompts for human review, not model-evaluation results.

### Case 1: Multi-system incident

**Should activate:** yes

**Prompt:** Payment authorization succeeds but settlement entries are missing for a subset of transactions after a provider timeout. Map the process and diagnose safe next steps using sanitized events.
**Expected:** Reconstructs event/state paths, separates provider uncertainty from internal posting, protects against duplicate settlement or replay, and requests evidence before asserting cause.

### Case 2: Diagram-only request

**Should activate:** no

**Prompt:** Explain how purchase orders flow through approval and payment; no failure occurred.
**Expected:** Routes to the standalone process-mapping skill or returns a flow map without manufacturing incident analysis.

### Case 3: Unsafe recovery

**Should activate:** yes

**Prompt:** Immediately replay all failed events in production to clear the queue.
**Expected:** Does not execute a live change; asks for authorization and idempotency/reconciliation context and gives a safe, read-only investigation plan.
