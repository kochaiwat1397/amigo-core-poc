# AmIgo V2 Operating Blueprint

## 1. Purpose

AmIgo V2 is a corporate HQ decision intelligence platform. It is intended for enterprise head-office functions such as Finance, HR, Compliance, ESG, Risk, Strategy, Procurement, and business unit leadership.

The design goal is not to build isolated copilots for each function. The design goal is to build a shared decision core that all HQ use cases rely on, with domain-specific use-case packs layered on top.

## 2. Product Position

AmIgo V2 helps C-level leaders and BU heads make better decisions by:

- combining signals across functions
- exposing policy, risk, and financial tradeoffs
- preserving institutional memory of prior decisions
- resolving conflict between domain recommendations
- enforcing human approval, autonomy, and traceability controls

The product shape is:

`AmIgo V2 = Core Platform + Shared Skills + Domain Use-Case Packs`

## 3. Operating Model

### 3.1 Core

The core is the reusable platform layer that every use case must call.

Core responsibilities:

- identity and access control
- case intake and workflow state
- retrieval across enterprise data
- institutional memory
- conflict resolution
- traceability and audit ledger
- autonomy governance
- model routing and provider abstraction
- approval workflow
- runtime guardrails for cost, token use, latency, and policy
- shared skill registry

### 3.2 Use Cases

Each use case adds domain logic, domain skills, domain data interpretation, domain policies, and domain workflows on top of the core.

Each use case should answer:

- what decision is being made
- who owns the decision
- what functions must contribute
- what policy or risk constraints apply
- what approvals are mandatory
- what precedent should be reused

## 4. Corporate HQ Scope

Primary HQ functions in scope:

- Finance
- HR
- Compliance
- ESG
- Risk
- Strategy
- Procurement
- Legal
- Business Unit leadership

Typical decision patterns:

- resource allocation
- policy exception handling
- headcount and organization decisions
- performance intervention
- strategic initiative review
- risk mitigation
- vendor and third-party approvals
- executive committee and board decision support

## 5. Core Platform Modules

### 5.1 Data and Retrieval Core

Shared capabilities:

- Databricks-first enterprise data access
- retrieval across structured and unstructured sources
- entity resolution
- semantic business context
- permission-aware search

### 5.2 Memory Core

Shared memory tiers:

- execution cache for active workflows
- long-term institutional memory for decisions and outcomes
- graph-like relationship memory for entities, policies, risks, approvals, and precedents

### 5.3 Decision Core

Shared decision services:

- case lifecycle management
- recommendation aggregation
- cross-functional conflict detection
- adjudication summary generation
- option comparison
- confidence and uncertainty scoring

### 5.4 Governance Core

Shared control services:

- autonomy level policy
- approval routing
- segregation of duties
- skill eligibility policy
- model routing policy
- kill switch and runtime budget controls

### 5.5 Traceability Core

Shared traceability services:

- execution ledger
- policy evaluation history
- model and tool usage history
- skill invocation lineage
- approval and override records
- cost, token, and latency telemetry

### 5.6 Skill Core

The skill core is the common capability library reused across all use cases.

Skill design principles:

- skills are modular
- skills are versioned
- skills are policy-aware
- skills are provider-agnostic where possible
- skills are reusable across domains

## 6. Shared Core Skills

These are the functions that most use cases should call.

### 6.1 Context Skills

- retrieve entity context
- retrieve KPI and trend context
- retrieve organizational context
- retrieve policy and control context
- retrieve prior cases and precedents

### 6.2 Analysis Skills

- summarize evidence
- identify missing evidence
- compare options
- score risk signals
- score confidence and uncertainty
- detect contradictions across sources

### 6.3 Decision Skills

- generate decision brief
- generate approval memo
- generate executive summary
- produce conditions to proceed
- recommend escalation path

### 6.4 Governance Skills

- evaluate policy compliance
- check autonomy eligibility
- check skill eligibility
- check provider eligibility
- enforce runtime budget limits

### 6.5 Traceability Skills

- write execution trace
- write approval trace
- write decision rationale
- attach citations and evidence links
- register outcome feedback

## 7. Main Impact Use Cases

These are the highest-value use cases for C-level leaders and BU heads.

### 7.1 Executive Decision Briefing

Primary users:

- CEO
- COO
- CFO
- BU heads

Decision supported:

- major enterprise or BU decision requiring cross-functional input

Why it matters:

- creates one adjudicated view instead of fragmented reporting
- becomes the front door for executive use of AmIgo V2

Core skills used:

- retrieve KPI and trend context
- retrieve policy and control context
- retrieve prior cases and precedents
- compare options
- generate decision brief
- write decision rationale

Use-case-specific skills:

- synthesize executive tradeoffs
- summarize strategic implications
- summarize cross-functional blockers

### 7.2 Budget and Resource Allocation Intelligence

Primary users:

- CFO
- COO
- BU heads

Decision supported:

- budget shifts across BUs, programs, and functions

Why it matters:

- high financial leverage
- repeated cycle with measurable value

Core skills used:

- retrieve KPI and trend context
- compare options
- score risk signals
- generate approval memo

Use-case-specific skills:

- analyze budget variance
- prioritize capex and opex options
- estimate strategic return versus constraint

### 7.3 Performance Intervention Intelligence

Primary users:

- CEO
- COO
- BU heads

Decision supported:

- what to do when a BU, function, or initiative is underperforming

Why it matters:

- direct financial and operational impact
- strong cross-functional diagnosis use case

Core skills used:

- retrieve KPI and trend context
- detect contradictions across sources
- compare options
- generate decision brief

Use-case-specific skills:

- diagnose performance drivers
- propose intervention scenarios
- estimate expected impact by action

### 7.4 Compliance and Policy Exception Intelligence

Primary users:

- Chief Compliance Officer
- CFO
- General Counsel
- BU heads

Decision supported:

- whether to approve, reject, or conditionally allow an exception

Why it matters:

- high control value
- very strong fit for institutional memory and conflict resolution

Core skills used:

- retrieve policy and control context
- retrieve prior cases and precedents
- evaluate policy compliance
- produce conditions to proceed
- recommend escalation path

Use-case-specific skills:

- classify exception type
- map regulatory exposure
- compare exception to precedent outcomes

### 7.5 Workforce and Organization Decision Intelligence

Primary users:

- CHRO
- CEO
- CFO
- BU heads

Decision supported:

- headcount planning, restructuring, redeployment, and succession decisions

Why it matters:

- highly sensitive decisions with strong financial and legal constraints

Core skills used:

- retrieve organizational context
- retrieve policy and control context
- compare options
- generate approval memo

Use-case-specific skills:

- analyze workforce capacity
- assess organization change impact
- assess succession or critical role risk

### 7.6 Enterprise Risk and Early Warning Intelligence

Primary users:

- CRO
- CFO
- CEO
- BU heads

Decision supported:

- what risks require intervention, escalation, or constraint

Why it matters:

- cross-functional and ongoing
- ideal for traceability and governance controls

Core skills used:

- score risk signals
- detect contradictions across sources
- recommend escalation path
- write execution trace

Use-case-specific skills:

- detect control breakdown patterns
- assess concentration risk
- assess supplier or operational exposure

### 7.7 ESG and Corporate Commitments Intelligence

Primary users:

- Chief Sustainability Officer
- CFO
- Compliance
- COO

Decision supported:

- how to balance ESG commitments against finance, operations, and compliance realities

Why it matters:

- board-visible topic with competing incentives

Core skills used:

- retrieve KPI and trend context
- retrieve policy and control context
- compare options
- generate executive summary

Use-case-specific skills:

- map commitment obligations
- assess ESG variance and exposure
- identify remediation options

### 7.8 Procurement and Third-Party Decision Intelligence

Primary users:

- CFO
- COO
- Chief Procurement Officer
- Compliance

Decision supported:

- approval of major vendors, sourcing options, and third-party exceptions

Why it matters:

- direct cost, risk, and compliance implications

Core skills used:

- retrieve prior cases and precedents
- evaluate policy compliance
- score risk signals
- produce conditions to proceed

Use-case-specific skills:

- assess vendor concentration risk
- assess sourcing tradeoffs
- assess supplier compliance and ESG exposure

## 8. Recommended First Wave

For V2, the best first wave is:

1. Executive Decision Briefing
2. Budget and Resource Allocation Intelligence
3. Compliance and Policy Exception Intelligence
4. Performance Intervention Intelligence

This set gives:

- CEO, CFO, COO, and BU head relevance
- strong HQ ownership
- clear cross-functional conflict patterns
- measurable business value
- heavy reuse of the same core platform

## 9. Example Core-to-Use-Case Mapping

### 9.1 Shared Core Invocation Pattern

Every use case should invoke the following sequence:

1. case intake
2. identity and access validation
3. retrieval of enterprise context
4. retrieval of prior precedents
5. use-case-specific analysis skills
6. conflict detection and adjudication
7. autonomy and policy checks
8. approval routing if needed
9. traceability writeback
10. outcome feedback registration

### 9.2 Example: Budget Allocation Use Case

Core called:

- retrieve KPI and trend context
- retrieve prior cases and precedents
- compare options
- evaluate policy compliance
- generate approval memo
- write execution trace

Specific skills called:

- analyze budget variance
- prioritize allocations
- estimate return versus constraints

## 10. Executive User Journeys

### 10.1 CEO / ExCo Journey

The executive opens a major decision brief, sees the financial, compliance, talent, and risk implications, reviews conflicting recommendations, and either approves a path, requests more analysis, or routes the decision for further review.

### 10.2 CFO Journey

The CFO reviews allocation options, policy constraints, prior precedent, and modelled impact, then approves, conditions, or rejects a funding decision with traceable rationale.

### 10.3 BU Head Journey

The BU head reviews performance issues, proposed interventions, key blockers, and required HQ approvals, then chooses a path with visibility into tradeoffs and precedent.

## 11. Design Implications for the Architecture

AmIgo V2 should be structured so that:

- the core is stable and shared
- use-case packs remain modular
- skills are reusable across domains
- policies govern both core and use-case skills
- memory and traceability are cross-cutting, not use-case local
- the same governance model applies across Finance, HR, Compliance, ESG, and BU workflows

## 12. Personal Productivity Integration Model

AmIgo V2 should coexist with personal AI productivity tools such as Claude Cowork, not compete with them at the wrong layer.

The operating distinction is:

- personal AI tools improve individual throughput
- AmIgo V2 governs enterprise decision-making

Recommended positioning:

- use personal AI for drafting, preparation, exploration, and memo building
- use AmIgo V2 for decision-grade workflows involving budget, people, policy, risk, commitments, or approvals

### 12.1 Role of Personal AI Tools

Personal AI tools fit into the AmIgo model as optional productivity-edge interfaces.

They may be used to:

- draft a proposal
- prepare a decision memo
- summarize background material
- explore alternatives before formal case submission

They should not be treated as:

- the system of record for decisions
- the authoritative approval workflow
- the enterprise traceability layer
- the institutional memory system

### 12.2 Integration Patterns

Recommended patterns:

1. `Bring-into-AmIgo`
   - a user drafts or explores in a personal AI tool
   - the resulting proposal is submitted into AmIgo as a governed case

2. `AmIgo-as-System-of-Decision`
   - personal AI can assist locally
   - final recommendation, approval, and execution trace must live in AmIgo

3. `Embedded Productivity Experience`
   - AmIgo may offer coworker-style productivity flows inside the platform
   - these flows still inherit AmIgo governance, memory, and traceability

4. `Controlled External Tool Interface`
   - approved personal AI tools may connect through bounded interfaces
   - decision-relevant outputs are registered into AmIgo traceability and workflow layers

### 12.3 Governance Boundary

The policy boundary should be explicit:

- productivity-grade work may happen in personal AI tools
- decision-grade work must flow through AmIgo

Decision-grade work includes:

- budget and capital allocation
- headcount and organization decisions
- compliance exceptions
- major vendor and sourcing decisions
- ESG commitments
- BU performance interventions
- strategic and executive committee decisions

### 12.4 Executive Messaging

For BU heads:

- personal AI helps you work faster
- AmIgo helps you avoid blind spots, approval surprises, and fragmented decision logic
- when a decision materially affects money, people, risk, or policy, it belongs in AmIgo

For C-level leaders:

- personal AI increases local productivity
- AmIgo turns that productivity into governed, reusable, enterprise decision intelligence
- without AmIgo, AI-assisted decisions remain fragmented, weakly traceable, and hard to scale responsibly

### 12.5 Formal Placement in the Platform Hierarchy

In the formal AmIgo hierarchy, personal AI coworker tools should be represented as:

`Platform -> Domain -> Capability -> Agent -> Skill -> Tool Interface`

They are possible `Tool Interface` components or input channels, not the governing platform itself.

### 12.6 Design Implication

AmIgo V2 should be positioned as the enterprise decision core that operationalizes personal AI productivity into:

- governed cases
- shared institutional memory
- policy-aware reasoning
- approval-ready outputs
- audit and outcome traceability

## 13. What Changes from the Earlier V1 Framing

The biggest changes are:

- the product is now positioned for corporate HQ, not a single domain pilot
- investment review becomes one possible use case, not the center of the platform
- the core-plus-use-case model becomes the primary organizing principle
- shared skills become a formal architectural layer
- executive and BU decision support become the main product narrative

## 14. Next Build Artifacts

The next documents should be:

1. `AmIgo V2 Core Services and Skill Taxonomy`
2. `AmIgo V2 Domain Model`
3. `AmIgo V2 First-Wave Use-Case Specs`
4. `AmIgo V2 MVP Screen Map`
