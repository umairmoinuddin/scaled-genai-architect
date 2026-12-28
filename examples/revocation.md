# What happens when an indexed document becomes restricted?

**HOLD for a pilot.** This fictional design has no runtime evidence. A policy reader wants the latest approved travel rule. Start with direct links for exact titles. Consider generation only for questions that require synthesis across several permitted sources.

| Stage | Decision and owner | Evidence needed and fallback |
|---|---|---|
| Scope | Product limits readers to policy lookup. | Approve a refusal for requests to authorize expenses. |
| Connect | Data owner checks current access on every retrieved ID. | Revoke access while the index is warm. Deny on lookup failure. |
| Align | App engineer allows citations to approved versions only. | Reject stale citations and disable writes. |
| Latency | Operations proposes a two-second p95 at ten simultaneous readers. | Measure full requests, cap retries and show a safe timeout. |
| Evaluate | Reviewers label permitted, ambiguous and denied requests. | Compare direct links with generated summaries on unseen questions. |
| Deploy | Release owner starts with staff after a successful rehearsal. | Any restricted disclosure stops traffic and restores direct lookup with access checks. |

Reader A signs in. The gateway binds A to a session. A scoped service retrieves document D7 and checks the latest entitlement as A before providing text to the model. A validator checks the citation and permission again before returning a summary. When A loses access, a cached D7 identifier cannot authorize the next request. Withhold the text from the model, response and logs.

## Governance and measurement

| Owner | Before release | At runtime |
|---|---|---|
| Engineering | Verify grant changes, input schemas and denial cases. | Check authorization at each tool and alert on any disclosure. |
| Governance lead | Approve data retention and escalation procedures. | Review access incidents and require a new decision after remediation. |

All controls are proposed. Start with hourly source updates and immediate permission checks. Limit each turn to one retrieval and one generation with no retries. Test at 100 requests per hour including bursts. Store only timing, version, outcome and correlation ID for a proposed seven days. Page operations on a timeout spike. Divide total spend, including failures, by successful decisions and report zero successes separately.

Freeze source, tool, model and prompt versions. Have two reviewers resolve expected answers before tuning. Include missing evidence, replay, outage and conflicting document instructions. Report counts and disagreement by slice. Keep the pilot closed until a data owner witnesses the warm-cache denial and the team rehearses rollback. [Review record](revocation.json)
