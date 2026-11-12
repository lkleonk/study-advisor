from functools import lru_cache

from app.domain.program_rules import (
    CROSS_UNIVERSITY_RULE_SECTION_ID,
    ProgramRuleItem,
    ProgramRuleSection,
    ProgramRuleSource,
    ProgramRulesCatalogue,
)


STUDY_REGULATIONS = ProgramRuleSource(
    label="M.Sc. Chemie Studien- und Pruefungsordnung 2024 (FU-Mitteilungen 17/2024, pp. 829-879)",
    path="https://www.fu-berlin.de/service/zuvdocs/amtsblatt/2024/ab172024.pdf",
)
AMENDMENT_2026 = ProgramRuleSource(
    label="First amendment 2026 (FU-Mitteilungen 13/2026, p. 506)",
    path="https://www.fu-berlin.de/service/zuvdocs/amtsblatt/2026/ab132026.pdf",
    note="Renames the radiochemistry Wahlpflicht module and changes the inorganic specialisation modules.",
)
ADMISSION_REGULATIONS = ProgramRuleSource(
    label="M.Sc. Chemie Zugangssatzung 2023 (FU-Mitteilungen 14/2023, pp. 343-345)",
    path="https://www.fu-berlin.de/service/zuvdocs/amtsblatt/2023/ab142023.pdf",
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

# § 7(2) as amended in 2026: (topic area, modules as (name, offering, assessment)). All 5 LP.
WAHLPFLICHT_AREAS = (
    (
        "Anorganische Chemie",
        (
            ("Koordinationschemie", "every SoSe", "written exam (120 minutes) or oral exam"),
            ("Radiochemie: Grundlagen und moderne Anwendungen", "irregular", "written exam (120 minutes) or oral exam; described in the B.Sc. Chemie regulations"),
            ("Organometallchemie", "every WiSe", "written exam (120 minutes) or oral exam"),
            ("Moderne Methoden der Strukturbestimmung", "every WiSe", "written exam (120 minutes) or oral exam"),
        ),
    ),
    (
        "Organische Chemie",
        (
            ("Fortgeschrittene Synthesemethoden", "every WiSe", "written exam (120 minutes) or oral exam"),
            ("Physikalisch-Organische Chemie", "every SoSe", "written exam (90 minutes) or oral exam; compulsory attendance"),
            ("Stereoselektive Synthese", "every SoSe", "written exam (120 minutes) or oral exam"),
            ("Naturstoffchemie und fortgeschrittene Bioorganische Chemie", "every WiSe", "written exam (90 minutes) or oral exam; Bioorganische Chemie recommended first"),
        ),
    ),
    (
        "Physikalische und Theoretische Chemie",
        (
            ("Quantenchemie", "every second semester", "written exam (120 minutes) or oral exam"),
            ("Festkörper und Grenzflächen", "every second semester", "written exam (120 minutes) or oral exam"),
            ("Statistische Thermodynamik", "every second semester", "written exam (120 minutes) or practical exam"),
            ("Moderne Methoden der Spektroskopie", "every second semester", "written exam (120 minutes) or oral exam"),
        ),
    ),
)

# § 7(4) as amended in 2026: (topic area, module names). All 5 LP.
SPECIALISATION_AREAS = (
    ("Analytische Chemie", "Instrumentelle Analytik zur Strukturaufklärung in der Organischen Chemie, Naturwissenschaftliche Messdatenerfassung, Digitale Signalprozessierung für Naturwissenschaftler, Magnetische Resonanzspektroskopie"),
    ("Anorganische Chemie", "Radiochemisches Praktikum, Angewandte Radiochemie und Strahlenschutzkurs (requires the radiochemistry Wahlpflicht module), Anorganische und Organische Fluorchemie, Moderne Aspekte der Nichtmetallchemie"),
    ("Biochemie", "Grundlagen der Biochemie, Aktuelle Themen der Biochemie (both from the B.Sc. Biochemie), Advanced Biochemistry A and Advanced Biochemistry B (both from the M.Sc. Biochemie)"),
    ("Makromolekulare Chemie", "Introduction to Macromolecular Chemistry, Advanced Macromolecular Chemistry (described in the M.Sc. Polymer Science regulations)"),
    ("Organische Chemie", "Totalsynthesen und Syntheseplanung, Supramolekulare Chemie, Homogene Übergangsmetallkatalyse, Systems Chemistry"),
    ("Physikalische Chemie", "Naturwissenschaftliche Messdatenerfassung, Digitale Signalprozessierung für Naturwissenschaftler, Chemische Prozesse an Oberflächen und Grenzflächen, Magnetische Resonanzspektroskopie, Angewandte Elektrochemie, Angewandte Physikalische Chemie, Elektronenstrukturmethoden. Modules already counted under Analytische Chemie cannot count here again."),
    ("Theoretische Chemie", "Moleküldynamik, Quantenchemische Korrelationsmethoden, Dichtefunktionaltheorie, Relativistische Quantenchemie, Quantenreaktionsdynamik, Molekulardynamik komplexer Systeme"),
    ("Nachhaltigkeit in der Chemie", "Physics and Chemistry of Sustainability A, Physics and Chemistry of Sustainability B"),
)

STUDY_PLAN = (
    ("1st semester", "Wahlpflicht: one module each in Anorganische, Organische, and Physikalische/Theoretische Chemie; Forschungsprojekt 1 (15 LP, also in the lecture-free period); Wahlmodul 1"),
    ("2nd semester", "Wahlpflicht: second modules in Anorganische and Physikalische/Theoretische Chemie; Wahlmodule 2 and 3; Forschungsprojekt 2 (15 LP) starts"),
    ("3rd semester", "Wahlpflicht: second module in Organische Chemie; themengebietsübergreifendes Modul; Spezialisierungsmodul; Wahlmodul 4; Forschungsprojekt 2 (continued)"),
    ("4th semester", "Masterarbeit with presentation of the results (30 LP)"),
)


@lru_cache(maxsize=1)
def get_program_rules() -> ProgramRulesCatalogue:
    return ProgramRulesCatalogue(
        degree_program="FU Berlin M.Sc. Chemie",
        regulation="2024 study and examination regulations (FU-Mitteilungen 17/2024), amended 2026 (13/2026)",
        catalogue_version="msc-chemie-2024-v1",
        source_note=(
            "Rules catalogue for the FU Berlin M.Sc. Chemie under the 2024 regulations as amended in 2026, "
            "which apply to students enrolled after they came into force, and the 2023 admission "
            "regulations. Official FU documents and the Prüfungsausschuss Chemie remain authoritative."
        ),
        sections=[
            ProgramRuleSection(
                id="overall-structure",
                title="Overall Structure",
                description=(
                    "The degree comprises 120 LP over a standard duration of four semesters (§§ 6, 7). The "
                    "project, specialisation, and elective areas are flexible but together always total 55 LP."
                ),
                items=[
                    ProgramRuleItem(label="Total degree volume", text="120 LP total.", minimum=120, maximum=120, unit="LP"),
                    ProgramRuleItem(label="Wahlpflichtbereich", text="35 LP of compulsory-elective modules.", minimum=35, maximum=35, unit="LP"),
                    ProgramRuleItem(
                        label="Projekt-, Spezialisierungs- und Wahlbereich",
                        text=(
                            "55 LP in total, split flexibly: 20 to 30 LP Projektbereich, 5 to 20 LP "
                            "Spezialisierungsbereich, and 15 to 20 LP Wahlbereich."
                        ),
                        minimum=55,
                        maximum=55,
                        unit="LP",
                    ),
                    ProgramRuleItem(label="Projektbereich", text="20 to 30 LP of supervised research projects.", minimum=20, maximum=30, unit="LP"),
                    ProgramRuleItem(label="Spezialisierungsbereich", text="5 to 20 LP of specialisation modules.", minimum=5, maximum=20, unit="LP"),
                    ProgramRuleItem(label="Wahlbereich", text="15 to 20 LP of elective modules.", minimum=15, maximum=20, unit="LP"),
                    ProgramRuleItem(label="Masterarbeit", text="30 LP, including the presentation of the results.", minimum=30, maximum=30, unit="LP"),
                    ProgramRuleItem(label="Regelstudienzeit", text="Four semesters."),
                    ProgramRuleItem(
                        label="Topic-area cap",
                        text=(
                            "Modules of one topic area across the Wahlpflicht, project, specialisation, and elective "
                            "areas must not exceed 30 LP in total (§ 7(6))."
                        ),
                        maximum=30,
                        unit="LP",
                    ),
                    ProgramRuleItem(
                        label="Bachelor-level modules",
                        text="Modules at bachelor level can count for at most 15 LP in total across all areas (§ 7(7)).",
                        maximum=15,
                        unit="LP",
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="compulsory-elective-modules",
                title="Compulsory-Elective Modules (Wahlpflichtbereich, 35 LP)",
                description=(
                    "Choose two 5-LP modules in each of the three chemistry topic areas (10 LP each) plus one "
                    "5-LP cross-topic module (§ 7(2)). The 2026 amendment renamed the radiochemistry module."
                ),
                items=[
                    ProgramRuleItem(label="Wahlpflicht volume", text="35 LP: 3 × 10 LP plus 5 LP.", minimum=35, maximum=35, unit="LP"),
                    *[
                        ProgramRuleItem(
                            label=f"{area} (choose two, 10 LP)",
                            text="; ".join(f"{name} (5 LP, {offering}, {assessment})" for name, offering, assessment in modules) + ".",
                            minimum=10,
                            maximum=10,
                            unit="LP",
                        )
                        for area, modules in WAHLPFLICHT_AREAS
                    ],
                    ProgramRuleItem(
                        label="Cross-topic module (choose one, 5 LP)",
                        text=(
                            "Wissenschaftliche Vorträge und Präsentationen im Fach Chemie or Lehren im Fach Chemie "
                            "(5 LP each, every semester, no module examination, compulsory attendance). In Lehren im "
                            "Fach Chemie, students lead tutorial groups of bachelor students."
                        ),
                        minimum=5,
                        maximum=5,
                        unit="LP",
                    ),
                ],
                sources=[STUDY_REGULATIONS, AMENDMENT_2026],
            ),
            ProgramRuleSection(
                id="research-projects",
                title="Research Projects (Projektbereich, 20-30 LP)",
                description=(
                    "Supervised research projects in the working groups of the Institut für Chemie und "
                    "Biochemie (§ 7(3))."
                ),
                items=[
                    ProgramRuleItem(label="Project volume", text="20 to 30 LP in total.", minimum=20, maximum=30, unit="LP"),
                    ProgramRuleItem(
                        label="Two working groups",
                        text=(
                            "Projects must come from at least two different working groups. The chosen working group "
                            "determines the topic area."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Core-area minimum",
                        text="At least 15 LP must be in Anorganische, Organische, or Physikalische und Theoretische Chemie.",
                        minimum=15,
                        unit="LP",
                    ),
                    ProgramRuleItem(
                        label="Project modules",
                        text=(
                            "Forschungsprojekt in der Anorganischen, Organischen, or Physikalischen oder Theoretischen "
                            "Chemie, and Spezialisierungsprojekt (for other chemistry topic areas), each as A (5 LP), "
                            "B (10 LP), or C (15 LP). Forschungsprojekte take about 4, 8, or 12 weeks full-time. All are "
                            "graded by a written report and have compulsory attendance."
                        ),
                    ),
                    ProgramRuleItem(
                        label="External projects",
                        text="Projects outside the Institut für Chemie und Biochemie need approval by the Prüfungsausschuss on application.",
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="specialisation-area",
                title="Specialisation Modules (Spezialisierungsbereich, 5-20 LP)",
                description=(
                    "Deepen a research- or application-oriented topic area (§ 7(4)). Wahlpflicht modules not "
                    "chosen in the Wahlpflichtbereich can also count here. All listed modules are 5 LP."
                ),
                items=[
                    ProgramRuleItem(label="Specialisation volume", text="5 to 20 LP in total.", minimum=5, maximum=20, unit="LP"),
                    *[ProgramRuleItem(label=area, text=f"{modules}.") for area, modules in SPECIALISATION_AREAS],
                    ProgramRuleItem(
                        label="Modules with changing topics",
                        text=(
                            "The Vorlesungsverzeichnis also lists open 'Spezialisierung' modules per topic area "
                            "(Anorganische, Organische, Physikalische Chemie, Nachhaltigkeit) whose lecture changes each "
                            "semester, for example Bioanorganische Chemie or Nanoporous Materials for Devices."
                        ),
                    ),
                    ProgramRuleItem(
                        label="2026 change",
                        text=(
                            "The 2026 amendment replaced the inorganic list with the four modules above, adding "
                            "Radiochemisches Praktikum."
                        ),
                    ),
                ],
                sources=[STUDY_REGULATIONS, AMENDMENT_2026],
            ),
            ProgramRuleSection(
                id="wahlbereich",
                title="Elective Area (Wahlbereich, 15-20 LP)",
                description=(
                    "Deepen chemistry or gain cross-disciplinary and career-related skills, also outside chemistry "
                    "(§ 7(5))."
                ),
                items=[
                    ProgramRuleItem(label="Wahlbereich volume", text="15 to 20 LP in total.", minimum=15, maximum=20, unit="LP"),
                    ProgramRuleItem(
                        label="At least one chemistry module",
                        text=(
                            "At least one chemistry module from the Wahlpflicht, project, or specialisation area, or one "
                            "of Moderne Aspekte der Chemie A, B, or C (5 LP each, every semester, no module examination)."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Moderne Aspekte and Wahlmodule",
                        text=(
                            "Each semester the Vorlesungsverzeichnis lists many single lectures (for example medicinal "
                            "chemistry, polymers, or electron microscopy) for Moderne Aspekte der Chemie A, B, and C, and "
                            "further courses as 'Wahlmodul'. One such course makes up one 5-LP module."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Modules not listed in the regulations",
                        text=(
                            "The Prüfungsausschuss decides on application, which should be made before taking the "
                            "module. The modules should fit the degree in a meaningful way."
                        ),
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="bachelor-modules",
                title="Bachelor Modules and Overlap",
                description="Limits on bachelor-level modules and on repeating content (§ 7(7), (8)).",
                items=[
                    ProgramRuleItem(
                        label="Bachelor-level cap",
                        text="Bachelor-level modules count for at most 15 LP in total across the Wahlpflicht, project, specialisation, and elective areas.",
                        maximum=15,
                        unit="LP",
                    ),
                    ProgramRuleItem(
                        label="No repeated content",
                        text=(
                            "Modules identical to modules already completed in the FU B.Sc. Chemie, or with large overlap "
                            "with modules already completed, cannot be chosen. In doubt, clarify with the "
                            "Prüfungsausschuss before taking the module."
                        ),
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="study-plan",
                title="Exemplary Study Plan",
                description="Recommended (not binding) sequence from Anlage 2 of the regulations.",
                items=[ProgramRuleItem(label=semester, text=modules) for semester, modules in STUDY_PLAN],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="masterarbeit",
                title="Masterarbeit",
                description="The Masterarbeit counts as 30 LP and consists of a written part and a graded talk (§ 11).",
                items=[
                    ProgramRuleItem(label="Masterarbeit volume", text="30 LP, including the presentation of the results.", minimum=30, maximum=30, unit="LP"),
                    ProgramRuleItem(
                        label="Admission",
                        text=(
                            "Last enrolled in the M.Sc. Chemie at FU Berlin and at least 60 LP of modules completed. "
                            "Confirmations from a supervisor and a second examiner must be attached to the application."
                        ),
                    ),
                    ProgramRuleItem(label="Working time", text="Six months for the written part."),
                    ProgramRuleItem(label="Length", text="20 to 80 pages, depending on the topic."),
                    ProgramRuleItem(label="Language", text="German or English."),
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
                            "Two examiners grade the written part within four weeks. A talk of about 30 minutes with "
                            "discussion takes place in the last third of the working time. The written part counts three "
                            "quarters, the talk one quarter; both must be at least 4.0."
                        ),
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="examinations",
                title="Examinations and Repetition",
                description="Rules on repeating examinations and grade improvement (§ 12).",
                items=[
                    ProgramRuleItem(label="Failed examinations", text="A failed Masterarbeit may be repeated twice; other examinations may be repeated three times."),
                    ProgramRuleItem(
                        label="Grade improvement",
                        text=(
                            "A written exam passed with 4.0 or better at the first date right after the course may be "
                            "repeated once at the next exam date; the better grade counts. Not possible for repeat "
                            "examinations."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Attendance",
                        text="Where attendance is compulsory, at least 80 % of the contact time must be attended.",
                    ),
                ],
                sources=[STUDY_REGULATIONS],
            ),
            ProgramRuleSection(
                id="admission",
                title="Admission to the Master's Programme",
                description="Access requirements and selection under the 2023 Zugangssatzung.",
                items=[
                    ProgramRuleItem(
                        label="Required degree",
                        text=(
                            "A first degree in Chemie equivalent to the FU B.Sc. Chemie. The Prüfungsausschuss decides "
                            "on equivalence."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Language",
                        text=(
                            "Applicants whose degree was not taught in German or English must prove sufficient German "
                            "and/or English, usually DSH 2 for German or B2 (CEFR) for English."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Application deadlines",
                        text="15 January for the summer semester and 31 May for the winter semester, through the FU online application.",
                    ),
                    ProgramRuleItem(
                        label="Applying before graduating",
                        text=(
                            "Possible if at least two thirds of the programme are graded, the Bachelorarbeit is registered, "
                            "and it can be finished in the current semester. The current average grade is used."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Selection",
                        text=(
                            "Up to 90 points: up to 60 for the final grade of the previous degree and up to 30 for a "
                            "selection interview of about 10 minutes on motivation and suitability."
                        ),
                    ),
                ],
                sources=[ADMISSION_REGULATIONS],
            ),
            ProgramRuleSection(
                id="advising-and-abroad",
                title="Advising, Study Abroad, and Transition",
                description="Advising, the recommended study-abroad window, and the transition from the 2013 regulations (§§ 4, 13, 15).",
                items=[
                    ProgramRuleItem(
                        label="Study advising",
                        text=(
                            "Teachers of the programme and student advisers offer Studienfachberatung; students who have "
                            "earned less than one third of the expected LP after half of the Regelstudienzeit are offered "
                            "advising. The chair of the Prüfungsausschuss advises on examination questions."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Study abroad",
                        text=(
                            "Recommended in the 2nd or 3rd semester, based on a learning agreement with the chair of the "
                            "Prüfungsausschuss; work done as agreed is recognized."
                        ),
                    ),
                    ProgramRuleItem(
                        label="Transition from the 2013 regulations",
                        text=(
                            "Students enrolled before the 2024 regulations came into force continue under the 2013 "
                            "regulations unless they apply to switch (irrevocable). Graduating under the 2013 "
                            "regulations was guaranteed only until the end of SoSe 2026."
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
                    "Technische Universität Berlin need recognition by the Prüfungsausschuss Chemie; § 7(7) lets it "
                    "recognize modules not listed in the regulations in the specialisation and elective areas."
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
                            "Apply to the Prüfungsausschuss Chemie before taking the module, with the module description; "
                            "afterwards submit the Leistungsnachweis."
                        ),
                    ),
                    ProgramRuleItem(label="No double counting", text="The same content can only be counted once in the degree."),
                ],
                sources=CROSS_UNIVERSITY_SOURCES,
            ),
        ],
    )
