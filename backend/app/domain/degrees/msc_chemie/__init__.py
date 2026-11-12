"""FU Berlin M.Sc. Chemie, 2024 study and examination regulations as amended in 2026.

Provides the rules catalogue (including the 2023 admission regulations) and the
canonical module list. There are no course offerings yet, and deterministic
study-plan validation is not available.
"""

from app.domain.catalog_data import module_names
from app.domain.degrees.definition import DegreeDefinition
from app.domain.degrees.msc_chemie import prompts
from app.domain.degrees.msc_chemie.degree_rules import validate_study_plan
from app.domain.degrees.msc_chemie.program_rules import get_program_rules
from app.domain.degrees.prompt_builder import build_prompts, study_plan_schema
from app.domain.study_plan import StudyPlan


def enrich_study_plan(plan: StudyPlan) -> StudyPlan:
    """Leave plans unchanged; there is no deterministic Chemie validator yet."""
    return plan


PLAN_VALIDATION_ENABLED = False

DEGREE = DegreeDefinition(
    id="msc_chemie",
    display_name="M.Sc. Chemie",
    regulation="2024 Studien- und Pruefungsordnung (FU-Mitteilungen 17/2024), amended 2026 (13/2026)",
    prompts=build_prompts(prompts.SPEC, plan_validation_enabled=PLAN_VALIDATION_ENABLED),
    get_program_rules=get_program_rules,
    validate_study_plan=validate_study_plan,
    study_plan_schema=study_plan_schema(prompts.SPEC),
    enrich_study_plan=enrich_study_plan,
    course_areas=(
        "wahlpflicht_anorganisch",
        "wahlpflicht_organisch",
        "wahlpflicht_physikalisch",
        "wahlpflicht_uebergreifend",
        "projekt",
        "spezialisierung",
        "wahlbereich",
    ),
    plan_validation_enabled=PLAN_VALIDATION_ENABLED,
    course_modules=module_names("msc_chemie"),
)
