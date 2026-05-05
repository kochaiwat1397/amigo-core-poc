# AmIgo V2 Metamodel

## 1. Purpose

This document defines the formal metamodel for AmIgo V2 so the platform hierarchy can be represented consistently in architecture, data modeling, governance, and runtime execution.

The metamodel follows this formal structure:

`Platform -> Domain -> Capability -> Agent -> Skill -> Tool Interface -> Knowledge Source`

The traceability extension is:

`Platform -> Domain -> Capability -> Agent -> Skill -> Tool Interface -> Knowledge Source -> Output -> Approval -> Outcome`

## 2. Core Object Types

### 2.1 Platform

Represents the enterprise-wide decision intelligence system.

Required fields:

- `platform_id`
- `name`
- `version`
- `description`
- `status`

### 2.2 Domain

Represents a stable enterprise function or decision area.

Required fields:

- `domain_id`
- `platform_id`
- `name`
- `description`
- `owner_role`
- `status`

### 2.3 Capability

Represents a reusable business or platform capability.

Required fields:

- `capability_id`
- `domain_id`
- `name`
- `capability_type`
- `description`
- `business_owner`
- `policy_owner`
- `priority`
- `status`

Allowed `capability_type` values:

- `core`
- `use_case`

### 2.4 Agent

Represents a bounded execution role inside a capability.

Required fields:

- `agent_id`
- `capability_id`
- `name`
- `role`
- `description`
- `allowed_autonomy_levels`
- `status`

### 2.5 Skill

Represents a reusable unit of executable capability.

Required fields:

- `skill_id`
- `name`
- `version`
- `skill_class`
- `description`
- `domain_pack`
- `allowed_autonomy_levels`
- `allowed_providers`
- `status`

### 2.6 ToolInterface

Represents a callable execution dependency used by a skill.

Required fields:

- `tool_interface_id`
- `name`
- `interface_type`
- `provider`
- `description`
- `status`

Example `interface_type` values:

- `mcp`
- `internal_api`
- `warehouse_adapter`
- `model_gateway`
- `graph_adapter`
- `workflow_api`

### 2.7 KnowledgeSource

Represents a governed source of context or evidence.

Required fields:

- `knowledge_source_id`
- `name`
- `source_type`
- `system`
- `location_ref`
- `sensitivity_level`
- `description`
- `status`

Example `source_type` values:

- `warehouse_table`
- `warehouse_view`
- `document_repository`
- `institutional_memory`
- `graph_memory`
- `external_reference`

### 2.8 Output

Represents a decision-relevant artifact produced by execution.

Required fields:

- `output_id`
- `execution_run_id`
- `capability_id`
- `agent_id`
- `output_type`
- `summary`
- `status`
- `created_at`

### 2.9 Approval

Represents a human or policy approval record.

Required fields:

- `approval_id`
- `output_id`
- `approver_role`
- `decision`
- `comment`
- `approved_at`
- `status`

### 2.10 Outcome

Represents the realized result of a decision.

Required fields:

- `outcome_id`
- `capability_id`
- `output_id`
- `outcome_type`
- `summary`
- `measured_at`
- `status`

### 2.11 ExecutionRun

Represents an auditable run of a capability workflow.

Required fields:

- `execution_run_id`
- `platform_id`
- `domain_id`
- `capability_id`
- `status`
- `requested_autonomy_level`
- `granted_autonomy_level`
- `started_at`
- `ended_at`
- `total_tokens`
- `total_cost_usd`
- `total_latency_ms`

### 2.12 SkillInvocation

Represents a concrete use of a skill in a run.

Required fields:

- `skill_invocation_id`
- `execution_run_id`
- `agent_id`
- `skill_id`
- `status`
- `started_at`
- `ended_at`
- `token_count`
- `cost_usd`
- `latency_ms`

### 2.13 ToolInvocation

Represents a concrete use of a tool interface by a skill.

Required fields:

- `tool_invocation_id`
- `skill_invocation_id`
- `tool_interface_id`
- `status`
- `started_at`
- `ended_at`
- `cost_usd`
- `latency_ms`

### 2.14 KnowledgeAccess

Represents access to a knowledge source during execution.

Required fields:

- `knowledge_access_id`
- `tool_invocation_id`
- `knowledge_source_id`
- `access_mode`
- `access_reason`
- `status`
- `accessed_at`

## 3. Relationship Model

Primary relationships:

- `Platform has many Domains`
- `Domain has many Capabilities`
- `Capability has many Agents`
- `Agent uses many Skills`
- `Skill calls many ToolInterfaces`
- `ToolInterface accesses many KnowledgeSources`
- `ExecutionRun belongs to Platform, Domain, and Capability`
- `ExecutionRun has many SkillInvocations`
- `SkillInvocation has many ToolInvocations`
- `ToolInvocation has many KnowledgeAccess records`
- `ExecutionRun produces Outputs`
- `Output may require Approvals`
- `Output may lead to Outcomes`

## 4. Cardinality Reference

- `Platform 1 -> N Domain`
- `Domain 1 -> N Capability`
- `Capability 1 -> N Agent`
- `Agent N -> N Skill`
- `Skill N -> N ToolInterface`
- `ToolInterface N -> N KnowledgeSource`
- `ExecutionRun 1 -> N SkillInvocation`
- `SkillInvocation 1 -> N ToolInvocation`
- `ToolInvocation 1 -> N KnowledgeAccess`
- `ExecutionRun 1 -> N Output`
- `Output 0 -> N Approval`
- `Output 0 -> N Outcome`

## 5. Governance Attributes

These attributes should be supported across multiple object types:

- `owner_role`
- `policy_tags`
- `sensitivity_level`
- `allowed_autonomy_levels`
- `allowed_providers`
- `traceability_level`
- `status`
- `effective_from`
- `effective_to`

## 6. Minimal Logical Schema

Recommended logical tables or collections:

- `platforms`
- `domains`
- `capabilities`
- `agents`
- `skills`
- `agent_skill_map`
- `skill_tool_interface_map`
- `tool_interfaces`
- `tool_interface_knowledge_source_map`
- `knowledge_sources`
- `execution_runs`
- `skill_invocations`
- `tool_invocations`
- `knowledge_accesses`
- `outputs`
- `approvals`
- `outcomes`

## 7. Example Instance

### 7.1 Business Structure

- `Platform`
  - `AmIgo V2`
- `Domain`
  - `Finance`
- `Capability`
  - `Budget and Resource Allocation Intelligence`
- `Agent`
  - `Finance Allocation Agent`
- `Skills`
  - `retrieve_kpi_context`
  - `compare_options`
  - `generate_approval_memo`
- `ToolInterfaces`
  - `Databricks Access MCP`
  - `LiteLLM Gateway API`
- `KnowledgeSources`
  - `finance.actuals_monthly`
  - `institutional_memory.budget_precedents`

### 7.2 Traceability Structure

- `ExecutionRun`
  - run for a finance allocation case
- `SkillInvocation`
  - `compare_options`
- `ToolInvocation`
  - `LiteLLM Gateway API`
- `KnowledgeAccess`
  - `finance.actuals_monthly`
- `Output`
  - allocation recommendation
- `Approval`
  - CFO approval
- `Outcome`
  - realized budget reallocation impact

## 8. Suggested Serialization Shape

Illustrative JSON shape:

```json
{
  "platform": "AmIgo V2",
  "domain": "Finance",
  "capability": {
    "name": "Budget and Resource Allocation Intelligence",
    "type": "use_case"
  },
  "agent": "Finance Allocation Agent",
  "skills": [
    "retrieve_kpi_context",
    "compare_options",
    "generate_approval_memo"
  ],
  "tool_interfaces": [
    "Databricks Access MCP",
    "LiteLLM Gateway API"
  ],
  "knowledge_sources": [
    "finance.actuals_monthly",
    "institutional_memory.budget_precedents"
  ]
}
```

## 9. Final Recommendation

Use this metamodel as the formal source of truth for:

- architecture diagrams
- capability registry
- skill registry
- runtime traceability records
- governance controls
- future implementation schemas
