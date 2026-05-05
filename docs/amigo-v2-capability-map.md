# AmIgo V2 Capability Map

## 1. Purpose

This document defines the capability map for AmIgo V2 using the formal hierarchy:

`AmIgo Platform -> Domain -> Capability`

The goal is to show:

- which domains AmIgo V2 supports
- which capabilities are shared across the platform
- which capabilities are domain-specific use cases
- which capabilities should be prioritized first

## 2. Platform Scope

Platform:

- `AmIgo V2`

Platform mission:

- provide decision intelligence for corporate HQ and BU leadership
- unify cross-functional context for major decisions
- preserve institutional memory
- resolve recommendation conflicts
- enforce governance, traceability, and approval controls

## 3. Capability Types

AmIgo V2 capabilities are divided into two types:

- `Core Capability`
- `Use-Case Capability`

### 3.1 Core Capability

Shared capabilities invoked by many or all domains.

### 3.2 Use-Case Capability

Business-facing decision workflows inside one or more domains.

## 4. Core Capability Map

These capabilities are platform-wide and should be treated as mandatory shared building blocks.

### 4.1 Retrieval and Context

- `Permission-Aware Retrieval`
- `Entity and Semantic Context`
- `Enterprise KPI Context`
- `Policy and Control Context`

### 4.2 Decision and Reasoning

- `Recommendation Aggregation`
- `Conflict Resolution`
- `Option Comparison`
- `Confidence and Uncertainty Scoring`

### 4.3 Memory

- `Execution Cache`
- `Institutional Memory`
- `Precedent Retrieval`
- `Outcome Feedback Memory`
- `Graph Relationship Memory`

### 4.4 Governance

- `Autonomy Governance`
- `Approval Workflow`
- `Segregation of Duties`
- `Skill Eligibility Control`
- `Provider and Model Routing`
- `Runtime Guardrails`

### 4.5 Traceability

- `Execution Ledger`
- `Policy Evaluation Trace`
- `Skill Invocation Trace`
- `Approval and Override Trace`
- `Cost, Token, and Latency Trace`

## 5. Domain Capability Map

### 5.1 Finance Domain

Domain objective:

- support capital, budget, margin, performance, and funding decisions

Use-case capabilities:

- `Budget and Resource Allocation Intelligence`
- `Capital Allocation and Capex Prioritization`
- `Financial Performance Variance Intelligence`
- `Funding and Liquidity Decision Intelligence`

Priority:

- highest priority

### 5.2 HR Domain

Domain objective:

- support workforce, organization, and leadership decisions

Use-case capabilities:

- `Workforce and Organization Decision Intelligence`
- `Headcount Planning Intelligence`
- `Succession and Critical Role Intelligence`
- `Workforce Redeployment Intelligence`

Priority:

- high priority

### 5.3 Compliance Domain

Domain objective:

- support policy interpretation, exceptions, and control-sensitive decisions

Use-case capabilities:

- `Compliance and Policy Exception Intelligence`
- `Regulatory Change Impact Intelligence`
- `Control Breakdown Escalation Intelligence`
- `Approval Constraint Intelligence`

Priority:

- highest priority

### 5.4 ESG Domain

Domain objective:

- support sustainability, reporting, and commitment tradeoff decisions

Use-case capabilities:

- `ESG and Corporate Commitments Intelligence`
- `Supplier ESG Exposure Intelligence`
- `ESG Remediation Prioritization`
- `Sustainability Target Variance Intelligence`

Priority:

- medium-high priority

### 5.5 Risk Domain

Domain objective:

- support enterprise risk visibility and intervention decisions

Use-case capabilities:

- `Enterprise Risk and Early Warning Intelligence`
- `Concentration Risk Intelligence`
- `Operational Risk Escalation Intelligence`
- `Third-Party Risk Intervention Intelligence`

Priority:

- highest priority

### 5.6 Strategy Domain

Domain objective:

- support strategic planning, initiative review, and executive tradeoff decisions

Use-case capabilities:

- `Executive Decision Briefing`
- `Strategic Initiative Governance`
- `Scenario and Tradeoff Intelligence`
- `Transformation Portfolio Intelligence`

Priority:

- highest priority

### 5.7 Procurement Domain

Domain objective:

- support sourcing, vendor, and commercial approval decisions

Use-case capabilities:

- `Procurement and Third-Party Decision Intelligence`
- `Vendor Concentration Intelligence`
- `Sourcing Tradeoff Intelligence`
- `Supplier Compliance and ESG Screening`

Priority:

- medium-high priority

### 5.8 Business Unit Performance Domain

Domain objective:

- support BU leader decisions on performance, intervention, and escalation

Use-case capabilities:

- `Performance Intervention Intelligence`
- `Business Unit Recovery Intelligence`
- `Growth Versus Risk Tradeoff Intelligence`
- `Initiative Execution Intelligence`

Priority:

- highest priority

## 6. Cross-Domain Capabilities

Some use-case capabilities span multiple domains and should be modeled as cross-domain capabilities even if one domain owns them operationally.

Examples:

- `Executive Decision Briefing`
  - Primary domain: Strategy
  - Contributing domains: Finance, Compliance, HR, ESG, Risk, BU Performance

- `Budget and Resource Allocation Intelligence`
  - Primary domain: Finance
  - Contributing domains: Strategy, HR, Risk, Compliance, BU Performance

- `Compliance and Policy Exception Intelligence`
  - Primary domain: Compliance
  - Contributing domains: Finance, Legal, Procurement, BU Performance

- `Performance Intervention Intelligence`
  - Primary domain: Business Unit Performance
  - Contributing domains: Finance, HR, Risk, Compliance, Strategy

## 7. Recommended First-Wave Capability Set

The first wave should optimize for executive relevance, strong core reuse, and measurable business value.

### 7.1 Wave 1 Use-Case Capabilities

- `Executive Decision Briefing`
- `Budget and Resource Allocation Intelligence`
- `Compliance and Policy Exception Intelligence`
- `Performance Intervention Intelligence`

### 7.2 Wave 1 Core Dependencies

- `Permission-Aware Retrieval`
- `Institutional Memory`
- `Conflict Resolution`
- `Approval Workflow`
- `Autonomy Governance`
- `Execution Ledger`
- `Provider and Model Routing`
- `Runtime Guardrails`

## 8. Capability Prioritization Logic

Prioritize capabilities using these criteria:

- executive or BU-head relevance
- cross-functional complexity
- financial consequence
- regulatory consequence
- repeatability of decisions
- strength of institutional memory reuse
- need for traceability and approval controls

## 9. Capability Ownership Model

Each capability should have:

- `Business Owner`
- `Policy Owner`
- `Operational Owner`
- `Technical Owner`

Example:

- `Budget and Resource Allocation Intelligence`
  - Business Owner: CFO
  - Policy Owner: Finance Governance
  - Operational Owner: FP&A leadership
  - Technical Owner: AmIgo platform team

## 10. Final View

The capability map should be read as:

- `AmIgo V2` provides shared core capabilities
- each domain consumes those core capabilities
- each domain exposes its own decision intelligence use cases
- cross-domain executive decisions are assembled from domain capabilities rather than built as isolated apps
