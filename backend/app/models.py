from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, model_validator

from app.domain.degrees import DEFAULT_DEGREE_ID
from app.domain.study_plan import StudyPlan


class MessageRequest(BaseModel):
    content: str = Field(min_length=1)
    # Client-side opt-out. WIZARDFLOW_ENABLED remains the deployment-level master.
    tracing_enabled: bool = True


class SessionCreateRequest(BaseModel):
    degree: str = DEFAULT_DEGREE_ID


class SessionResponse(BaseModel):
    session_id: str
    degree: str


class DegreeInfo(BaseModel):
    id: str
    display_name: str
    # Compact header label; equals display_name when the degree defines none.
    short_name: str
    regulation: str
    plan_validation_enabled: bool


class FirstSession(BaseModel):
    """First appointment of one weekly slot (lecture or Übung group), not the timetable."""

    date: str
    start: str | None = None
    end: str | None = None
    room: str | None = None


class CourseOfferingItem(BaseModel):
    title: str
    module_catalog_name: str | None = None
    lp: int | None = None
    fu_module_code: str | None = None
    first_sessions: list[FirstSession] = []
    uebungen: list[FirstSession] = []
    uebung_url: str | None = None
    credit_note: str | None = None
    url: str | None = None
    is_bachelor_module: bool | None = None
    cancelled: bool | None = None


class CourseOfferingType(BaseModel):
    id: str
    label: str
    courses: list[CourseOfferingItem]


class CourseOfferingArea(BaseModel):
    id: str
    label: str
    note: str | None = None
    course_types: list[CourseOfferingType]


class CourseOfferingSemester(BaseModel):
    id: str
    label: str
    areas: list[CourseOfferingArea]


class CourseOfferingsCatalogue(BaseModel):
    degree_program: str
    regulation: str
    source_note: str
    semesters: list[CourseOfferingSemester]


class ServiceQuota(BaseModel):
    """Service-wide daily allowance, in the same user-action unit as the per-IP one."""

    limit: int
    used: int
    remaining: int


class UsageResponse(BaseModel):
    limit: int
    used: int
    remaining: int
    reset_at: datetime
    service: ServiceQuota
    session_inactivity_ttl_seconds: int
    diagnostic_tracing_enabled: bool
    quota_scope: Literal["client_ip"] = "client_ip"


# Rated turn plus the turns before it; matches the answer composer's default history.
FEEDBACK_MAX_TURNS = 4


class FeedbackMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=6000)


class FeedbackRequest(BaseModel):
    rating: Literal["up", "down"]
    reason: Literal[
        "accurate",
        "clear",
        "helpful",
        "incorrect",
        "outdated",
        "incomplete",
        "unclear",
        "other",
    ]
    comment: str = Field(default="", max_length=1000)
    degree: str
    message_type: (
        Literal["degree_question", "course_offering_question", "plan_check", "off_topic"] | None
    ) = None
    # Last entry is the rated answer; empty when the user excluded the chat.
    conversation: list[FeedbackMessage] = Field(max_length=FEEDBACK_MAX_TURNS * 2)

    @model_validator(mode="after")
    def check_consistency(self) -> "FeedbackRequest":
        self.comment = self.comment.strip()
        positive = {"accurate", "clear", "helpful"}
        if self.reason != "other" and (self.reason in positive) != (self.rating == "up"):
            raise ValueError("reason does not match rating")
        if self.reason == "other" and not self.comment:
            raise ValueError("comment is required for reason 'other'")
        if self.conversation and self.conversation[-1].role != "assistant":
            raise ValueError("conversation must end with the rated answer")
        return self


class Citation(BaseModel):
    source: str
    title: str | None = None
    section_heading: str | None = None
    page: int | None = None
    score: float | None = None


class RuleIssue(BaseModel):
    code: str
    severity: Literal["error", "warning"]
    message: str
    details: dict[str, Any] = Field(default_factory=dict)


class RuleCheckResponse(BaseModel):
    is_valid: bool
    summary: str
    totals: dict[str, int] = Field(default_factory=dict)
    issues: list[RuleIssue] = Field(default_factory=list)


class ModelReply(BaseModel):
    reply: str
    message_type: Literal["degree_question", "course_offering_question", "plan_check", "off_topic"]
    citations: list[Citation] = Field(default_factory=list)
    rule_check_result: RuleCheckResponse | None = None
    parsed_study_plan: StudyPlan | None = None


class TranscriptUploadResponse(BaseModel):
    filename: str
    message_type: Literal["plan_check"] = "plan_check"
    reply: str
    parsed_study_plan: StudyPlan | None = None
    rule_check_result: RuleCheckResponse | None = None


class HealthResponse(BaseModel):
    status: Literal["healthy", "degraded"]
    services: dict[str, str]


class TracingReinitResponse(BaseModel):
    trace_path: str
