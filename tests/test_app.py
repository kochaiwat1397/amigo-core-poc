from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def _clean_runtime_dirs() -> None:
    for directory in (Path("data/runs"), Path("data/memory")):
        for path in directory.glob("*.json"):
            path.unlink()


def setup_function() -> None:
    _clean_runtime_dirs()


def teardown_function() -> None:
    _clean_runtime_dirs()


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["use_case_count"] >= 1


def test_demo_homepage_renders() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "AmIgo Core Demo" in response.text
    assert "Governed Executive Briefing, visualized." in response.text
    assert "/static/executive_briefing/app.css" in response.text


def test_skill_catalog() -> None:
    response = client.get("/catalog/skills")
    assert response.status_code == 200
    payload = response.json()
    skill_ids = [skill["skill_id"] for skill in payload["skills"]]
    assert "retrieve_kpi_context" in skill_ids
    assert "write_decision_rationale" in skill_ids


def test_use_case_catalog_exposes_plugin_metadata() -> None:
    response = client.get("/catalog/use-cases")
    assert response.status_code == 200
    payload = response.json()
    assert payload["use_cases"]
    assert {"plugin_id", "plugin_version", "use_case_id"} <= set(payload["use_cases"][0].keys())


def test_executive_briefing_succeeds_for_l0_and_persists_trace_and_memory() -> None:
    response = client.post(
        "/runs/executive-briefing",
        json={
            "role": "cfo",
            "requested_autonomy_level": "L0",
            "case_summary": "Review whether the Q3 capex package should proceed under current market conditions.",
            "requested_provider": "mock",
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["evidence"]
    assert payload["interpretation"]
    assert payload["recommended_action"]
    assert payload["decision_memory_id"].startswith("decision-")

    run_response = client.get(payload["trace_reference"])
    assert run_response.status_code == 200
    run_payload = run_response.json()
    assert run_payload["status"] == "completed"
    assert run_payload["skill_invocations"]

    memory_response = client.get(f"/memory/decisions/{payload['decision_memory_id']}")
    assert memory_response.status_code == 200
    assert memory_response.json()["recommended_action"] == payload["recommended_action"]


def test_executive_briefing_succeeds_for_l1() -> None:
    response = client.post(
        "/runs/executive-briefing",
        json={
            "role": "strategy_lead",
            "requested_autonomy_level": "L1",
            "case_summary": "Provide an executive recommendation for the Q3 capex release.",
            "requested_provider": "mock",
        },
    )
    assert response.status_code == 200
    assert response.json()["autonomy_decision"]["granted_autonomy_level"] == "L1"


def test_l2_request_is_rejected_by_governance() -> None:
    response = client.post(
        "/runs/executive-briefing",
        json={
            "role": "cfo",
            "requested_autonomy_level": "L2",
            "case_summary": "Attempt higher-autonomy execution.",
            "requested_provider": "mock",
        },
    )
    assert response.status_code == 403
    assert response.json()["detail"]["escalation_required"] is True


def test_disallowed_skill_provider_policy_is_rejected() -> None:
    response = client.post(
        "/runs/executive-briefing",
        json={
            "role": "cfo",
            "requested_autonomy_level": "L0",
            "case_summary": "Force a provider eligibility failure.",
            "requested_provider": "mock",
            "requested_skill_ids": ["retrieve_kpi_context", "unknown_skill"],
        },
    )
    assert response.status_code == 403
    detail = response.json()["detail"]
    policy_map = {item["policy_name"]: item for item in detail["policy_results"]}
    assert policy_map["skill_registration"]["passed"] is False


def test_runs_are_deterministic_in_mock_mode() -> None:
    payload = {
        "role": "cfo",
        "requested_autonomy_level": "L0",
        "case_summary": "Use the same fixture-backed briefing twice.",
        "requested_provider": "mock",
    }
    first = client.post("/runs/executive-briefing", json=payload)
    second = client.post("/runs/executive-briefing", json=payload)
    assert first.status_code == 200
    assert second.status_code == 200

    first_json = first.json()
    second_json = second.json()
    comparable_fields = ["interpretation", "assumptions", "risks", "recommended_action", "why_this_matters", "escalation_note"]
    assert {key: first_json[key] for key in comparable_fields} == {key: second_json[key] for key in comparable_fields}
