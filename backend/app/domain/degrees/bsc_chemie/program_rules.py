from functools import lru_cache

from app.domain.program_rules import (
    CROSS_UNIVERSITY_RULE_SECTION_ID,
    ProgramRuleItem,
    ProgramRuleSection,
    ProgramRuleSource,
    ProgramRulesCatalogue,
)


STUDY_REGULATIONS = ProgramRuleSource(
    label="B.Sc. Chemie Studien- und Pruefungsordnung 2024 (FU-Mitteilungen 17/2024, pp. 791-828)",
    path="https://www.fu-berlin.de/service/zuvdocs/amtsblatt/2024/ab172024.pdf",
)
AMENDMENT_2026 = ProgramRuleSource(
    label="First amendment 2026 (FU-Mitteilungen 13/2026, pp. 504-505)",
    path="https://www.fu-berlin.de/service/zuvdocs/amtsblatt/2026/ab132026.pdf",
    note="Replaces 'Grundlagen der Radiochemie' with two radiochemistry modules.",
)
ABV_REGULATIONS = ProgramRuleSource(
    label="Allgemeine ABV Studien- und Pruefungsordnung 2023 (FU-Mitteilungen 33/2023)",
    path="https://www.fu-berlin.de/service/zuvdocs/amtsblatt/2023/ab332023.pdf",
)
ABV_AMENDMENT = ProgramRuleSource(
    label="ABV amendment 2025 (FU-Mitteilungen 05/2025)",
    path="https://www.fu-berlin.de/service/zuvdocs/amtsblatt/2025/ab052025.pdf",
)

CROSS_UNIVERSITY_SOURCES = [
    ProgramRuleSource(
        label="HU Berlin Gast- und Nebenhoererschaft",
        path="https://www.hu-berlin.de/studium/nach-dem-studium/lebenslanges-lernen/gasthoerer-und-nebenhoererschaft",
    ),
    ProgramRuleSource(
        label="TU Berlin Gast- und Nebenhoererschaft",
        path="https://www.tu.berlin/studierendensekretariat/themen-a-z/gast-und-nebenhoererschaft/",
    ),
    STUDY_REGULATIONS,
]

# Compulsory topic areas of § 7(2) no. 1: (section id, title, LP, modules).
# Module: (name, LP, offering, assessment, prerequisite or None) per Anlage 1.
COMPULSORY_AREAS = (
    (
        "inorganic-chemistry",
        "Anorganische Chemie",
        33,
        (
            ("Allgemeine und Anorganische Chemie", 8, "every semester", "written exam (180 minutes)", None),
            ("Praktikum Allgemeine und Anorganische Chemie", 10, "every semester", "practical examination; compulsory attendance", None),
            ("Chemie der Metalle", 5, "every semester", "written exam (120 minutes)", "Allgemeine und Anorganische Chemie strongly recommended first"),
            ("Chemie der Nichtmetalle", 5, "every WiSe", "written exam (120 minutes)", "Allgemeine und Anorganische Chemie strongly recommended first"),
            ("Moderne Anorganische Molekül- und Festkörperchemie", 5, "every SoSe", "written exam (120 minutes)", "Chemie der Metalle and Chemie der Nichtmetalle strongly recommended first"),
        ),
    ),
    (
        "organic-chemistry",
        "Organische Chemie",
        24,
        (
            ("Grundlagen der Organischen Chemie", 7, "every semester", "written exam (180 minutes)", "Allgemeine und Anorganische Chemie strongly recommended first"),
            ("Reaktionsmechanismen der Organischen Chemie", 5, "every semester", "written exam (120 minutes)", "Grundlagen der Organischen Chemie strongly recommended first"),
            ("Organisch-Chemisches Grundpraktikum", 12, "every semester", "practical examination; compulsory attendance in the Praktikum", "requires Allgemeine und Anorganische Chemie and Grundlagen der Organischen Chemie"),
        ),
    ),
    (
        "synthesis-chemistry",
        "Synthesechemie",
        19,
        (
            ("Organische Synthesechemie und Syntheseplanung", 5, "every semester", "written exam (120 minutes)", "Grundlagen der Organischen Chemie and Reaktionsmechanismen strongly recommended first"),
            ("Praktikum Anorganische und Organische Synthesechemie", 14, "every semester", "practical examination; compulsory attendance in seminar and Praktikum", "requires Organisch-Chemisches Grundpraktikum"),
        ),
    ),
    (
        "physical-chemistry",
        "Physikalische und Theoretische Chemie",
        34,
        (
            ("Atombau und Chemische Bindung", 8, "every semester, two semesters", "written exam (120 minutes) or oral exam (about 20 minutes)", "Grundlagen der Mathematik strongly recommended first"),
            ("Chemische Thermodynamik", 6, "every semester", "written exam (120 minutes) or oral exam (about 20 minutes)", "Grundlagen der Mathematik strongly recommended first"),
            ("Physikalisch-Chemisches Grundpraktikum", 5, "every semester, two semesters (lecture first, lab second)", "practical examination; compulsory attendance in the Praktikum", "requires Grundlagen der Mathematik für das Fach Chemie and Physik für die Fächer Chemie und Biochemie"),
            ("Molekülspektroskopie", 5, "every second semester", "written exam (120 minutes) or oral exam (about 20 minutes)", "requires Atombau und Chemische Bindung"),
            ("Chemische Kinetik", 5, "every second semester", "written exam (120 minutes) or oral exam (about 20 minutes)", "Grundlagen der Mathematik strongly recommended first"),
            ("Physikalisch-Chemisches Fortgeschrittenen-Praktikum", 5, "every semester", "practical examination; compulsory attendance", "requires Chemische Thermodynamik"),
        ),
    ),
    (
        "mathematics-physics",
        "Mathematik und Physik",
        18,
        (
            ("Grundlagen der Mathematik für das Fach Chemie", 5, "every semester", "written exam (120 minutes), pass/fail only", None),
            ("Aufbaukurs Mathematik für das Fach Chemie", 5, "every semester", "written exam (120 minutes)", None),
            ("Physik für die Fächer Chemie und Biochemie", 8, "every semester, two semesters", "written exam (60 minutes), pass/fail only; compulsory attendance in tutorial and Praktikum", None),
        ),
    ),
)

# § 7(2) no. 2 as amended in 2026: (name, LP, offering, note).
COMPULSORY_ELECTIVE_MODULES = (
    ("Radiochemie: Grundlagen und moderne Anwendungen", 5, "irregular", "written exam (120 minutes) or oral exam; added by the 2026 amendment"),
    ("Radiochemisches Praktikum", 5, "irregular, can be a block course", "practical examination; requires Radiochemie: Grundlagen und moderne Anwendungen; added by the 2026 amendment"),
    ("Bioorganische Chemie", 5, "every semester", "written exam (120 minutes) or oral exam"),
    ("Introduction to Macromolecular Chemistry", 5, "see the M.Sc. Polymer Science regulations", "described in the joint M.Sc. Polymer Science regulations"),
    ("Theoretische Chemie", 5, "once per academic year", "presentation of simulation results or oral exam"),
    ("Moleküldynamik", 5, "once per academic year", "presentation of simulation results or oral exam"),
    ("Elektrochemie", 5, "once per academic year", "written exam (120 minutes) or oral exam"),
    ("Grundlagen der Biochemie", 5, "see the B.Sc. Biochemie regulations", "described in the B.Sc. Biochemie regulations"),
    ("Naturwissenschaftliche Messdatenerfassung", 5, "every semester", "written exam (120 minutes) or oral exam; can count toward ABV instead"),
    ("Nachhaltigkeit in der Chemie", 5, "irregular", "written exam (120 minutes) or oral exam; compulsory attendance in the seminar"),
)

STUDY_PLAN = (
    ("1st semester", "Allgemeine und Anorganische Chemie, Praktikum Allgemeine und Anorganische Chemie, Grundlagen der Mathematik, Physik für Chemie/Biochemie (starts)"),
    ("2nd semester", "Grundlagen der Organischen Chemie, Atombau und Chemische Bindung, Aufbaukurs Mathematik, Physik (continued), Präsentationstechniken, ABV module 1 (5 LP)"),
    ("3rd semester", "Chemie der Metalle, Reaktionsmechanismen der Organischen Chemie, Organisch-Chemisches Grundpraktikum, Chemische Thermodynamik, Physikalisch-Chemisches Grundpraktikum (starts)"),
    ("4th semester", "Organische Synthesechemie und Syntheseplanung, Molekülspektroskopie, Physikalisch-Chemisches Grundpraktikum (continued), Wahlpflicht module 1, Berufspraktikum (15 LP, into the 5th semester)"),
    ("5th semester", "Chemie der Nichtmetalle, Praktikum Anorganische und Organische Synthesechemie, Chemische Kinetik, Bachelorarbeit (starts)"),
    ("6th semester", "Moderne Anorganische Molekül- und Festkörperchemie, Physikalisch-Chemisches Fortgeschrittenen-Praktikum, Wahlpflicht module 2, ABV module 2 (5 LP), Bachelorarbeit"),
)


def _module_item(name: str, lp: int, offering: str, assessment: str, prerequisite: str | None) -> ProgramRuleItem:
    text = f"{lp} LP, offered {offering}; {assessment}."
    if prerequisite:
        text += f" Access: {prerequisite}."
    return ProgramRuleItem(label=name, text=text, minimum=lp, maximum=lp, unit="LP")


@lru_cache(maxsize=1)
def get_program_rules() -> ProgramRulesCatalogue:
    return ProgramRulesCatalogue(
        degree_program="FU Berlin B.Sc. Chemie",
        regulation="2024 study and examination regulations (FU-Mitteilungen 17/2024), amended 2026 (13/2026)",
        catalogue_version="bsc-chemie-2024-v1",
        source_note=(
            "Rules catalogue for the FU Berlin B.Sc. Chemie under the 2024 regulations as amended in 2026, "
            "which apply to students enrolled after they came into force. Official FU documents and the "
            "Prüfungsausschuss Chemie remain authoritative."
        ),
        sections=[
            ProgramRuleSection(
                id="overall-structure",
                title="Overall Structure",
                description=(
                    "The degree comprises 180 LP over a standard duration of six semesters: the Kernfach "
                    "Chemie (150 LP including the 12-LP Bachelorarbeit) plus 30 LP Allgemeine "
                    "Berufsvorbereitung (ABV) (§§ 6, 7)."
                ),
                items=[
                    ProgramRuleItem(label="Total degree volume", text="180 LP total.", minimum=180, maximum=180, unit="LP"),
                    ProgramRuleItem(label="Kernfach Chemie", text="150 LP, including the Bachelorarbeit (12 LP).", minimum=150, maximum=150, unit="LP"),
                    ProgramRuleItem(label="ABV", text="30 LP Allgemeine Berufsvorbereitung.", minimum=30, maximum=30, unit="LP"),
                    ProgramRuleItem(label="Regelstudienzeit", text="Six semesters."),
                    ProgramRuleItem(label="Language", text="Modules are taught mainly in German; some practical courses also in English."),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="kernfach-structure",
                title="Kernfach Chemie",
                description="The 150-LP Kernfach is divided into a Pflichtbereich, a Wahlpflichtbereich, and the Bachelorarbeit (§ 7).",
                items=[
                    ProgramRuleItem(label="Pflichtbereich", text="128 LP of compulsory modules in five topic areas.", minimum=128, maximum=128, unit="LP"),
                    ProgramRuleItem(label="Wahlpflichtbereich", text="10 LP: two compulsory-elective modules of 5 LP each.", minimum=10, maximum=10, unit="LP"),
                    ProgramRuleItem(label="Bachelorarbeit", text="12 LP, with an accompanying colloquium and a presentation of the results.", minimum=12, maximum=12, unit="LP"),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            *[
                ProgramRuleSection(
                    id=section_id,
                    title=f"Compulsory: {title} ({lp} LP)",
                    description=f"All modules of the topic area {title} are compulsory and total {lp} LP.",
                    items=[_module_item(*module) for module in modules],
                    sources=[STUDY_REGULATIONS],
                )
                for section_id, title, lp, modules in COMPULSORY_AREAS
            ],
            ProgramRuleSection(
                id="compulsory-elective-modules",
                title="Compulsory-Elective Modules (Wahlpflichtbereich)",
                description=(
                    "Choose two of the following modules (10 LP in total). The 2026 amendment replaced "
                    "'Grundlagen der Radiochemie' with the two radiochemistry modules."
                ),
                items=[
                    ProgramRuleItem(label="Wahlpflicht volume", text="Two modules, 10 LP in total.", minimum=10, maximum=10, unit="LP"),
                    *[
                        ProgramRuleItem(label=name, text=f"{lp} LP, offered {offering}; {note}.", minimum=lp, maximum=lp, unit="LP")
                        for name, lp, offering, note in COMPULSORY_ELECTIVE_MODULES
                    ],
                    ProgramRuleItem(
                        label="Wahlpflicht modules with changing topics",
                        text=(
                            "The Vorlesungsverzeichnis also lists a 'Wahlpflichtmodul (5 LP)' with a changing topic "
                            "(for example Atmosphärenchemie). It is not named in the regulations; confirm with the "
                            "Prüfungsausschuss that it counts."
                        ),
                    ),
                ],
                sources=[STUDY_REGULATIONS, AMENDMENT_2026],
            ),
            ProgramRuleSection(
                id="abv",
                title="Allgemeine Berufsvorbereitung (ABV)",
                description=(
                    "The 30-LP ABV area comprises a chemistry-specific module, freely chosen ABV competence "
                    "modules, and a compulsory Berufspraktikum (§ 9)."
                ),
                items=[
                    ProgramRuleItem(label="ABV total", text="30 LP in total.", minimum=30, maximum=30, unit="LP"),
                    ProgramRuleItem(
                        label="Fachnahe Zusatzqualifikationen",
                        text=(
                            "Professionelle naturwissenschaftliche Präsentationstechniken (5 LP, every semester, no "
                            "module examination, compulsory attendance) is required. Berufsfeldorientierung (5 LP, no "
                            "module examination) is recommended in addition. Naturwissenschaftliche Messdatenerfassung "
                            "(5 LP) can also count here."
                        ),
                    ),
                    ProgramRuleItem(label="Free ABV modules", text="Freely chosen modules from other ABV competence areas worth 5, 10, or 15 LP."),
                    ProgramRuleItem(
                        label="Berufspraktikum",
                        text=(
                            "A Berufspraktikum of 5, 10, or 15 LP is compulsory; 10 or 15 LP is recommended. It is "
                            "done in a suitable company, and the internship place needs approval by the "
                            "Prüfungsausschuss. It can also be done abroad; the Career Service and the "
                            "Praktikumsbeauftragte advise."
                        ),
                    ),
                    ProgramRuleItem(label="No content overlap", text="ABV modules must not match modules or work of the Kernfach."),
                ],
                sources=[STUDY_REGULATIONS, ABV_REGULATIONS, ABV_AMENDMENT],
            ),
            ProgramRuleSection(
                id="study-plan",
                title="Exemplary Study Plan",
                description="Recommended (not binding) sequence from Anlage 2 of the regulations.",
                items=[ProgramRuleItem(label=semester, text=modules) for semester, modules in STUDY_PLAN],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="bachelorarbeit",
                title="Bachelorarbeit",
                description="The Bachelorarbeit counts as 12 LP and consists of a written part and a graded talk (§ 10).",
                items=[
                    ProgramRuleItem(
                        label="Admission",
                        text=(
                            "Last enrolled in the B.Sc. Chemie at FU Berlin and at least 120 LP of modules completed. "
                            "Confirmations from a supervisor and a second examiner must be attached to the application."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Workload and deadline",
                        text=(
                            "300 hours for the written part including the colloquium, plus 60 hours for the "
                            "presentation. Deadline: 8 weeks as a block, at most 12 weeks alongside other studies."
                        ),
                    ),
                    ProgramRuleItem(label="Length", text="20 to 60 pages, depending on the topic."),
                    ProgramRuleItem(label="Language", text="German; English on application if both examiners agree."),
                    ProgramRuleItem(label="Colloquium", text="A compulsory scientific colloquium accompanies the thesis."),
                    ProgramRuleItem(label="Topic return", text="The topic can be returned once within the first four weeks."),
                    ProgramRuleItem(
                        label="External thesis",
                        text=(
                            "Possible outside the Institut für Chemie und Biochemie with approval of the "
                            "Prüfungsausschuss and a full-time examiner of the Fachbereich who agrees to grade it."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Assessment",
                        text=(
                            "Two examiners grade the written part within four weeks. A talk of about 20 minutes plus "
                            "about 20 minutes of discussion takes place in the last third of the working time. The "
                            "written part counts three quarters, the talk one quarter; both must be at least 4.0."
                        ),
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="examinations",
                title="Examinations and Repetition",
                description="Rules on repeating examinations and grade improvement (§§ 13, 14).",
                items=[
                    ProgramRuleItem(label="Failed examinations", text="A failed Bachelorarbeit may be repeated twice; other examinations may be repeated three times."),
                    ProgramRuleItem(
                        label="Grade improvement",
                        text=(
                            "A written exam passed with 4.0 or better at the first date right after the course may be "
                            "repeated once at the next exam date; the better grade counts. Not possible for repeat "
                            "examinations."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Multiple-choice exams",
                        text="Passed with at least 50 % of the points, or not more than 10 % below the average with at least 40 % of the points.",
                    ),
                    ProgramRuleItem(
                        label="Attendance",
                        text="Where attendance is compulsory, at least 80 % of the contact time must be attended.",
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="advising-and-abroad",
                title="Advising, Study Abroad, and Transition",
                description="Advising, the recommended study-abroad window, and the transition from the 2013 regulations (§§ 4, 15, 17).",
                items=[
                    ProgramRuleItem(
                        label="Study advising",
                        text=(
                            "Students who have earned less than one third of the expected LP after half of the "
                            "Regelstudienzeit are offered Studienfachberatung. The chair of the Prüfungsausschuss "
                            "advises on examination questions."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Study abroad",
                        text=(
                            "Recommended in the 4th or 5th semester, based on a learning agreement with the chair of the "
                            "Prüfungsausschuss; work done as agreed is recognized."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Transition from the 2013 regulations",
                        text=(
                            "Students enrolled before the 2024 regulations came into force continue under the 2013 "
                            "regulations unless they apply to switch (irrevocable). Graduating under the 2013 "
                            "regulations is possible until the end of WiSe 2027/28."
                        ),
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id=CROSS_UNIVERSITY_RULE_SECTION_ID,
                title="Courses at HU Berlin and TU Berlin (Nebenhörerschaft)",
                description=(
                    "Courses taken as a cross-registered student ('Nebenhörer') at Humboldt-Universität or "
                    "Technische Universität Berlin need recognition by the Prüfungsausschuss Chemie."
                ),
                items=[
                    ProgramRuleItem(
                        label="Enrollment as Nebenhörer",
                        text=(
                            "Ask the teacher of the HU/TU course for approval and submit the Nebenhörer application "
                            "described on the [HU Nebenhörerschaft page](https://www.hu-berlin.de/studium/nach-dem-studium/lebenslanges-lernen/gasthoerer-und-nebenhoererschaft) "
                            "or the [TU Nebenhörerschaft page](https://www.tu.berlin/studierendensekretariat/themen-a-z/gast-und-nebenhoererschaft/)."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Recognition at FU",
                        text=(
                            "Apply to the Prüfungsausschuss Chemie for recognition with the Leistungsnachweis and the "
                            "module description; clarify beforehand whether and how the module can count."
                        ),
                    ),
                    ProgramRuleItem(label="No double counting", text="The same content can only be counted once in the degree."),
                ],
                sources=CROSS_UNIVERSITY_SOURCES,
            ),
        ],
    )
