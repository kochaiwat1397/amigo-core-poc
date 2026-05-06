from __future__ import annotations

from pathlib import Path

from app.core.contracts import EvidenceItem, Skill
from app.core.registry.skills import SkillContext, SkillDefinition, SkillExecutionResult

DECK_ROOT = Path(__file__).resolve().parents[3] / "presentation" / "amigo-presentation-skill-pack-demo"
DECK_OUTPUT = DECK_ROOT / "output"


def _fixture_source(source_id: str, summary: str, citation: str, relevance_score: float) -> dict[str, object]:
    return {
        "knowledge_source_id": source_id,
        "name": source_id,
        "source_type": "fixture_json",
        "system": "local_fixture_store",
        "location_ref": citation,
        "sensitivity_level": "internal",
        "description": summary,
        "status": "active",
        "relevance_score": relevance_score,
    }


def build_skill_registry(_) -> list[SkillDefinition]:
    citation_base = "app/use_cases/executive_presentation/fixtures/executive_presentation_case.json"

    def retrieve_kpi_context(context: SkillContext) -> SkillExecutionResult:
        kpi = context.fixture_payload["kpi_context"]
        evidence = [
            EvidenceItem(
                evidence_id="presentation-kpi-1",
                source_name="transformation_portfolio_dashboard",
                source_type="warehouse_view",
                summary=(
                    f"Portfolio status: {kpi['portfolio_programs']}, {kpi['on_track_programs']}, "
                    f"{kpi['delayed_programs']}."
                ),
                citation=f"{citation_base}#/kpi_context",
                relevance_score=0.95,
            ),
            EvidenceItem(
                evidence_id="presentation-kpi-2",
                source_name="value_realization_tracker",
                source_type="pmmo_dashboard",
                summary=(
                    f"Value realization: {kpi['value_realization']}; cost at risk: {kpi['cost_at_risk']}; "
                    f"decision window: {kpi['decision_window']}."
                ),
                citation=f"{citation_base}#/kpi_context",
                relevance_score=0.91,
            ),
        ]
        return SkillExecutionResult(
            data={"kpi_context": kpi, "evidence": [item.model_dump() for item in evidence]},
            tool_interface_id="tool-presentation-kpi-fixture",
            tool_name="Presentation KPI Fixture Adapter",
            tool_provider="local",
            knowledge_sources=[_fixture_source("executive_presentation.kpi_context", "Presentation KPI context fixture.", evidence[0].citation, 0.95)],
            latency_ms=6,
        )

    def retrieve_policy_context(context: SkillContext) -> SkillExecutionResult:
        policy = context.fixture_payload["policy_context"]
        evidence = [
            EvidenceItem(
                evidence_id="presentation-policy-1",
                source_name="transformation_governance_policy",
                source_type="document_repository",
                summary=policy["board_threshold_rule"],
                citation=f"{citation_base}#/policy_context",
                relevance_score=0.93,
            ),
            EvidenceItem(
                evidence_id="presentation-policy-2",
                source_name="communications_control_standard",
                source_type="document_repository",
                summary=policy["confidentiality_rule"],
                citation=f"{citation_base}#/policy_context",
                relevance_score=0.88,
            ),
        ]
        return SkillExecutionResult(
            data={"policy_context": policy, "evidence": [item.model_dump() for item in evidence]},
            tool_interface_id="tool-presentation-policy-fixture",
            tool_name="Presentation Policy Fixture Adapter",
            tool_provider="local",
            knowledge_sources=[_fixture_source("executive_presentation.policy_context", "Presentation policy context fixture.", evidence[0].citation, 0.93)],
            latency_ms=5,
        )

    def retrieve_prior_precedents(context: SkillContext) -> SkillExecutionResult:
        precedents = context.fixture_payload["prior_precedents"]
        evidence = [
            EvidenceItem(
                evidence_id=f"presentation-precedent-{index + 1}",
                source_name=precedent["case_name"],
                source_type="institutional_memory",
                summary=precedent["summary"],
                citation=f"{citation_base}#/prior_precedents",
                relevance_score=0.87 - (index * 0.06),
            )
            for index, precedent in enumerate(precedents)
        ]
        return SkillExecutionResult(
            data={"prior_precedents": precedents, "evidence": [item.model_dump() for item in evidence]},
            tool_interface_id="tool-presentation-memory-fixture",
            tool_name="Presentation Precedent Fixture Adapter",
            tool_provider="local",
            knowledge_sources=[_fixture_source("executive_presentation.prior_precedents", "Presentation precedent fixture.", evidence[0].citation, 0.87)],
            latency_ms=5,
        )

    def summarize_evidence(context: SkillContext) -> SkillExecutionResult:
        kpi = context.state["retrieve_kpi_context"]["kpi_context"]
        return SkillExecutionResult(
            data={
                "summary": (
                    "Transformation value is real, but the portfolio story is diluted by a small set of delayed, architecture-heavy bets. "
                    "Leadership needs a sharper deck that distinguishes validated value pools from concentration risk."
                ),
                "key_signals": [
                    f"{kpi['value_realization']} indicates partial proof of value.",
                    f"{kpi['cost_at_risk']} is concentrated in two bets that are not yet executive-ready proof objects.",
                    "The next funding reset is the forcing function for narrative discipline.",
                ],
                "risk_signals": context.fixture_payload["risk_signals"],
                "assumptions": context.fixture_payload["assumptions"],
            },
            tool_interface_id="tool-presentation-summary-composer",
            tool_name="Presentation Evidence Summarizer",
            tool_provider="internal",
            knowledge_sources=[],
            token_count=180,
            latency_ms=12,
        )

    def structure_claim_spine(context: SkillContext) -> SkillExecutionResult:
        return SkillExecutionResult(
            data={
                "thesis": "Executive presentations should become a governed AmIgo capability that converts evidence into policy-aware decision narratives.",
                "audience": context.fixture_payload["organizational_context"]["audience_default"],
                "one_line_arc": "Sharpen the decision story, isolate proof, expose risk concentration, and institutionalize the presentation workflow as a reusable skill pack.",
                "slides": [
                    {
                        "slide_number": 1,
                        "kicker": "EXECUTIVE ASK",
                        "claim_title": "The portfolio needs a tighter narrative before the next funding reset.",
                        "proof_object": "portfolio scorecard",
                        "support_note": "Open with the management ask, not a topic label, so leadership knows the decision frame immediately.",
                    },
                    {
                        "slide_number": 2,
                        "kicker": "VALUE PROOF",
                        "claim_title": "Value creation is visible, but it is concentrated in a minority of programs.",
                        "proof_object": "value-realization bridge",
                        "support_note": "Separate validated value from aggregate ambition to avoid generic transformation language.",
                    },
                    {
                        "slide_number": 3,
                        "kicker": "EXECUTION RISK",
                        "claim_title": "Two delayed bets are distorting portfolio quality more than the headline metrics show.",
                        "proof_object": "execution heatmap",
                        "support_note": "Use a strong proof object that makes delay concentration obvious at thumbnail size.",
                    },
                    {
                        "slide_number": 4,
                        "kicker": "SKILL PACK",
                        "claim_title": "Professional presentation quality comes from reusable skills, not one-off deck styling.",
                        "proof_object": "skill-pack architecture map",
                        "support_note": "Link professional output quality back to AmIgo's governed operating model.",
                    },
                    {
                        "slide_number": 5,
                        "kicker": "GOVERNANCE",
                        "claim_title": "Policy, approval, and memory controls are part of the deck product, not post-processing.",
                        "proof_object": "governance flow",
                        "support_note": "Make traceability visible so executives trust the deck as a decision interface.",
                    },
                    {
                        "slide_number": 6,
                        "kicker": "NEXT 90 DAYS",
                        "claim_title": "The right next step is to productize the presentation capability in three controlled phases.",
                        "proof_object": "90-day action table",
                        "support_note": "Close with a delivery path that turns the concept into a governed capability build.",
                    },
                ],
            },
            tool_interface_id="tool-claim-spine-composer",
            tool_name="Claim Spine Composer",
            tool_provider="internal",
            knowledge_sources=[],
            token_count=220,
            latency_ms=14,
        )

    def select_proof_objects(context: SkillContext) -> SkillExecutionResult:
        choices = []
        for slide in context.state["structure_claim_spine"]["slides"]:
            choices.append(
                {
                    "slide_number": slide["slide_number"],
                    "proof_object": slide["proof_object"],
                    "confidence": 0.82 if slide["slide_number"] in {2, 3, 5} else 0.78,
                    "rejected_forms": ["generic feature cards", "topic-only bullets"],
                }
            )
        return SkillExecutionResult(
            data={"proof_object_map": choices},
            tool_interface_id="tool-proof-object-selector",
            tool_name="Proof Object Selector",
            tool_provider="internal",
            knowledge_sources=[],
            token_count=140,
            latency_ms=8,
        )

    def frame_executive_implications(context: SkillContext) -> SkillExecutionResult:
        return SkillExecutionResult(
            data={
                "interpretation": (
                    "The portfolio story is strongest when it narrows executive attention to validated value, concentrated execution drag, "
                    "and the governance required to scale the presentation workflow."
                ),
                "why_this_matters": (
                    "Without a governed presentation capability, strong evidence still reaches leadership in inconsistent form, which weakens decision quality and institutional memory."
                ),
                "recommended_action": (
                    "Approve a Phase 1 build for Executive Presentation Intelligence and use it to standardize ExCom and board-facing transformation reviews."
                ),
                "risks": context.state["summarize_evidence"]["risk_signals"],
                "assumptions": context.state["summarize_evidence"]["assumptions"],
                "confidence": 0.83,
                "escalation_note": "Escalate to CFO and CEO Office review before any external sharing or broad portfolio reset announcement.",
            },
            tool_interface_id="tool-executive-implication-framer",
            tool_name="Executive Implication Framer",
            tool_provider="internal",
            knowledge_sources=[],
            token_count=165,
            latency_ms=10,
        )

    def compose_slide_blueprint(context: SkillContext) -> SkillExecutionResult:
        layout_patterns = ["hero-scorecard", "bridge-plus-rail", "heatmap-grid", "architecture-lanes", "governance-flow", "roadmap-table"]
        blueprints = []
        for slide, layout in zip(context.state["structure_claim_spine"]["slides"], layout_patterns, strict=True):
            blueprints.append(
                {
                    "slide_number": slide["slide_number"],
                    "layout_pattern": layout,
                    "headline": slide["claim_title"],
                    "proof_object": slide["proof_object"],
                    "support_note": slide["support_note"],
                }
            )
        return SkillExecutionResult(
            data={"slide_blueprints": blueprints},
            tool_interface_id="tool-slide-blueprint-composer",
            tool_name="Slide Blueprint Composer",
            tool_provider="internal",
            knowledge_sources=[],
            token_count=160,
            latency_ms=9,
        )

    def evaluate_visual_policy_compliance(_: SkillContext) -> SkillExecutionResult:
        return SkillExecutionResult(
            data={
                "passed": True,
                "findings": [
                    "Deck remains internal-only and uses approved AmIgo theme primitives.",
                    "No unverified external identity assets are introduced in the sample build.",
                ],
            },
            tool_interface_id="tool-visual-policy-checker",
            tool_name="Visual Policy Checker",
            tool_provider="internal",
            knowledge_sources=[],
            latency_ms=4,
        )

    def critique_layout_quality(_: SkillContext) -> SkillExecutionResult:
        return SkillExecutionResult(
            data={
                "readability_score": 8.4,
                "density_score": 8.1,
                "rhythm_score": 8.6,
                "alignment_notes": [
                    "Alternating light and dark rhythm creates visible chapter cadence.",
                    "Proof-object-first layouts outperform generic card grids for executive review decks.",
                ],
                "review_summary": "The sample deck reads as an executive artifact rather than a generic AI product deck, with a coherent claim spine and visible governance framing.",
            },
            tool_interface_id="tool-layout-critic",
            tool_name="Layout Critic",
            tool_provider="internal",
            knowledge_sources=[],
            token_count=120,
            latency_ms=7,
        )

    def assemble_presentation_package(context: SkillContext) -> SkillExecutionResult:
        return SkillExecutionResult(
            data={
                "deck_payload_ref": str(DECK_OUTPUT / "amigo-executive-presentation-intelligence-demo.pptx"),
                "contact_sheet_ref": str(DECK_OUTPUT / "amigo-executive-presentation-intelligence-demo-contact-sheet.png"),
                "speaker_notes_ref": str(DECK_OUTPUT / "amigo-executive-presentation-intelligence-demo-notes.md"),
                "preview_dir_ref": str(DECK_OUTPUT / "preview"),
                "review_summary": context.state["critique_layout_quality"]["review_summary"],
            },
            tool_interface_id="tool-presentation-package-assembler",
            tool_name="Presentation Package Assembler",
            tool_provider="internal",
            knowledge_sources=[],
            latency_ms=5,
        )

    def write_presentation_memory(_: SkillContext) -> SkillExecutionResult:
        return SkillExecutionResult(
            data={
                "narrative_tags": ["executive_review", "claim_spine", "portfolio_reset"],
                "layout_tags": ["editorial", "proof_object_first", "governance_visible"],
            },
            tool_interface_id="tool-presentation-memory-writer",
            tool_name="Presentation Memory Writer",
            tool_provider="internal",
            knowledge_sources=[],
            latency_ms=3,
        )

    def write_decision_rationale(context: SkillContext) -> SkillExecutionResult:
        framed = context.state["frame_executive_implications"]
        return SkillExecutionResult(
            data={
                "interpretation": framed["interpretation"],
                "recommended_action": framed["recommended_action"],
                "why_this_matters": framed["why_this_matters"],
                "risks": framed["risks"],
                "assumptions": framed["assumptions"],
                "confidence": framed["confidence"],
                "escalation_note": framed["escalation_note"],
            },
            tool_interface_id="tool-presentation-rationale-composer",
            tool_name="Presentation Rationale Composer",
            tool_provider="internal",
            knowledge_sources=[],
            latency_ms=4,
        )

    definitions = [
        ("retrieve_kpi_context", "Retrieve KPI Context", "Context Skills", "Loads portfolio KPI context for the executive presentation case.", retrieve_kpi_context),
        ("retrieve_policy_context", "Retrieve Policy Context", "Context Skills", "Loads policy and confidentiality context for the executive presentation case.", retrieve_policy_context),
        ("retrieve_prior_precedents", "Retrieve Prior Precedents", "Context Skills", "Loads precedent patterns for executive presentation design.", retrieve_prior_precedents),
        ("summarize_evidence", "Summarize Evidence", "Analysis Skills", "Synthesizes evidence into a presentation-specific summary, risks, and assumptions.", summarize_evidence),
        ("structure_claim_spine", "Structure Claim Spine", "Decision Skills", "Creates a claim-first slide narrative for executive presentation output.", structure_claim_spine),
        ("select_proof_objects", "Select Proof Objects", "Analysis Skills", "Maps each slide claim to a proof-object pattern.", select_proof_objects),
        ("frame_executive_implications", "Frame Executive Implications", "Decision Skills", "Translates proof into executive significance and action.", frame_executive_implications),
        ("compose_slide_blueprint", "Compose Slide Blueprint", "Domain Skills", "Defines the editable slide blueprint before render.", compose_slide_blueprint),
        ("evaluate_visual_policy_compliance", "Evaluate Visual Policy Compliance", "Governance Skills", "Checks brand, confidentiality, and asset-use compliance.", evaluate_visual_policy_compliance),
        ("critique_layout_quality", "Critique Layout Quality", "Analysis Skills", "Scores whether the presentation reads as a professional executive artifact.", critique_layout_quality),
        ("assemble_presentation_package", "Assemble Presentation Package", "Domain Skills", "Returns the packaged presentation artifact references.", assemble_presentation_package),
        ("write_presentation_memory", "Write Presentation Memory", "Traceability Skills", "Captures reusable narrative and layout tags for institutional memory.", write_presentation_memory),
        ("write_decision_rationale", "Write Decision Rationale", "Traceability Skills", "Formats the rationale payload for response and decision memory.", write_decision_rationale),
    ]

    return [
        SkillDefinition(
            metadata=Skill(
                skill_id=skill_id,
                name=name,
                version="0.1.0",
                skill_class=skill_class,
                description=description,
                domain_pack="executive_presentation",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=handler,
        )
        for skill_id, name, skill_class, description, handler in definitions
    ]
