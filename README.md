# ReWilded: Zoo Visitor Survey Analysis

SQL and Python analysis of original survey data exploring how zoo visitors think and feel about animals in captivity — part of the broader ReWilded research project examining trust, transparency, and awe in conservation experiences.

**Case study:** [amber.design/rewilded](https://amber.design)

---

## Research Questions

This analysis investigates seven questions drawn from two original surveys:

1. Does captivity belief predict whether visitors walk past upsetting exhibits?
2. What emotions do people who see zoos as recreational feel?
3. Do people who believe gorillas are emotionally intelligent prefer zoo survival over extinction?
4. How does non-anthropocentric worldview vary by zoo purpose belief?
5. How do guilt and zoo opinion ratings relate?
6. Does ethics questioning frequency vary by captivity belief?
7. Does willingness to visit a tech-only zoo correlate with belief alignment?

---

## Data

Two original surveys designed and distributed as part of the ReWilded capstone research:

| File | Description |
|---|---|
| `REFERENCE_survey1.csv` | Survey 1 — captivity beliefs, emotions, zoo opinion ratings |
| `REFERENCE_survey2.csv` | Survey 2 — non-anthropocentric scores, behavior, purpose beliefs |
| `zoo_surveys.db` | SQLite database combining both surveys |

No identifying information is included. All responses are anonymous.

---

## Files

| File | Description |
|---|---|
| `queries.sql` | All analysis queries organized by technique and research question |
| `run_query.py` | Interactive Python SQL explorer — run queries directly in the terminal |
| `setup_database.py` | Builds the SQLite database from the CSV source files |
| `sql_tutorial.md` | Annotated walkthrough of the analysis logic |

---

## How to Run

```bash
# Set up the database
python3 setup_database.py

# Open the interactive query explorer
python3 run_query.py

# Or run queries.sql directly in any SQLite client
```

---

## Methods

- Survey design and distribution
- SQLite database construction from raw CSV data
- SQL analysis: filtering, aggregation, GROUP BY, HAVING, CASE WHEN, subqueries
- Python scripting for interactive data exploration

---

## About

Part of the ReWilded project — design research exploring awe, empathy, and transparency in conservation experiences. Portfolio at [amber.design](https://amber.design)
