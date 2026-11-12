from app.domain.catalog_data import load_degree_module_data, module_names
from app.domain.course_offerings import (
    available_semesters,
    get_course_bucket,
    project_offerings,
    validate_course_catalog,
)
from app.domain.degrees import get_degree
from app.services.nodes.scope_classifier import heuristic_classify


BSC = "bsc_chemie"
MSC = "msc_chemie"


def _section(degree_id: str, section_id: str):
    catalogue = get_degree(degree_id).get_program_rules()
    return next(section for section in catalogue.sections if section.id == section_id)


def test_bsc_compulsory_areas_add_up_to_the_pflichtbereich():
    areas = ["inorganic-chemistry", "organic-chemistry", "synthesis-chemistry", "physical-chemistry", "mathematics-physics"]
    totals = [sum(item.minimum for item in _section(BSC, area).items) for area in areas]

    assert totals == [33, 24, 19, 34, 18]
    structure = {item.label: item.minimum for item in _section(BSC, "kernfach-structure").items}
    assert sum(totals) == structure["Pflichtbereich"] == 128
    assert structure["Pflichtbereich"] + structure["Wahlpflichtbereich"] + structure["Bachelorarbeit"] == 150


def test_bsc_wahlpflicht_follows_the_2026_amendment():
    labels = {item.label for item in _section(BSC, "compulsory-elective-modules").items}

    assert {"Radiochemie: Grundlagen und moderne Anwendungen", "Radiochemisches Praktikum"} <= labels
    assert "Grundlagen der Radiochemie" not in labels
    assert "grundlagen_der_radiochemie" not in module_names(BSC)


def test_msc_fixed_and_flexible_areas_total_120_lp():
    items = {item.label: item for item in _section(MSC, "overall-structure").items}
    fixed = items["Wahlpflichtbereich"].minimum + items["Masterarbeit"].minimum
    flexible = ("Projektbereich", "Spezialisierungsbereich", "Wahlbereich")

    assert sum(items[label].minimum for label in flexible) <= 120 - fixed <= sum(items[label].maximum for label in flexible)
    assert items["Total degree volume"].minimum == 120


def test_msc_inorganic_specialisation_follows_the_2026_amendment():
    inorganic = next(item for item in _section(MSC, "specialisation-area").items if item.label == "Anorganische Chemie")

    assert "Radiochemisches Praktikum" in inorganic.text
    assert "radiochemisches_praktikum" in module_names(MSC)


def test_chemie_offerings_are_valid_and_carry_module_lp():
    validate_course_catalog()

    for degree_id in (BSC, MSC):
        degree = get_degree(degree_id)
        areas = {module["area"] for module in load_degree_module_data(degree_id)["modules"]}
        assert areas == set(degree.course_areas)
        assert available_semesters(degree_id) == ["sose26", "wise26-27"]
        assert degree.plan_validation_enabled is False
        tree = project_offerings(degree_id)
        assert {area for semester in tree.values() for area in semester} <= set(degree.course_areas)
        assert all(course["lp"] for semester in tree.values() for area in semester.values() for courses in area.values() for course in courses)

    bsc_lectures = get_course_bucket(BSC, "wise26-27/physikalische_chemie/vl")["courses"]
    atombau = next(course for course in bsc_lectures if course["title"] == "Atombau und chemische Bindung")
    assert atombau["lp"] == 8


def test_changing_topic_modules_explain_how_they_count():
    wahlbereich = get_course_bucket(MSC, "sose26/wahlbereich/vl")["courses"]
    medicinal = next(course for course in wahlbereich if course["title"].startswith("Medizinische Chemie"))

    assert medicinal["module_catalog_name"] == "Moderne Aspekte der Chemie A"
    assert "Moderne Aspekte der Chemie A, B and C" in medicinal["credit_note"]


def test_heuristic_fallback_uses_chemie_terms():
    message = "Wann sollte ich das Organisch-Chemische Grundpraktikum machen?"

    assert heuristic_classify(message) == "off_topic"
    assert heuristic_classify(message, get_degree(BSC).prompts.fallback_domain_terms) == "degree_question"
