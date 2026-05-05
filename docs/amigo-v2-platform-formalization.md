# AmIgo V2 Platform Formalization

## 1. Purpose

This document defines a formal structural hierarchy for AmIgo V2 so the platform is traceable, modular, and easy to understand across product, architecture, governance, and implementation layers.

The main design objective is to answer these questions clearly:

- what the platform is
- which business domains it supports
- which core capabilities are shared
- which use cases are domain-specific
- which agents operate inside each use case
- which skills each agent can invoke
- which MCPs, tools, and systems a skill depends on
- which knowledge sources are used and governed

## 2. Recommended Formalization

The cleanest hierarchy is:

`AmIgo Platform -> Domain -> Capability Layer -> Agent -> Skill -> Tool Interface -> Knowledge Source`

This is slightly better than:

`AmIgo Platform -> Domain -> Core/Use Cases -> Agent -> Skills -> MCP -> Knowledge`

because `Capability Layer` gives a more explicit distinction between:

- `Core Capabilities`
- `Use-Case Capabilities`

and `Tool Interface` is more general than `MCP`, since not every callable dependency will be exposed through MCP only.

## 3. Final Structural Model

### Level 1: AmIgo Platform

This is the enterprise-wide operating system for decision intelligence.

It defines:

- platform identity
- governance model
- shared runtime
- traceability model
- autonomy policy
- provider abstraction

Example:

- `AmIgo V2`

### Level 2: Domain

A domain is a stable enterprise function or decision area.

Domains should be business-meaningful and organizationally legible.

Examples:

- `Finance`
- `HR`
- `Compliance`
- `ESG`
- `Risk`
- `Strategy`
- `Procurement`
- `Business Unit Performance`

### Level 3: Capability Layer

This layer has two types:

- `Core Capability`
- `Use-Case Capability`

#### 3.1 Core Capability

A core capability is mandatory shared platform behavior that many or all domains rely on.

Examples:

- `Institutional Memory`
- `Conflict Resolution`
- `Traceability`
- `Autonomy Governance`
- `Approval Workflow`
- `Model Routing`
- `Permission-Aware Retrieval`

#### 3.2 Use-Case Capability

A use-case capability is a business-facing decision workflow inside a domain.

Examples:

- `Budget and Resource Allocation Intelligence`
- `Compliance and Policy Exception Intelligence`
- `Performance Intervention Intelligence`
- `Workforce and Organization Decision Intelligence`
- `Executive Decision Briefing`

## 4. Why Capability Layer Is Better Than Core/Use Cases Alone

If you model the hierarchy only as `Core/Use Cases`, the traceability path becomes awkward because:

- some core elements are technical services, not business capabilities
- some use cases span multiple domains
- some governance functions are called by every use case but are not “core” in a business naming sense

`Capability Layer` solves this by making the business and technical structure more explicit:

- `Domain` tells you where the work belongs
- `Capability Layer` tells you whether it is shared or specific
- lower layers tell you how it is executed

## 5. Lower Execution Layers

### Level 4: Agent

An agent is a bounded decision actor operating inside a capability.

An agent has:

- a role
- an objective
- allowed autonomy level
- approved skills
- policy constraints
- traceability obligations

Examples:

- `Finance Allocation Agent`
- `Compliance Review Agent`
- `Executive Briefing Agent`
- `Performance Diagnosis Agent`
- `Workforce Planning Agent`

### Level 5: Skill

A skill is a reusable unit of capability invoked by an agent.

A skill should be:

- modular
- versioned
- policy-aware
- reusable
- independently testable

Examples:

- `retrieve_kpi_context`
- `retrieve_policy_context`
- `compare_options`
- `detect_policy_conflict`
- `generate_decision_brief`
- `score_risk_signals`
- `write_execution_trace`

### Level 6: Tool Interface

This is the callable execution dependency that a skill uses.

Tool interfaces may include:

- `MCP tools`
- internal APIs
- Databricks queries
- model gateway calls
- graph queries
- workflow engine calls

This is broader than `MCP` and should be the formal architecture term.

Examples:

- `Databricks Access MCP`
- `LiteLLM Gateway API`
- `Memory Retrieval API`
- `Approval Workflow API`
- `Graph Query Adapter`

### Level 7: Knowledge Source

This is the governed source of truth or contextual evidence used by a skill through a tool interface.

Knowledge sources may include:

- Databricks tables and views
- policy repositories
- document stores
- institutional memory records
- graph memory relations
- external approved reference sources

Examples:

- `finance.actuals_monthly`
- `hr.headcount_plan`
- `compliance.policy_exception_rules`
- `institutional_memory.decision_precedents`
- `graph.case_policy_entity_links`

## 6. Traceability Path

The formal traceability chain should be:

`Platform -> Domain -> Capability -> Agent -> Skill -> Tool Interface -> Knowledge Source -> Output -> Approval -> Outcome`

This is the more complete traceability model because it extends beyond knowledge access into actual decision accountability.

Example:

`AmIgo V2 -> Finance -> Budget and Resource Allocation Intelligence -> Finance Allocation Agent -> compare_options -> LiteLLM Gateway API -> finance.actuals_monthly -> allocation recommendation -> CFO approval -> budget outcome`

## 7. Recommended Naming Standard

To keep the structure readable, use these naming rules.

### 7.1 Platform

Format:

- `AmIgo V2`

### 7.2 Domain

Format:

- business function or decision area

Examples:

- `Finance`
- `HR`
- `Compliance`

### 7.3 Capability

Format:

- noun phrase ending in a business outcome or function

Examples:

- `Institutional Memory`
- `Budget and Resource Allocation Intelligence`
- `Performance Intervention Intelligence`

### 7.4 Agent

Format:

- role-oriented name ending with `Agent`

Examples:

- `Compliance Review Agent`
- `Executive Briefing Agent`

### 7.5 Skill

Format:

- verb-oriented snake case or system identifier

Examples:

- `retrieve_prior_precedents`
- `generate_approval_memo`

### 7.6 Tool Interface

Format:

- system or adapter name ending in `API`, `MCP`, `Service`, or `Adapter`

Examples:

- `Databricks Access MCP`
- `LiteLLM Gateway API`

### 7.7 Knowledge Source

Format:

- governed source identifier

Examples:

- `finance.actuals_monthly`
- `policy.exception_rules_v3`

## 8. Example Decomposition

### Example A: Compliance and Policy Exception Intelligence

- `Platform`
  - `AmIgo V2`
- `Domain`
  - `Compliance`
- `Capability`
  - `Compliance and Policy Exception Intelligence`
- `Agents`
  - `Compliance Review Agent`
  - `Business Justification Agent`
  - `Conflict Adjudication Agent`
- `Skills`
  - `retrieve_policy_context`
  - `retrieve_prior_precedents`
  - `detect_policy_conflict`
  - `produce_conditions_to_proceed`
  - `write_decision_rationale`
- `Tool Interfaces`
  - `Databricks Access MCP`
  - `Memory Retrieval API`
  - `LiteLLM Gateway API`
- `Knowledge Sources`
  - `compliance.policy_exception_rules`
  - `institutional_memory.exception_precedents`
  - `graph.policy_case_links`

### Example B: Performance Intervention Intelligence

- `Platform`
  - `AmIgo V2`
- `Domain`
  - `Business Unit Performance`
- `Capability`
  - `Performance Intervention Intelligence`
- `Agents`
  - `Performance Diagnosis Agent`
  - `Intervention Options Agent`
  - `Executive Briefing Agent`
- `Skills`
  - `retrieve_kpi_context`
  - `detect_contradictions_across_sources`
  - `compare_options`
  - `generate_decision_brief`
  - `register_outcome_feedback`
- `Tool Interfaces`
  - `Databricks Access MCP`
  - `Graph Query Adapter`
  - `LiteLLM Gateway API`
- `Knowledge Sources`
  - `finance.actuals_monthly`
  - `operations.kpi_scorecard`
  - `institutional_memory.performance_precedents`

## 9. Minimal Metamodel

If you want this represented formally in data, the main object types should be:

- `Platform`
- `Domain`
- `Capability`
- `CapabilityType`
- `Agent`
- `Skill`
- `ToolInterface`
- `KnowledgeSource`
- `ExecutionRun`
- `Approval`
- `Outcome`

Key relationships:

- `Platform has Domains`
- `Domain has Capabilities`
- `Capability uses Agents`
- `Agent invokes Skills`
- `Skill calls ToolInterfaces`
- `ToolInterface accesses KnowledgeSources`
- `ExecutionRun records Agent, Skill, ToolInterface, and KnowledgeSource usage`
- `Approval binds to Capability output`
- `Outcome closes the traceability loop`

## 10. Final Recommendation

Use this as the formal hierarchy:

`AmIgo Platform -> Domain -> Capability -> Agent -> Skill -> Tool Interface -> Knowledge Source`

Use this as the full traceability path:

`Platform -> Domain -> Capability -> Agent -> Skill -> Tool Interface -> Knowledge Source -> Output -> Approval -> Outcome`

This is the cleanest model because it is:

- understandable to business and technical stakeholders
- precise enough for implementation
- compatible with governance and audit requirements
- flexible enough for Databricks, Azure, MCPs, and future provider changes
