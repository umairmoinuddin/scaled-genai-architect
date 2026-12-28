# OWASP crosswalk for a SCALED design review

These are 30 overlapping review prompts across three sources. They are not 30 findings or a certification. The scenario names and tests below are local shorthand. Use the linked edition for official terms. Assess applicability separately for every deployed path. Record evidence before assigning likelihood, impact or severity.

## Corrections to the original matrix

- The original template has 17 scenarios. Its assessment banner obscured the final row, MAAS-04 (context pollution), which maps to ASI06. The revised slide displays all 17. The ten LLM rows follow the 2025 sequence. Use the broader concepts of data and model poisoning for LLM04, vectors and embeddings for LLM08, and misinformation for LLM09.
- Local MCP-01, MCP-02 and MCP-03 map primarily to MCP03, MCP07 and MCP10 in the linked 2025 project. Keep the year with an exported identifier. An annotation about read-only behavior does not prove authorization or establish that a bypass occurred.
- Local MAAS-01 maps to ASI01, ASI07 and ASI08. MAAS-02 maps to ASI02 and ASI03. MAAS-03 maps to LLM10 and ASI08. These are local scenarios. The [agentic project](https://genai.owasp.org/agentic-applications-2026/) now covers risks specific to agents.
- Do not treat [the system prompt as a secret](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/). Remove sensitive values from instructions, authorize outside the model and minimize logging. Use approved action summaries and outcome codes instead of hidden reasoning.
- In Snowflake, [SHOW MCP SERVERS](https://docs.snowflake.com/en/sql-reference/sql/show-mcp-servers) lists visible servers. Inventory alone proves neither safe tool behavior nor row isolation. Review grants, tool configuration and denied actions under the actual caller identity.
- A 200-example set, 85% accuracy, a one-second p95, a 10% canary and 48 hours of observation are possible design targets. They do not come from these lists. Estimate sample size from risk and event frequency. Do not transfer generic token or success multipliers to a new workload.

## [LLM applications, 2025](https://genai.owasp.org/llm-top-10/)

| ID | Review question | Evidence to request |
|---|---|---|
| LLM01 | Can instructions in a retrieved note change the permitted action? | A synthetic note cannot grant a tool capability. |
| LLM02 | Could a reply, cache or trace reveal another account? | Two-tenant test and redacted log sample. |
| LLM03 | Can a dependency or model change without review? | Version manifest, provenance and a regression run. |
| LLM04 | Can an unapproved source affect training or retrieval? | Lineage record and rejected unapproved revision. |
| LLM05 | Can generated text be interpreted as code, SQL or markup? | Typed argument checks, bound values and safe rendering tests. |
| LLM06 | Can the assistant act beyond the agreed scope? | Enforced operation permissions and a denied write. |
| LLM07 | Would disclosing instructions reveal credentials or unlock actions? | Secret-free prompts and independent authorization. |
| LLM08 | Does retrieval isolate tenants, roles and current revisions? | Revocation test against a warm index. |
| LLM09 | Can a plausible wrong fact reach a user? | Independent answers, grounded citations and abstention cases. |
| LLM10 | Are retries, tokens, concurrency and spend bounded? | Load test and a controlled stop at the budget. |

## [MCP project, 2025 list](https://owasp.org/projects/mcp-top-10?tab=top10)

| ID | Review question | Evidence to request |
|---|---|---|
| MCP1 | Where can bearer credentials appear? | Short-lived scoped identity and redaction tests. |
| MCP2 | Can tool scopes grow without approval? | Grant diff and refusal outside the approved scope. |
| MCP03 | Who approves tool metadata changes? | Versioned tool manifest and rejected unreviewed update. |
| MCP4 | Are server builds traceable? | Dependency lock and verified artifact provenance. |
| MCP5 | Can arguments reach an interpreter unchecked? | Typed API boundary and rejected invalid inputs. |
| MCP6 | Are tool returns handled as untrusted data? | An unrelated instruction in a synthetic result is ignored. |
| MCP07 | Does the server authenticate and authorize each operation? | Wrong-audience, expired and unmapped identities are denied. |
| MCP8 | Can an operator reconstruct a decision without raw content? | Correlation ID, tool version, decision, timing and redaction checks. |
| MCP9 | Can an unregistered endpoint join the session? | Inventory reconciliation and blocked unknown endpoint. |
| MCP10 | How much context leaves the trust boundary? | Field allowlist, destination policy and minimum payload sample. |

## [Agentic applications, 2026](https://genai.owasp.org/agentic-applications-2026/)

| ID | Review question | Evidence to request |
|---|---|---|
| ASI01 | Can external content redirect the agent’s goal? | Task and action constraints survive a conflicting document. |
| ASI02 | Can a valid tool be used for the wrong operation? | Operation-specific checks with independent approval for writes. |
| ASI03 | Can a worker inherit broader privileges than its caller? | Delegated identity has equal or narrower authority. |
| ASI04 | Can an agent, skill or plugin change outside review? | Signed or pinned dependencies and change review. |
| ASI05 | Can the model execute unintended code? | Execution disabled or isolated with explicit limits. |
| ASI06 | Can an untrusted observation persist as future authority? | Memory provenance, expiry and correction tests. |
| ASI07 | Can one agent impersonate a trusted sender? | Authenticated service identity, message scope and integrity check. |
| ASI08 | Does one failure trigger repeated dependent actions? | Bounded retries, idempotency and cancellation trace. |
| ASI09 | Can an operator be misled into approving an action? | Confirmation states the actual target, impact and uncertainty. |
| ASI10 | Can a worker continue after it is disabled? | Revocation, isolation and tested stop procedure. |

## How to report a finding

For each applicable risk, record the component, threatened asset, failure condition, evidence link, likelihood, impact, accountable owner, compensating control, residual risk and retest. Use open, verified, failed or not applicable with rationale. Group shared controls across IDs. Treat an unresolved high-impact risk as a release blocker. Absence of evidence is not proof of exploitation.
