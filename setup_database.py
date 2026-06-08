"""
setup_database.py
─────────────────
Loads Survey 1 and Survey 2 into a SQLite database called zoo_surveys.db.

SQLite is built into Python — no extra installation needed.

HOW TO RUN:
    python3 setup_database.py

WHAT IT CREATES:
    zoo_surveys.db  ←  two tables: survey1 and survey2

THEN YOU CAN:
    - Open the tutorial:  sql_tutorial.md
    - Run any query from: queries.sql
    - Or type SQL live:   python3 run_query.py
"""

import sqlite3
import csv
import os

# ── File paths ────────────────────────────────────────────────────────────────
S1_CSV = "../Survey 1/Zoo Perception & Purpose Survey.csv"
S2_CSV = "../Survey 2/Survey 2 Analysis_check2_Clear Questions.csv"
DB_PATH = "zoo_surveys.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ══════════════════════════════════════════════════════════════════════════════
# SURVEY 1
# ══════════════════════════════════════════════════════════════════════════════
cursor.execute("DROP TABLE IF EXISTS survey1")
cursor.execute("""
    CREATE TABLE survey1 (
        id                              INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp                       TEXT,
        visited_zoo                     TEXT,
        last_visit                      TEXT,
        age_range                       TEXT,
        gender                          TEXT,
        location                        TEXT,
        first_word                      TEXT,
        opinion_rating                  INTEGER,
        zoo_purpose                     TEXT,
        agree_endangered_species        TEXT,
        agree_education                 TEXT,
        agree_entertainment_over_cons   TEXT,
        agree_animals_happy             TEXT,
        trust_animal_welfare            TEXT,
        animals_belong_in_zoos          TEXT,
        feelings                        TEXT,
        questioned_ethics               TEXT,
        ethical_confidence_factors      TEXT,
        children_visit                  TEXT,
        ideal_zoo                       TEXT
    )
""")

S1_COL_MAP = {
    "Timestamp":                                                                "timestamp",
    "Have you ever visited a zoo?":                                             "visited_zoo",
    "When was your most recent zoo visit?":                                     "last_visit",
    "What is your age range?":                                                  "age_range",
    "What is your gender identity?":                                            "gender",
    "Where do you live? [city/state]":                                          "location",
    'What is the first word that comes to mind when you hear the word "zoo"?':  "first_word",
    "How would you rate your overall opinion of zoos?":                         "opinion_rating",
    "What do you believe is the main purpose of a zoo? (choose up to two)":     "zoo_purpose",
    "How much do you agree with the following statements? [Zoos play an important role in protecting endangered species.]":
                                                                                "agree_endangered_species",
    "How much do you agree with the following statements? [Zoos are primarily designed to educate the public.]":
                                                                                "agree_education",
    "How much do you agree with the following statements? [Zoos are more about entertainment than conservation.]":
                                                                                "agree_entertainment_over_cons",
    "How much do you agree with the following statements? [Most animals in zoos are happy and healthy.]":
                                                                                "agree_animals_happy",
    "How much do you agree with the following statements? [I trust that modern zoos prioritize animal welfare.]":
                                                                                "trust_animal_welfare",
    "Do you believe animals should be kept in zoos at all?":                    "animals_belong_in_zoos",
    "How do you usually feel when visiting or thinking about a zoo? (choose all that apply)":
                                                                                "feelings",
    "Have you ever questioned the ethics of zoos?":                             "questioned_ethics",
    "What would make you feel more confident that a zoo is ethical?":           "ethical_confidence_factors",
    "If you have children or plan to in the future, would you want them to visit a zoo? Why or why not?":
                                                                                "children_visit",
    "In a sentence or two, describe what an ideal zoo would look like to you. ":"ideal_zoo",
}

with open(S1_CSV, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    db_cols = list(S1_COL_MAP.values())
    rows = []
    for row in reader:
        mapped = {S1_COL_MAP[k]: v for k, v in row.items() if k in S1_COL_MAP}
        try:
            mapped["opinion_rating"] = int(mapped.get("opinion_rating", 0) or 0)
        except ValueError:
            mapped["opinion_rating"] = None
        rows.append(tuple(mapped.get(c, "") for c in db_cols))

placeholders = ", ".join(["?"] * len(db_cols))
cursor.executemany(
    f"INSERT INTO survey1 ({', '.join(db_cols)}) VALUES ({placeholders})", rows
)
print(f"✓ survey1 loaded — {len(rows)} rows")


# ══════════════════════════════════════════════════════════════════════════════
# SURVEY 2  (uses the cleaned/recoded version)
# ══════════════════════════════════════════════════════════════════════════════
cursor.execute("DROP TABLE IF EXISTS survey2")
cursor.execute("""
    CREATE TABLE survey2 (
        id                          INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp                   TEXT,
        purpose                     TEXT,
        purpose_code                INTEGER,
        belong_captivity            TEXT,
        feel                        TEXT,
        feel_curious                INTEGER,
        feel_joyful                 INTEGER,
        feel_sad                    INTEGER,
        feel_guilty                 INTEGER,
        feel_hopeful                INTEGER,
        feel_uncomfortable          INTEGER,
        feel_indifferent            INTEGER,
        belief_alignment            TEXT,
        belief_alignment_code       INTEGER,
        walked_by_exhibit           TEXT,
        walked_by_binary            INTEGER,
        pacing_response             TEXT,
        pacing_code                 INTEGER,
        funding_transparency        TEXT,
        funding_disturbed           INTEGER,
        funding_trusting            INTEGER,
        only_local_animals          TEXT,
        only_local_binary           INTEGER,
        tech_zoo                    TEXT,
        tech_zoo_binary             INTEGER,
        gorillas_dangerous          TEXT,
        gorillas_dangerous_binary   INTEGER,
        photo_sad_animal            TEXT,
        photo_sad_binary            INTEGER,
        socials_uneasy              TEXT,
        socials_uneasy_binary       INTEGER,
        cages_care_more             TEXT,
        cages_care_more_binary      INTEGER,
        gorillas_emotionally_intel  TEXT,
        gorillas_emo_intel_binary   INTEGER,
        extinct_vs_caged            TEXT,
        extinct_vs_caged_binary     INTEGER,
        child_visit                 TEXT,
        child_visit_binary          INTEGER,
        location                    TEXT,
        age_range                   TEXT,
        age_code                    INTEGER,
        gender                      TEXT,
        non_anthro_score            REAL
    )
""")

S2_COL_MAP = {
    "Timestamp":                            "timestamp",
    "Purpose":                              "purpose",
    "Recode_Purpose":                       "purpose_code",
    "BelongCaptivity_1":                    "belong_captivity",
    "Feel":                                 "feel",
    "Binary_Feel_Curious":                  "feel_curious",
    "Binary_Feel_Joyful":                   "feel_joyful",
    "Binary_Feel_Sad":                      "feel_sad",
    "Binary_Feel_Guilty":                   "feel_guilty",
    "Binary_Feel_Hopeful":                  "feel_hopeful",
    "Binary_Feel_Uncomfortable":            "feel_uncomfortable",
    "Binary_Feel_Indifferent":              "feel_indifferent",
    "Aligned_Beliefs":                      "belief_alignment",
    "Recode_Aligned_Beliefs":               "belief_alignment_code",
    "Walked_By":                            "walked_by_exhibit",
    "Binary_Walked_By":                     "walked_by_binary",
    "Feel_See_Pacing":                      "pacing_response",
    "Recode_Feel_See_Pacing":               "pacing_code",
    "Funding_1":                            "funding_transparency",
    "Funding_1_Disturbed":                  "funding_disturbed",
    "Funding_1_Trusting":                   "funding_trusting",
    "Only_Local":                           "only_local_animals",
    "Binary_Only_Local":                    "only_local_binary",
    "Tech_Only":                            "tech_zoo",
    "Binary_Tech_Only":                     "tech_zoo_binary",
    "Gorillas_Dangerous":                   "gorillas_dangerous",
    "Binary_Gorillas_Dangerous":            "gorillas_dangerous_binary",
    "Photo_Sad":                            "photo_sad_animal",
    "Binary_Photo_Sad":                     "photo_sad_binary",
    "Socials_Uneasy":                       "socials_uneasy",
    "Binary_Socials_Uneasy":               "socials_uneasy_binary",
    "Cages_Care_More":                      "cages_care_more",
    "Binary_Cages_CareMore":               "cages_care_more_binary",
    "Gorillas_Emotionally_Intelligent":     "gorillas_emotionally_intel",
    "Binary_EmoIntelGorilla":              "gorillas_emo_intel_binary",
    "Extinct_Caged":                        "extinct_vs_caged",
    "Binary_ExtinctVCaged":                "extinct_vs_caged_binary",
    "Child_Visit":                          "child_visit",
    "Binary_Child_Visit":                   "child_visit_binary",
    "Location":                             "location",
    "Age":                                  "age_range",
    "Recode_Age":                           "age_code",
    "Gender":                               "gender",
    "Non_Anthro_Score":                     "non_anthro_score",
}

INT_COLS = {
    "purpose_code","feel_curious","feel_joyful","feel_sad","feel_guilty",
    "feel_hopeful","feel_uncomfortable","feel_indifferent","belief_alignment_code",
    "walked_by_binary","pacing_code","funding_disturbed","funding_trusting",
    "only_local_binary","tech_zoo_binary","gorillas_dangerous_binary",
    "photo_sad_binary","socials_uneasy_binary","cages_care_more_binary",
    "gorillas_emo_intel_binary","extinct_vs_caged_binary","child_visit_binary","age_code",
}

def to_int(v):
    try: return int(v)
    except: return None

def to_float(v):
    try: return float(v)
    except: return None

with open(S2_CSV, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    db_cols = list(S2_COL_MAP.values())
    rows = []
    for row in reader:
        mapped = {}
        for csv_col, db_col in S2_COL_MAP.items():
            val = row.get(csv_col, "")
            if db_col in INT_COLS:
                val = to_int(val)
            elif db_col == "non_anthro_score":
                val = to_float(val)
            mapped[db_col] = val
        rows.append(tuple(mapped.get(c) for c in db_cols))

placeholders = ", ".join(["?"] * len(db_cols))
cursor.executemany(
    f"INSERT INTO survey2 ({', '.join(db_cols)}) VALUES ({placeholders})", rows
)
print(f"✓ survey2 loaded — {len(rows)} rows")

conn.commit()
conn.close()
print()
print(f"Database ready: {DB_PATH}")
print("Now open sql_tutorial.md and start querying!")
