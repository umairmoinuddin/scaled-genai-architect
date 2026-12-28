# Test-Driven Agent Development

This is Umair Moinuddin’s nine-gate design method. SCALED organizes the architecture. TDAD orders the evidence required for a change. Establish expected behavior before drafting prompts. When reviewing existing code, reconstruct expectations from an independent decision owner and preserve the previous version as a baseline.

| Gate | Evidence that closes the gate |
|---|---|
| 1. Topology | A reviewed diagram explains why deterministic code, a single agent or delegated workers are needed. No worker inherits extra authority. |
| 2. Scope | The owner approves permitted decisions, explicit refusals, personas and measurable outcomes. |
| 3. Data | Test freshness, provenance, tenant isolation, access revocation and missing evidence on the actual path. |
| 4. Eval first | Version independent examples, including denials and conflicts, before optimizing the model or instructions. Reserve unseen cases. |
| 5. Prompt | Review model instructions, tool descriptions, input and output schemas and enforced permission boundaries. |
| 6. Iterate | Compare candidate and baseline by failure type, latency and cost. Report denominators, regressions and uncertainty. |
| 7. Secure | Apply the threat crosswalk. Record dispositions, owners and negative controls. A critical failure blocks progress regardless of average score. |
| 8. Instrument | Demonstrate protected traces, per-stage latency, usage, quality monitoring and alert delivery to an owner. |
| 9. Canary | Record staged exposure, sample requirements, stop thresholds, rollback rehearsal and recovery evidence. Before a canary, verify only its entry criteria. Do not claim canary results until observed. |

Reuse a simple deterministic lookup for straightforward requests. Measure whether a worker or a larger model earns its added latency and cost. Keep the orchestrator responsible for shared state when delegation is necessary. Test tool descriptions alongside prompts. Never assume a fixed token multiplier or performance improvement.
