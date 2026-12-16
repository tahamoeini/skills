# AI Model & Workflow Benchmark Selector: workflow playbook

## Purpose
Select AI models based on measured performance on the intended workload and deployment environment rather than popularity, parameter count, or isolated benchmark claims.

## Detailed operating notes

### 1. Define the workload
Break the use case into concrete tasks, input types, output requirements, context lengths, and failure costs. Do not benchmark a model on generic questions if the real task is specialized.

### 2. Capture deployment constraints
Record hardware, memory, runtime, quantization, context window, concurrency, network access, data residency, and budget. Distinguish advertised capability from what the chosen runtime supports.

### 3. Verify candidate identity
Record exact model version, provider, checkpoint, quantization, inference engine, settings, and date. Check model cards and licenses from authoritative sources.

### 4. Design representative tests
Create a balanced test set covering routine, difficult, ambiguous, long-context, edge, and adversarial cases. Use identical prompts and conditions where comparison is intended.

### 5. Define scoring before testing
Choose task-specific metrics: correctness, completeness, groundedness, instruction adherence, latency, throughput, memory, cost, and failure rate. Set weights and acceptance thresholds before seeing results.

### 6. Control test conditions
Fix relevant settings, record seeds where applicable, repeat stochastic tests, and separate warm-up from measured runs. Avoid comparing different context lengths or hardware conditions as if they were equivalent.

### 7. Evaluate output quality
Use explicit rubrics and, for important decisions, human review. Blind model identities where practical. Score factual errors and unsafe behavior separately from style.

### 8. Measure operational performance
Measure time to first token, total latency, tokens per second where meaningful, peak memory, failures, retries, and resource contention. Record measurement method and variability.

### 9. Analyze trade-offs
Compare quality against resource use and cost. Identify task-specific winners, unacceptable failure modes, and cases where a smaller or cheaper model is sufficient.

### 10. Produce a reproducible recommendation
Provide the benchmark set, exact configurations, raw results, scoring method, limitations, model license notes, and recommendation by workload. State when more testing is required.


## Example
Input: three candidate models and a laptop with limited memory. Output: a task-specific evaluation set, measured latency and memory, a quality rubric, and separate recommendations for writing, coding, and visual extraction.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
