"""Automated API tests for Session 2 (FastAPI Event Platform API)."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from solutions.main import app
from solutions.routes import store


@pytest.fixture(autouse=True)
def reset_store() -> None:
    """Ensure every test starts from a clean seeded in-memory store."""
    store.reset()


client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_all_sessions() -> None:
    response = client.get("/sessions")
    assert response.status_code == 200
    sessions = response.json()
    assert len(sessions) == 4
    assert sessions[0]["id"] == "SES-001"


def test_filter_sessions_by_category() -> None:
    response = client.get("/sessions", params={"category": "ai"})
    assert response.status_code == 200
    sessions = response.json()
    assert len(sessions) == 1
    assert sessions[0]["category"] == "ai"


def test_get_single_session_and_404() -> None:
    found = client.get("/sessions/SES-002")
    assert found.status_code == 200
    assert found.json()["category"] == "backend"

    missing = client.get("/sessions/SES-999")
    assert missing.status_code == 404
    assert "not found" in missing.json()["detail"].lower()


def test_create_session_success_and_validation_error() -> None:
    payload = {
        "title": "Developer Spotlight Panel",
        "category": "panel",
        "start_time": "16:30",
        "end_time": "16:55",
        "duration_minutes": 25,
        "description": "Discussion with invited practitioners (subject to confirmation).",
        "capacity": 60,
    }
    created = client.post("/sessions", json=payload)
    assert created.status_code == 201
    body = created.json()
    assert body["id"] == "SES-005"
    assert body["title"] == payload["title"]

    invalid_payload = {
        "title": "X",  # too short
        "category": "unknown",  # invalid Literal
        "start_time": "99:99",  # invalid HH:MM
        "end_time": "10:00",
        "duration_minutes": 5,  # below minimum 15
        "description": "ok",  # too short
    }
    bad = client.post("/sessions", json=invalid_payload)
    assert bad.status_code == 422


def test_register_participant_duplicate_and_capacity() -> None:
    small_session = client.post(
        "/sessions",
        json={
            "title": "Micro Lab",
            "category": "python",
            "start_time": "10:00",
            "end_time": "10:30",
            "duration_minutes": 30,
            "description": "Small capacity test session.",
            "capacity": 1,
        },
    )
    assert small_session.status_code == 201
    session_id = small_session.json()["id"]

    first = client.post(
        f"/sessions/{session_id}/registrations",
        json={"participant_name": "Learner One", "participant_handle": "learner1"},
    )
    assert first.status_code == 201

    duplicate = client.post(
        f"/sessions/{session_id}/registrations",
        json={"participant_name": "Learner One Again", "participant_handle": "LEARNER1"},
    )
    assert duplicate.status_code == 409

    overflow = client.post(
        f"/sessions/{session_id}/registrations",
        json={"participant_name": "Learner Two", "participant_handle": "learner2"},
    )
    assert overflow.status_code == 409

    regs = client.get(f"/sessions/{session_id}/registrations")
    assert regs.status_code == 200
    assert len(regs.json()) == 1

    updated = client.get(f"/sessions/{session_id}")
    assert updated.json()["registered_count"] == 1
