"""Answer feedback, written as JSON log lines.

In production Container Apps ships stdout to Azure Log Analytics, which deletes
it after 30 days. See docs/backend-api.md for the query that reads it back.
"""

from __future__ import annotations

import json
import logging
import os
import sys
import uuid
from typing import Any

from app.models import FeedbackRequest
from app.settings import settings


# Container runtimes split long stdout lines (around 16 KiB), so each message gets
# its own line and its content is capped well below that.
MAX_CONTENT_BYTES = 12_000

FEEDBACK_PATH = "/api/feedback"

feedback_logger = logging.getLogger("answer_feedback")
feedback_logger.setLevel(logging.INFO)
feedback_logger.propagate = False
if not feedback_logger.handlers:
    # Bare message, no "INFO:name:" prefix, so the log query can parse the line.
    _handler = logging.StreamHandler(sys.stdout)
    _handler.setFormatter(logging.Formatter("%(message)s"))
    feedback_logger.addHandler(_handler)


class FeedbackAccessLogFilter(logging.Filter):
    """Drop feedback requests from uvicorn's access log, which records client IPs.

    Otherwise an IP would sit next to the feedback in the same log workspace.
    """

    def filter(self, record: logging.LogRecord) -> bool:
        args = record.args
        return not (
            isinstance(args, tuple)
            and len(args) >= 3
            and str(args[2]).split("?", 1)[0].rstrip("/") == FEEDBACK_PATH
        )


def exclude_feedback_from_access_log() -> None:
    logger = logging.getLogger("uvicorn.access")
    if not any(isinstance(item, FeedbackAccessLogFilter) for item in logger.filters):
        logger.addFilter(FeedbackAccessLogFilter())


def _cap(content: str) -> str:
    # json.dumps escapes to ASCII, so its length is the size on the log line.
    while len(json.dumps(content)) > MAX_CONTENT_BYTES:
        content = content[: int(len(content) * 0.8)]
    return content


def build_records(feedback: FeedbackRequest) -> list[dict[str, Any]]:
    """One summary record plus one per message. No IP address or session id."""
    feedback_id = str(uuid.uuid4())
    records: list[dict[str, Any]] = [
        {
            "event": "answer_feedback",
            "feedback_id": feedback_id,
            "rating": feedback.rating,
            "reason": feedback.reason,
            "comment": _cap(feedback.comment),
            "degree": feedback.degree,
            "message_type": feedback.message_type or "",
            "model": settings.active_model_name(),
            # Set by Azure Container Apps; identifies the deployed backend release.
            "revision": os.getenv("CONTAINER_APP_REVISION", "local"),
        }
    ]
    records.extend(
        {
            "event": "answer_feedback_message",
            "feedback_id": feedback_id,
            "index": index,
            "role": message.role,
            "content": _cap(message.content),
        }
        for index, message in enumerate(feedback.conversation, start=1)
    )
    return records


def log_feedback(feedback: FeedbackRequest) -> None:
    for record in build_records(feedback):
        feedback_logger.info("%s", json.dumps(record))
