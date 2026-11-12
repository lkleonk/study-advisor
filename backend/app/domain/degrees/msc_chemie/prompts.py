from app.domain.degrees.prompt_builder import DegreePromptSpec


SPEC = DegreePromptSpec(
    name="M.Sc. Chemie",
    regulation="the 2024 Studien- und Pruefungsordnung (FU-Mitteilungen 17/2024), amended 2026 (13/2026)",
    plan_check_scope="LP distribution, Wahlpflicht choice, research projects, or Wahlbereich selection",
    question_topics=(
        "LP requirements, Wahlpflicht modules,\n"
        "  research projects, specialisation modules, the Wahlbereich, admission, or the Masterarbeit"
    ),
    offtopic_topics_de="Modulen, LP und Studienregeln",
    offtopic_topics_en="modules, LP, and degree rules",
    course_types={
        "vl": "lecture module (lecture with tutorial or seminar)",
        "praktikum": "lab-course or research-project module",
        "seminar": "seminar module",
    },
    thesis_name="Masterarbeit",
    fallback_domain_terms=(
        "chemie",
        "chemistry",
        "praktikum",
        "forschungsprojekt",
        "research project",
        "wahlpflicht",
        "wahlbereich",
        "spezialisierung",
        "masterarbeit",
        "master thesis",
    ),
)
