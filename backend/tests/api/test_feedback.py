import json
import logging

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

import app.routes as routes
from app.models import FeedbackRequest
from app.services.feedback_service import (
    FeedbackAccessLogFilter,
    build_records,
    feedback_logger,
)
from app.services.quota_service import InMemoryDailyQuota


def payload(**overrides):
    return {
        "rating": "down",
        "reason": "outdated",
        "comment": " Not offered ",
        "degree": "msc_informatik",
        "message_type": "course_offering_question",
        "conversation": [
            {"role": "user", "content": "Größe?\nZeile 2"},
            {"role": "assistant", "content": "Answer."},
        ],
        **overrides,
    }


@pytest.fixture
def lines():
    captured: list[str] = []

    class Capture(logging.Handler):
        def emit(self, record):
            captured.append(record.getMessage())

    handler = Capture()
    feedback_logger.addHandler(handler)
    yield captured
    feedback_logger.removeHandler(handler)


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(
        routes, "feedback_quota", InMemoryDailyQuota(global_action_limit=50, user_action_limit=2)
    )
    app = FastAPI()
    app.include_router(routes.feedback_router)
    return TestClient(app)


def test_feedback_is_logged_without_client_identifiers(client, lines):
    assert client.post("/api/feedback", json=payload()).status_code == 204

    assert all("\n" not in line for line in lines)
    summary, question, answer = [json.loads(line) for line in lines]
    assert summary["event"] == "answer_feedback"
    assert summary["reason"] == "outdated"
    assert summary["comment"] == "Not offered"
    assert question["content"] == "Größe?\nZeile 2"
    assert (answer["index"], answer["role"]) == (2, "assistant")
    assert len({summary["feedback_id"], question["feedback_id"], answer["feedback_id"]}) == 1
    assert "testclient" not in "".join(lines)
    assert "session_id" not in "".join(lines)


@pytest.mark.parametrize(
    "overrides",
    [
        {"reason": None},
        {"reason": "helpful"},
        {"rating": "up"},
        {"reason": "other", "comment": "   "},
        {"degree": "nope"},
        {"conversation": [{"role": "user", "content": "x"}]},
        {"conversation": [{"role": "assistant", "content": "x" * 6001}]},
        {"conversation": [{"role": "assistant", "content": "x"}] * 9},
    ],
)
def test_invalid_feedback_is_rejected(client, lines, overrides):
    assert client.post("/api/feedback", json=payload(**overrides)).status_code == 422
    assert lines == []


def test_feedback_without_chat_logs_only_the_summary(client, lines):
    assert client.post("/api/feedback", json=payload(conversation=[])).status_code == 204
    [summary] = [json.loads(line) for line in lines]
    assert summary["event"] == "answer_feedback"


def test_feedback_limit_is_not_reported_as_chat_allowance(client, lines):
    for _ in range(2):
        client.post("/api/feedback", json=payload())
    response = client.post("/api/feedback", json=payload())

    assert response.status_code == 429
    assert response.json()["detail"]["error_code"] == "feedback_limit_reached"
    assert "X-RateLimit-Scope" not in response.headers


def test_log_lines_stay_below_the_container_line_limit():
    request = FeedbackRequest(
        **payload(conversation=[{"role": "assistant", "content": "😀" * 6000}])
    )
    assert all(len(json.dumps(record)) < 16_000 for record in build_records(request))


@pytest.mark.parametrize(("path", "kept"), [("/api/feedback", False), ("/api/usage", True)])
def test_access_log_omits_feedback_requests(path, kept):
    record = logging.LogRecord(
        "uvicorn.access", logging.INFO, "", 0, '%s - "%s %s HTTP/%s" %d',
        ("1.2.3.4:5", "POST", path, "1.1", 204), None,
    )
    assert FeedbackAccessLogFilter().filter(record) is kept
