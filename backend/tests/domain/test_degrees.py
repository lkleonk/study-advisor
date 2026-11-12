import pytest
from fastapi.testclient import TestClient

from app.domain.degrees import (
    DEFAULT_DEGREE_ID,
    get_degree,
    get_degree_or_default,
    is_valid_degree,
    list_degrees,
)
from app.main import app


def test_registry_contains_known_degrees():
    degree_ids = {degree.id for degree in list_degrees()}
    assert {"msc_informatik", "msc_data_science", "bsc_informatik"} <= degree_ids
    assert DEFAULT_DEGREE_ID == "msc_informatik"


def test_get_degree_rejects_unknown_id():
    with pytest.raises(ValueError):
        get_degree("bsc_astrology")
    assert not is_valid_degree("bsc_astrology")


def test_get_degree_or_default_falls_back():
    assert get_degree_or_default(None).id == DEFAULT_DEGREE_ID
    assert get_degree_or_default("bsc_astrology").id == DEFAULT_DEGREE_ID
    assert get_degree_or_default("msc_informatik").id == "msc_informatik"


def test_degree_definitions_are_complete():
    for degree in list_degrees():
        prompts = degree.prompts

        assert degree.display_name
        assert degree.get_program_rules().sections
        assert callable(degree.validate_study_plan)
        assert callable(degree.enrich_study_plan)
        assert degree.study_plan_schema.get("type") == "object"
        for prompt_text in (
            prompts.domain_scope,
            prompts.answer_identity,
            prompts.classifier_system_prompt,
            prompts.course_key_selector_template,
            prompts.study_plan_parser_system_prompt,
            prompts.answer_composer_system_prompt,
            prompts.offtopic_reply_de,
            prompts.offtopic_reply_en,
        ):
            assert prompt_text.strip()


def test_data_science_program_rules_endpoint():
    response = TestClient(app).get("/api/program-rules", params={"degree": "msc_data_science"})

    assert response.status_code == 200
    body = response.json()
    assert body["degree_program"] == "FU Berlin M.Sc. Data Science"
    assert {section["id"] for section in body["sections"]} >= {
        "overall-structure",
        "grundlagenbereich",
        "profile-life-sciences",
        "profile-technologies",
    }


def test_bsc_informatik_program_rules_endpoint():
    response = TestClient(app).get("/api/program-rules", params={"degree": "bsc_informatik"})

    assert response.status_code == 200
    body = response.json()
    assert body["degree_program"] == "FU Berlin B.Sc. Informatik"
    assert {section["id"] for section in body["sections"]} >= {
        "overall-structure",
        "compulsory-modules",
        "compulsory-elective-modules",
        "abv",
        "bachelorarbeit",
    }


def test_degrees_endpoint_lists_known_degrees():
    response = TestClient(app).get("/api/degrees")

    assert response.status_code == 200
    body = response.json()
    assert {entry["id"] for entry in body} == {degree.id for degree in list_degrees()}
    assert all(entry["display_name"] for entry in body)
    short_names = {entry["id"]: entry["short_name"] for entry in body}
    assert short_names["msc_computational_sciences"] == "M.Sc. Comp. Sciences"
    assert short_names["msc_informatik"] == "M.Sc. Informatik"


def test_degrees_endpoint_lists_bachelor_before_master():
    ids = [entry["id"] for entry in TestClient(app).get("/api/degrees").json()]

    assert ids == [
        "bsc_informatik",
        "bsc_bioinformatik",
        "bsc_physik",
        "bsc_chemie",
        "msc_informatik",
        "msc_data_science",
        "msc_computational_sciences",
        "msc_physik",
        "msc_chemie",
    ]


def test_only_msc_informatik_has_plan_validation():
    response = TestClient(app).get("/api/degrees")

    flags = {entry["id"]: entry["plan_validation_enabled"] for entry in response.json()}
    assert flags == {
        "msc_informatik": True,
        "msc_data_science": False,
        "bsc_informatik": False,
        "bsc_physik": False,
        "msc_physik": False,
        "bsc_bioinformatik": False,
        "msc_computational_sciences": False,
        "bsc_chemie": False,
        "msc_chemie": False,
    }


def test_program_rules_endpoint_rejects_unknown_degree():
    response = TestClient(app).get("/api/program-rules", params={"degree": "bsc_astrology"})

    assert response.status_code == 422
    assert response.json()["detail"]["error_code"] == "unknown_degree"


def test_create_session_rejects_unknown_degree():
    response = TestClient(app).post("/api/sessions", json={"degree": "bsc_astrology"})

    assert response.status_code == 422
    assert response.json()["detail"]["error_code"] == "unknown_degree"


def test_create_session_returns_degree():
    client = TestClient(app)

    default_response = client.post("/api/sessions")
    explicit_response = client.post("/api/sessions", json={"degree": "msc_informatik"})

    assert default_response.status_code == 200
    assert default_response.json()["degree"] == DEFAULT_DEGREE_ID
    assert explicit_response.status_code == 200
    assert explicit_response.json()["degree"] == "msc_informatik"


# Mirrors degreeOverview() in frontend/src/app/consultant/components/degreeRulesPresentation.ts:
# the Degree Rules overview shows one card per fixed-LP item, and the cards must add up to the total.
OVERVIEW_ALLOCATION_IDS = ("informatics-area", "application-area", "wahlbereich", "masterarbeit")


def _fixed_lp(item):
    return item.unit == "LP" and item.minimum is not None and item.minimum == item.maximum


@pytest.mark.parametrize("degree", list_degrees(), ids=lambda degree: degree.id)
def test_overview_cards_add_up_to_degree_total(degree):
    sections = {section.id: section for section in degree.get_program_rules().sections}
    overall = sections["overall-structure"]
    total = next(item for item in overall.items if _fixed_lp(item) and "total" in item.label.lower())
    allocations = [sections.get(section_id) for section_id in OVERVIEW_ALLOCATION_IDS]
    if all(section and any(_fixed_lp(item) for item in section.items) for section in allocations):
        cards = [next(item for item in section.items if _fixed_lp(item)).minimum for section in allocations]
    else:
        cards = [item.minimum for item in overall.items if _fixed_lp(item) and item is not total]

    assert total.minimum == (180 if degree.id.startswith("bsc_") else 120)
    assert sum(cards) == total.minimum
