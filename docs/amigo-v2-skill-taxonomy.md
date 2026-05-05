# AmIgo V2 Skill Taxonomy

## 1. Purpose

This document defines the AmIgo V2 skill taxonomy using the formal hierarchy:

`Capability -> Agent -> Skill`

The goal is to distinguish:

- shared core skills
- domain-common skills
- use-case-specific skills
- governance and traceability skills

## 2. Skill Design Principles

Every skill should be:

- reusable
- modular
- versioned
- policy-aware
- independently testable
- traceable in execution records
- provider-agnostic where practical

## 3. Skill Classes

Skills are grouped into six classes:

- `Context Skills`
- `Analysis Skills`
- `Decision Skills`
- `Governance Skills`
- `Traceability Skills`
- `Domain Skills`

## 4. Core Skill Taxonomy

These skills should be available across many or all domains.

### 4.1 Context Skills

- `retrieve_entity_context`
- `retrieve_kpi_context`
- `retrieve_organizational_context`
- `retrieve_policy_context`
- `retrieve_control_context`
- `retrieve_prior_precedents`
- `retrieve_related_cases`
- `retrieve_graph_relationships`

### 4.2 Analysis Skills

- `summarize_evidence`
- `identify_missing_evidence`
- `compare_options`
- `detect_contradictions_across_sources`
- `score_risk_signals`
- `score_confidence`
- `score_uncertainty`
- `classify_conflict_type`

### 4.3 Decision Skills

- `generate_decision_brief`
- `generate_executive_summary`
- `generate_approval_memo`
- `produce_conditions_to_proceed`
- `recommend_escalation_path`
- `draft_action_package`

### 4.4 Governance Skills

- `evaluate_policy_compliance`
- `check_autonomy_eligibility`
- `check_skill_eligibility`
- `check_provider_eligibility`
- `enforce_runtime_budget_limits`
- `check_required_approvals`
- `apply_conflict_precedence_rules`

### 4.5 Traceability Skills

- `write_execution_trace`
- `write_skill_invocation_trace`
- `write_decision_rationale`
- `write_approval_trace`
- `attach_citations`
- `register_outcome_feedback`

## 5. Domain Skill Packs

These skills are domain-specific and should be grouped into reusable packs.

### 5.1 Finance Skill Pack

- `analyze_budget_variance`
- `prioritize_allocations`
- `estimate_capex_return`
- `assess_margin_impact`
- `assess_liquidity_constraint`
- `model_financial_tradeoffs`

### 5.2 HR Skill Pack

- `analyze_headcount_capacity`
- `assess_workforce_redeployment`
- `assess_org_change_impact`
- `assess_succession_risk`
- `detect_critical_role_gap`
- `model_workforce_tradeoffs`

### 5.3 Compliance Skill Pack

- `classify_exception_type`
- `map_regulatory_exposure`
- `detect_policy_breach`
- `assess_control_sensitivity`
- `compare_exception_to_precedent`
- `propose_compliance_conditions`

### 5.4 ESG Skill Pack

- `map_commitment_obligations`
- `assess_esg_variance`
- `assess_supplier_esg_exposure`
- `identify_remediation_options`
- `model_esg_tradeoffs`

### 5.5 Risk Skill Pack

- `detect_control_breakdown_patterns`
- `assess_concentration_risk`
- `assess_operational_exposure`
- `assess_third_party_risk`
- `estimate_risk_escalation_priority`

### 5.6 Strategy Skill Pack

- `synthesize_executive_tradeoffs`
- `summarize_strategic_implications`
- `compare_scenarios`
- `assess_initiative_alignment`
- `prioritize_transformation_actions`

### 5.7 Procurement Skill Pack

- `assess_vendor_concentration_risk`
- `assess_sourcing_tradeoffs`
- `assess_supplier_compliance_exposure`
- `assess_supplier_esg_exposure`
- `compare_vendor_precedents`

### 5.8 BU Performance Skill Pack

- `diagnose_performance_drivers`
- `propose_intervention_scenarios`
- `estimate_intervention_impact`
- `detect_execution_blockers`
- `assess_growth_risk_tradeoff`

## 6. Use-Case Skill Composition

Use cases should compose a stable subset of core skills plus a smaller domain pack.

### 6.1 Executive Decision Briefing

Core skills:

- `retrieve_kpi_context`
- `retrieve_policy_context`
- `retrieve_prior_precedents`
- `compare_options`
- `generate_decision_brief`
- `write_decision_rationale`

Domain skills:

- `synthesize_executive_tradeoffs`
- `summarize_strategic_implications`

### 6.2 Budget and Resource Allocation Intelligence

Core skills:

- `retrieve_kpi_context`
- `compare_options`
- `score_risk_signals`
- `generate_approval_memo`

Domain skills:

- `analyze_budget_variance`
- `prioritize_allocations`
- `model_financial_tradeoffs`

### 6.3 Compliance and Policy Exception Intelligence

Core skills:

- `retrieve_policy_context`
- `retrieve_prior_precedents`
- `evaluate_policy_compliance`
- `produce_conditions_to_proceed`
- `recommend_escalation_path`

Domain skills:

- `classify_exception_type`
- `map_regulatory_exposure`
- `compare_exception_to_precedent`

### 6.4 Performance Intervention Intelligence

Core skills:

- `retrieve_kpi_context`
- `detect_contradictions_across_sources`
- `compare_options`
- `generate_decision_brief`

Domain skills:

- `diagnose_performance_drivers`
- `propose_intervention_scenarios`
- `estimate_intervention_impact`

## 7. Skill Governance Model

Each skill should carry the following metadata:

- `skill_id`
- `name`
- `version`
- `skill_class`
- `domain_pack`
- `description`
- `allowed_autonomy_levels`
- `allowed_providers`
- `required_tool_interfaces`
- `required_knowledge_sources`
- `policy_tags`
- `traceability_level`
- `status`

## 8. Skill Reuse Rules

Rules:

- prefer core skills before creating a new domain skill
- prefer domain pack extension before creating a use-case-only skill
- create a new skill only when behavior cannot be expressed through existing skill composition
- every new skill must declare tool and knowledge dependencies
- every production skill must emit trace records

## 9. Traceability Model

Each execution should be able to answer:

- which agent invoked the skill
- why the skill was invoked
- which inputs were passed
- which tool interfaces were called
- which knowledge sources were accessed
- which output the skill produced
- what cost and latency the skill consumed

## 10. Final View

The taxonomy should be used to keep AmIgo V2 modular:

- core skills stay shared
- domain skills stay grouped into packs
- use cases stay assembled, not hard-coded
- governance and traceability stay attached to every skill
