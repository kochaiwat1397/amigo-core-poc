# AmIgo v1 Architecture

## 1. Purpose

AmIgo is an enterprise intelligence and governed autonomy platform for decision-intensive workflows. It combines enterprise data, domain-specific AI agents, institutional memory, conflict resolution, traceability, and human approvals in one controlled system.

The implementation posture for v1 is Databricks-first, open-source-first, and portability-aware. Databricks is the initial enterprise data and model-serving anchor, but the platform must remain portable enough to migrate core runtime responsibilities to Azure or another cloud when cost, sovereignty, or operational constraints require it.

The v1 goal is narrow on purpose: support investment review with compliance gating, full traceability, and bounded autonomy.

## 2. Product Boundary

AmIgo v1 is designed to:

- Ingest structured and unstructured enterprise data relevant to investment review.
- Run investment and compliance intelligence agents against a case.
- Retrieve similar prior decisions and outcomes from institutional memory.
- Detect and adjudicate cross-agent conflicts.
- Enforce autonomy limits, approval requirements, and runtime kill switches.
- Record end-to-end execution lineage for audit, review, and reuse.

AmIgo v1 is not designed to:

- Support unrestricted autonomous execution.
- Act as a generic company-wide chatbot.
- Replace systems of record.
- Perform broad multi-domain orchestration beyond the initial use case.

## 3. Core Principles

- Decision-centric, not document-centric.
- Human-governed by default.
- Policy-aware at every step.
- Permission-aware retrieval and actioning.
- Full traceability for every recommendation and action.
- Bounded cost, latency, and autonomy.
- Reusable organizational judgment through institutional memory.
- Databricks-first without hard platform lock-in.
- Open-source orchestration and agent tooling where practical.
- Provider abstraction for models, memory, and runtime dependencies.
- Skills as reusable, governed capability units.

## 4. MVP Use Case

Primary workflow: investment opportunity review with compliance gating.

Inputs:

- Investment case details
- Internal financial data
- Relevant policy and compliance materials
- Historical similar cases
- Market or external supporting data if approved

Outputs:

- Investment recommendation
- Compliance recommendation
- Conflict summary if recommendations diverge
- Approval package for human reviewer
- Final decision record with rationale and execution trace

## 5. Platform Layers

### 5.1 Data Fabric

Responsibilities:

- Connect to source systems, with Databricks as the primary v1 analytical backend.
- Normalize incoming data.
- Track freshness, lineage, and quality.
- Resolve shared entities across systems.

v1 source categories:

- Databricks warehouse tables and views
- CRM / deal pipeline
- Financial systems synchronized into Databricks
- Policy and compliance documents
- Shared document stores
- Email or communication excerpts if explicitly approved

Implementation notes:

- Databricks is the system of analytical access for v1, not the permanent lock-in target.
- Retrieval logic should prefer warehouse-facing interfaces and avoid embedding business logic directly in Databricks-specific query code.
- Unity Catalog or equivalent governance metadata should be leveraged where available.

### 5.2 Knowledge and Semantic Layer

Responsibilities:

- Define canonical entities.
- Maintain business vocabulary.
- Support structured retrieval across records and documents.

v1 canonical entities:

- Company
- InvestmentCase
- Counterparty
- Policy
- RiskFlag
- Approval
- Decision
- Outcome

### 5.3 Domain Intelligence Layer

v1 agents:

- Investment Intelligence Agent
- Compliance Intelligence Agent

Agents are composed from reusable skills rather than built as monoliths.

Each agent must return:

- recommendation
- confidence
- evidence references
- assumptions
- constraints
- unresolved questions

Skill examples for v1:

- retrieve structured case data
- retrieve policy evidence
- summarize precedent cases
- detect compliance issues
- draft recommendation memo
- generate conflict summary

### 5.4 Institutional Memory Layer

Responsibilities:

- Persist prior cases, rationales, approvals, overrides, and outcomes.
- Retrieve similar cases for new decisions.
- Rank precedents by relevance and outcome quality.
- Invalidate or downrank stale memory when policy or context changes.

Memory tiers:

- Execution cache for active runs and low-latency state reuse
- Long-term institutional memory for cases, decisions, approvals, and outcomes
- Graph-like relationship storage for entities, policies, precedents, conflicts, and outcomes

### 5.5 Conflict Resolution Layer

Responsibilities:

- Detect disagreement between agent outputs.
- Classify conflict type.
- Apply deterministic policy precedence where possible.
- Produce a structured adjudication summary.
- Route unresolved cases to HITL review.

v1 conflict types:

- Policy block
- Risk tolerance mismatch
- Missing evidence
- Contradictory source data
- Confidence gap

### 5.6 Traceability and Assurance Layer

Responsibilities:

- Record all execution steps.
- Link outputs to sources, policies, models, and tools used.
- Expose operational telemetry for cost, latency, and usage.

### 5.7 Autonomy Governance and Runtime Control

Responsibilities:

- Determine allowed autonomy level per case.
- Apply budgets and SLA constraints.
- Govern which skills, tools, and model providers are allowed for a given case.
- Stop, pause, downgrade, or reroute runs when guardrails trip.

v1 supported autonomy levels:

- L0: assist only
- L1: recommend, human approval required
- L2: draft downstream action, human executes

### 5.8 Decision Workflow Layer

Responsibilities:

- Route approvals.
- Enforce segregation of duties.
- Capture overrides and comments.
- Trigger downstream actions after approval.

### 5.9 Experience Layer

v1 surfaces:

- Analyst workspace
- Approval inbox
- Case review page
- Conflict review panel
- Memory explorer
- Governance admin console

### 5.10 Portability and Provider Abstraction Layer

Responsibilities:

- Isolate Databricks-specific, Azure-specific, and future provider-specific concerns behind internal interfaces.
- Keep model invocation, memory access, and workflow runtime swappable within reason.
- Prevent core business logic from depending directly on a single cloud vendor API.

Abstraction targets:

- model gateway
- memory store interfaces
- storage and retrieval adapters
- workflow runtime integration points

## 6. Service Boundaries

### 6.1 Databricks Access Service

Responsibilities:

- Read governed enterprise data from Databricks tables, views, and approved indexes.
- Encapsulate Databricks-specific access patterns for the rest of the platform.
- Support migration by exposing warehouse access through internal contracts instead of direct app coupling.

Key outputs:

- source records
- access metadata
- lineage metadata

### 6.2 Connector Service

Responsibilities:

- Ingest or sync non-warehouse sources into the broader platform ecosystem.
- Schedule connector jobs for documents and approved auxiliary systems.
- Emit normalized records and ingestion events.

Key outputs:

- source records
- ingestion metadata
- lineage metadata

### 6.3 Entity and Semantic Service

Responsibilities:

- Canonicalize entities.
- Manage semantic mappings.
- Resolve duplicates across systems.

Key outputs:

- canonical entity records
- semantic links
- resolution confidence

### 6.4 Retrieval Service

Responsibilities:

- Permission-aware retrieval across Databricks-backed structured records and document indexes.
- Hybrid search over metadata, text, and vector similarity.
- Package evidence for agent consumption.

### 6.5 Skill Registry Service

Responsibilities:

- Register reusable skills and their versions.
- Store metadata about allowed inputs, outputs, policies, and autonomy constraints.
- Support composition of domain agents from approved skills.

### 6.6 Skill and Agent Runtime

Responsibilities:

- Run case workflows using a stateful orchestration engine.
- Compose domain agents from reusable skills.
- Pause on HITL checkpoints and resume safely.
- Intercept guardrail and policy events during execution.

Implementation direction:

- Use LangGraph as the default orchestration runtime for v1.
- Use LangChain selectively for integrations where it reduces implementation effort.
- Keep AmIgo-owned interfaces around orchestration and skills so the product is not framework-locked.

### 6.7 Model Gateway Service

Responsibilities:

- Route model calls through a provider abstraction layer.
- Select models by task type, budget, latency target, and sovereignty requirements.
- Support fallback between Databricks endpoints and Azure Foundry endpoints.
- Emit model usage telemetry for traceability and guardrail enforcement.

Implementation direction:

- Use LiteLLM or an equivalent gateway abstraction for v1.

### 6.8 Execution Cache Service

Responsibilities:

- Store active run context, recent retrieval state, and low-latency execution artifacts.
- Support resumable execution without treating cache as the source of truth.

### 6.9 Long-Term Memory Service

Responsibilities:

- Store durable case history, decisions, approvals, outcomes, and reusable precedents.
- Retrieve precedent candidates and rank them using case features and outcomes.

### 6.10 Graph Memory Service

Responsibilities:

- Persist relationship-centric memory across entities, policies, cases, approvals, and outcomes.
- Support traversal and graph-like reasoning for conflict and precedent analysis.

### 6.11 Conflict Resolver Service

Responsibilities:

- Compare agent outputs.
- Apply precedence policies.
- Produce a final adjudication object.

### 6.12 Policy and Autonomy Service

Responsibilities:

- Evaluate autonomy eligibility.
- Apply policy version rules.
- Determine required approvals, allowed skills, allowed tools, and allowed model providers.

### 6.13 Runtime Guardrail Service

Responsibilities:

- Monitor token usage, cost, latency, retries, and branch expansion.
- Trigger hard stop, soft pause, model fallback, or mode downgrade.

### 6.14 Approval Workflow Service

Responsibilities:

- Create approval tasks.
- Track status and SLA.
- Persist human comments, rejections, and overrides.

### 6.15 Execution Ledger Service

Responsibilities:

- Persist traceability records for every run.
- Store provider, model, tool, skill, policy, and runtime metrics.
- Support audit and operational inspection.

### 6.16 Case API Service

Responsibilities:

- Expose app-facing APIs.
- Serve the web UI.
- Coordinate reads across services for case views and dashboards.

## 7. Data Model

### 7.1 Primary Domain Objects

- `InvestmentCase`
- `SkillDefinition`
- `Recommendation`
- `Evidence`
- `Conflict`
- `Approval`
- `Decision`
- `Outcome`
- `Policy`
- `RiskFlag`
- `Precedent`

### 7.2 Traceability Objects

- `ExecutionRun`
- `AgentStep`
- `SkillInvocation`
- `ToolInvocation`
- `ModelUsage`
- `PolicyEvaluation`
- `LatencyRecord`
- `CostRecord`
- `InterventionRecord`
- `ActionRecord`

### 7.3 Example Object Sketches

`InvestmentCase`

- `id`
- `title`
- `status`
- `requester_id`
- `business_unit`
- `risk_tier`
- `autonomy_level_requested`
- `autonomy_level_granted`
- `created_at`
- `updated_at`

`Recommendation`

- `id`
- `case_id`
- `agent_type`
- `recommendation`
- `confidence`
- `summary`
- `constraints`
- `assumptions`
- `created_at`

`SkillDefinition`

- `id`
- `name`
- `version`
- `category`
- `description`
- `allowed_autonomy_levels`
- `allowed_providers`
- `status`

`Conflict`

- `id`
- `case_id`
- `type`
- `severity`
- `status`
- `blocking`
- `summary`
- `resolution_mode`

`Approval`

- `id`
- `case_id`
- `approver_id`
- `status`
- `decision`
- `comment`
- `decided_at`

`ExecutionRun`

- `id`
- `case_id`
- `status`
- `started_at`
- `ended_at`
- `requested_autonomy_level`
- `granted_autonomy_level`
- `primary_model_provider`
- `total_tokens`
- `total_cost_usd`
- `total_latency_ms`

## 8. API Shape

These are product-facing APIs, not internal RPC definitions.

### 8.1 Cases

- `POST /api/cases`
- `GET /api/cases`
- `GET /api/cases/:id`
- `POST /api/cases/:id/submit`

### 8.2 Recommendations and Skills

- `GET /api/cases/:id/recommendations`
- `POST /api/cases/:id/rerun-agent`
- `GET /api/skills`
- `GET /api/skills/:id`

### 8.3 Conflict and Resolution

- `GET /api/cases/:id/conflict`
- `POST /api/cases/:id/resolve`

### 8.4 Approvals

- `GET /api/approvals`
- `POST /api/approvals/:id/approve`
- `POST /api/approvals/:id/reject`
- `POST /api/approvals/:id/request-more-info`

### 8.5 Memory

- `GET /api/cases/:id/precedents`
- `GET /api/precedents/:id`

### 8.6 Traceability

- `GET /api/cases/:id/executions`
- `GET /api/executions/:id`
- `GET /api/executions/:id/steps`

### 8.7 Governance

- `GET /api/governance/policies`
- `POST /api/governance/policies`
- `GET /api/governance/budgets`
- `GET /api/governance/model-routing`
- `POST /api/governance/kill-switch`

## 9. Runtime Guardrails

v1 guardrails:

- Max tokens per execution run
- Max dollar cost per run
- Max end-to-end latency per run
- Max retries per agent step
- Max fanout per case
- Allowed model provider set per case
- Allowed skill set per case
- Required approval presence before downstream action
- Hard block when compliance policy precedence applies

Guardrail actions:

- `STOP`
- `PAUSE_FOR_APPROVAL`
- `DOWNGRADE_AUTONOMY`
- `SWITCH_MODEL_TIER`
- `SWITCH_PROVIDER`
- `ROUTE_TO_HUMAN`

## 10. Decision Flow

1. Analyst creates an investment case.
2. Databricks access and retrieval services gather relevant case data and policy context.
3. Policy and autonomy service determines allowed autonomy level, approved skills, approved providers, and attached budgets.
4. Skill and agent runtime runs investment and compliance agents using approved reusable skills.
5. Execution cache, long-term memory, and graph memory services provide current context and similar prior cases.
6. Conflict resolver checks for blocking or material disagreement.
7. Model gateway routes requests to Databricks endpoints or Azure Foundry based on policy and task requirements.
8. Runtime guardrail service evaluates live cost, latency, provider usage, and policy thresholds.
9. Approval workflow service routes the case if human review is required.
10. Final decision is recorded.
11. Execution ledger stores the full trace.
12. Outcome data later updates the precedent quality of the case.

## 11. UI Surfaces

### 11.1 Analyst Workspace

- Create and manage cases
- Review recommendations and evidence
- Inspect similar precedents
- Track case status

### 11.2 Approval Inbox

- View pending approvals
- Review blocking issues and rationale
- Approve, reject, or request more information

### 11.3 Case Review Page

- Case summary
- Agent recommendations
- Conflict state
- Approval status
- Traceability timeline

### 11.4 Memory Explorer

- Search prior cases
- Compare rationales and outcomes
- Review reusable precedents

### 11.5 Governance Console

- Manage policies
- Configure autonomy levels
- Configure skill eligibility
- Configure model routing policy across Databricks and Azure Foundry
- Set cost, token, and latency thresholds
- Trigger emergency kill switch
- Inspect model and workflow usage

## 12. Non-Functional Requirements

- Strict RBAC and future-ready ABAC
- Tenant isolation
- Immutable audit trail for decisions and interventions
- Encryption in transit and at rest
- Model/version traceability
- Provider portability boundaries
- Source citation retention
- Retention and deletion controls
- Observability across app, workflows, and model usage
- SLA-aware workflow execution

## 13. Recommended Technical Stack

- Frontend: Next.js
- Backend API: TypeScript or Python
- Data warehouse and initial analytical backbone: Databricks
- Agent runtime: LangGraph
- Agent integration library: LangChain where useful, not as the product boundary
- Model gateway: LiteLLM
- Primary model backends: Databricks endpoints and Azure Foundry
- Workflow engine for durable approvals and long-running workflows: Temporal
- Policy engine: OPA
- Primary database: Postgres
- Execution cache: Redis
- Vector search: pgvector initially
- Graph memory: Neo4j or relational graph patterns in v1 if scope must stay tight
- Object storage: S3-compatible or cloud-native equivalent
- Event bus: Kafka or managed equivalent
- Auth: OIDC/SAML with enterprise SSO
- Observability: OpenTelemetry plus metrics/logging backend

## 14. Delivery Plan

### Phase 1

- Case intake and analyst UI
- Databricks access layer and retrieval
- Skill registry
- LangGraph-based investment and compliance agents
- LiteLLM model gateway with Databricks endpoint support
- Approval workflow
- Execution ledger

### Phase 2

- Tiered memory implementation
- Conflict review UI
- Governance console
- Cost/token/latency/provider guardrails
- Azure Foundry model routing support

### Phase 3

- Better precedent ranking using outcomes
- Expanded autonomy controls
- More source integrations
- Additional domain agents
- Stronger cloud portability paths for selected services

## 15. Open Decisions

- Whether to introduce Neo4j in v1 or keep graph-like relations in Postgres first.
- Whether external market data is mandatory for the first use case.
- Which approval rules are global versus business-unit specific.
- Which model routing policy is acceptable for cost control and sovereignty in production.
- Whether memory retrieval should include rejected cases by default or only approved precedents.
