# Free AI Security Review

Prepared by Ashish Srivastava · Independent vCISO advisory
Source baseline reviewed: 5 December 2026

Before a copilot reads sensitive records or an agent takes business actions, understand what it can access, disclose and change. Review one GenAI, RAG or tool-using agent workflow and leave with prioritized security and governance decisions.

## Decision for leadership

Can this AI use case operate within approved data and action boundaries—and what evidence is needed before it scales?

## Free scope

One AI use case · up to 2 tool integrations · architecture review and up to 6 synthetic test cases where a test environment is supplied

No assessment fee and no obligation to purchase further work. Scope and scheduling are confirmed before kickoff. Proposed report target: 5–7 business days after the agreed inputs are complete. This is a scheduling target, not a guaranteed service-level commitment.

## You receive

### AI data and authority map

A scoped picture of users, tenants, prompts, model providers, retrieval stores, tools, secrets, logs and human approvals.

### Threat and governance register

Prioritized injection, disclosure, authorization, supplier and operating risks, linked to owners, current controls and missing evidence.

### Bounded test and evidence pack

Up to six synthetic cases with expected behavior, observations, model / prompt version and limitations. Without a test environment, these are proposed cases, clearly marked unexecuted.

### Executive release decision brief

A launch / restrict / investigate recommendation for the reviewed scope, a 30 / 60 / 90-day action plan, release gates and evidence needed for a retest.

## Review coverage

### Prompt injection and untrusted content

Trace instructions arriving through users, documents, search results, email and tool responses. Evaluate whether untrusted content can change business authority or request sensitive disclosure. Do not rely on a system prompt as an authorization boundary.

### RAG and tenant separation

Review ingestion provenance, document access control, retrieval-time filtering, citations, deleted / changed records and cross-user isolation. Apply access policy before retrieval and enforce it beyond the model’s natural-language instructions.

### Tools, agents and excessive agency

Review tool allowlists, argument validation, server-side authorization, delegated user context, action limits and approvals for consequential actions. Include loop / budget limits, timeouts and safe failure when dependencies are unavailable.

### Privacy, secrets and provider use

Map personal information, secrets, prompts, embeddings, logs and provider retention / training terms for the selected configuration. Identify minimization, redaction and access controls before sending data to a model; check residual leakage with synthetic examples.

### Output quality and downstream handling

Review schema validation, grounded answers, source attribution, abstention and safe handling of model output. A valid JSON schema verifies structure, not truth, policy compliance or permission to execute an action.

### Governance and change control

Name a use-case owner, risk acceptance authority and operator. Review model / data / prompt versions, evaluations, approval records, traceability, incident routing, kill switch and rollback. Assess human oversight and supplier changes as operating controls.

## Inputs

- A use-case summary, deployment and data-flow diagram, business owner and intended user / tenant boundaries.
- Redacted tool definitions, authorization rules, retrieval / logging policies, model-provider configuration and any existing evaluation results.
- An owned non-production environment with synthetic data if you want observed tests. No live customer prompts, proprietary document corpus or secrets are required.

## Scope boundary

The free scope excludes exhaustive red teaming, fine-tuning, model certification, a full privacy / regulatory audit and production exploitation. If no executable environment is provided, the report states “design review” and does not claim tested defenses. Six passing cases do not establish an attack-success rate for the real world.

## Proposed next 90 days (implementation is outside the free assessment)

### First 30 days

Confirm data and action ownership, prioritize boundary gaps and define a representative evaluation set.

### Days 31–60

Implement approved retrieval, tool, privacy and logging controls; test permitted tasks alongside adversarial cases.

### Days 61–90

Review release gates, monitoring, incident and rollback evidence; decide whether to scale, restrict or commission deeper testing.

## Evidence standard

Each finding records source, date, scope, owner and confidence. Status is evidenced, declared, confirmed gap, missing evidence, not applicable with rationale, or outside scope. A successful test is limited to the tested case and version. No client outcome is asserted in this service description.

## Start a conversation

https://cybersmeashish.github.io/assessments/ai-security/#request

Only a non-confidential summary belongs in the public GitHub collaboration request. Agree a private channel and handling terms before providing evidence. Never post credentials, personal records or undisclosed vulnerabilities.

## Primary references

- [OWASP: Top 10 for LLM Applications (2025 edition)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework and GenAI Profile](https://www.nist.gov/itl/ai-risk-management-framework)
