# SQL Tutorial — Zoo & Rewilding Survey Data

**Data:** Zoo Perception & Purpose Survey (S1, n=~50) + Trust, Emotion, and Belief in Zoos (S2, n=~60)  
**Tool:** SQLite (built into Python — no installation needed)  
**Your database:** `zoo_surveys.db` → two tables: `survey1` and `survey2`

---

## Before You Start

**Step 1 — Create the database:**
```bash
cd sql-analysis
python3 setup_database.py
```

**Step 2 — Open the query runner:**
```bash
python3 run_query.py
```

Or paste any query from this tutorial directly into `run_query.py`'s prompt.

---

## What Is SQL?

SQL (Structured Query Language) is how you ask questions of a database.  
Think of your CSV as a spreadsheet. SQL lets you say things like:

> *"Show me every row where the person felt guilty — then count them by age group."*

Instead of manually filtering in Excel, you write one sentence of SQL and get the answer instantly, reproducibly, and in a way you can share as code.

---

## Your Two Tables

### `survey1` — Zoo Perception & Purpose (Survey 1)

| Column | What it contains |
|---|---|
| `id` | Auto-assigned row number |
| `timestamp` | When the survey was submitted |
| `visited_zoo` | "Yes" or "No" |
| `last_visit` | "Within 6 months", "1-3 years ago", etc. |
| `age_range` | "18-24", "25-34", etc. |
| `gender` | Free text |
| `location` | City/country |
| `first_word` | First word they thought of when hearing "zoo" |
| `opinion_rating` | 1–5 overall opinion of zoos |
| `zoo_purpose` | What they think the zoo's purpose is (multi-select, semicolons) |
| `agree_endangered_species` | Likert: Strongly Agree → Strongly Disagree |
| `agree_education` | Likert |
| `agree_entertainment_over_cons` | Likert |
| `agree_animals_happy` | Likert |
| `trust_animal_welfare` | Likert |
| `animals_belong_in_zoos` | "Yes" / "No" / "Depends on zoo" / "Not sure" |
| `feelings` | Emotions (multi-select, semicolon-separated) |
| `questioned_ethics` | "Frequently" / "Occasionally" / "Rarely" / "Never" |
| `ethical_confidence_factors` | Open-ended: what would make them trust a zoo |
| `children_visit` | Open-ended: would they bring kids |
| `ideal_zoo` | Open-ended: their vision |

### `survey2` — Trust, Emotion, and Belief in Zoos (Survey 2, cleaned)

| Column | What it contains |
|---|---|
| `purpose` | "Educational" / "Recreational/Entertainment" / "Conservation-driven" |
| `purpose_code` | 0=Educational, 1=Recreational, 2=Conservation |
| `belong_captivity` | "Yes" / "No" / "Depends on the zoo" |
| `feel_curious` … `feel_indifferent` | Binary (1/0): did they report this emotion? |
| `belief_alignment` | "Strongly aligned" → "Strongly conflicted" |
| `belief_alignment_code` | 1–5 scale |
| `walked_by_exhibit` | Did they ever walk past an exhibit because it was upsetting? |
| `walked_by_binary` | 1=Yes, 0=No |
| `pacing_response` | How they feel seeing a pacing animal |
| `pacing_code` | 1=Concerned, 2=Sad, 3=Very sad, 4=Deeply distressed |
| `funding_transparency` | Reaction to learning funding is for display |
| `funding_disturbed` | 1 if they'd be disturbed |
| `only_local_animals` | Would they prefer a zoo with only local wild animals? |
| `tech_zoo` | Would they visit a zoo with no live animals — only immersive tech? |
| `gorillas_dangerous` | Do they believe gorillas are dangerous? |
| `gorillas_emo_intel_binary` | Do they believe gorillas are emotionally intelligent? |
| `photo_sad_binary` | Have they photographed an animal they felt sad for? |
| `socials_uneasy_binary` | Shared zoo content on social media but felt uneasy? |
| `cages_care_more_binary` | Believe seeing animals up close makes people care more? |
| `extinct_vs_caged` | Would rather see animal in a zoo OR never see it if extinct? |
| `extinct_vs_caged_binary` | 1=prefers zoo, 0=prefers extinction over captivity |
| `child_visit` | Would they want their child to visit a zoo? |
| `child_visit_binary` | 1=Yes, 0=No |
| `non_anthro_score` | Composite score: higher = more non-anthropocentric worldview |
| `age_range` | "18-24", "25-34", etc. |
| `gender` | Self-reported |
| `location` | City/country |

---

## Part 1: Your First Query — SELECT

The most basic SQL query has two parts:
- **SELECT** — what columns do you want to see?
- **FROM** — which table?

```sql
SELECT first_word, opinion_rating, location
FROM survey1;
```

**What this does:** Shows three columns from every row in survey1.

**The asterisk `*` means "all columns":**
```sql
SELECT *
FROM survey1;
```

**Limit how many rows you see with LIMIT:**
```sql
SELECT first_word, opinion_rating, feelings
FROM survey1
LIMIT 10;
```
> Use LIMIT while exploring — your surveys have ~50–60 rows, but when you work with bigger data later, LIMIT keeps things manageable.

---

## Part 2: Filtering with WHERE

WHERE narrows down which rows to show. Think of it as the filter button in Excel — but written as a sentence.

**Basic equality:**
```sql
SELECT first_word, feelings, opinion_rating
FROM survey1
WHERE animals_belong_in_zoos = 'No';
```
> Show me everyone who said animals should NOT be in zoos. What's their first word? How do they feel?

**Comparison operators:**
```sql
SELECT first_word, opinion_rating, trust_animal_welfare
FROM survey1
WHERE opinion_rating <= 2;
```
> Show me low-opinion respondents (rating 1 or 2).

**Multiple conditions with AND:**
```sql
SELECT age_range, feelings, questioned_ethics
FROM survey1
WHERE animals_belong_in_zoos = 'No'
AND opinion_rating <= 2;
```
> Both conditions must be true.

**Either/or with OR:**
```sql
SELECT first_word, feelings
FROM survey1
WHERE feelings LIKE '%Guilty%'
OR feelings LIKE '%Sad%';
```
> At least one feeling must match.

**The LIKE operator + wildcards:**

Because `feelings` is a multi-select field stored as text ("Sad;Guilty;Curious"), you can't do `= 'Guilty'`. Instead:

```sql
SELECT age_range, gender, feelings
FROM survey1
WHERE feelings LIKE '%Guilty%';
```

`%` is a wildcard — it means "anything before or after." So `'%Guilty%'` matches any row where "Guilty" appears anywhere in the feelings field.

---

## Part 3: COUNT and GROUP BY — The Research Workhorse

This is where SQL gets powerful. Instead of looking at individual rows, you count and group them.

**COUNT all rows:**
```sql
SELECT COUNT(*)
FROM survey1;
```
> How many total responses do we have?

**COUNT grouped by a category:**
```sql
SELECT animals_belong_in_zoos, COUNT(*) AS count
FROM survey1
GROUP BY animals_belong_in_zoos;
```
> How many people said Yes / No / Depends on zoo / Not sure?

`AS count` gives the counted column a readable name.

**Group by multiple columns:**
```sql
SELECT age_range, animals_belong_in_zoos, COUNT(*) AS count
FROM survey1
GROUP BY age_range, animals_belong_in_zoos;
```
> How do captivity beliefs break down by age group?

**Average a numeric column:**
```sql
SELECT animals_belong_in_zoos, AVG(opinion_rating) AS avg_rating
FROM survey1
GROUP BY animals_belong_in_zoos;
```
> Do people who think animals shouldn't be in zoos rate zoos lower? Let's find out.

**Survey 2 — binary column sums:**
```sql
SELECT
    COUNT(*) AS total,
    SUM(feel_guilty) AS felt_guilty,
    SUM(feel_sad) AS felt_sad,
    SUM(feel_hopeful) AS felt_hopeful,
    SUM(feel_curious) AS felt_curious
FROM survey2;
```
> Because emotions are coded 1/0, SUM = total count of people who felt each emotion.

---

## Part 4: ORDER BY — Sorting Results

Add ORDER BY at the end to sort.

```sql
SELECT questioned_ethics, COUNT(*) AS count
FROM survey1
GROUP BY questioned_ethics
ORDER BY count DESC;
```
> Which ethics questioning frequency is most common? (DESC = highest first)

```sql
SELECT age_range, AVG(non_anthro_score) AS avg_score
FROM survey2
GROUP BY age_range
ORDER BY avg_score DESC;
```
> Which age group has the most non-anthropocentric worldview?

---

## Part 5: HAVING — Filtering After Grouping

WHERE filters before grouping. HAVING filters after.

```sql
SELECT purpose, COUNT(*) AS count
FROM survey2
GROUP BY purpose
HAVING count > 5;
```
> Only show purpose categories that have more than 5 responses.

```sql
SELECT age_range, AVG(opinion_rating) AS avg_rating
FROM survey1
GROUP BY age_range
HAVING avg_rating < 3;
```
> Which age groups have an average zoo opinion below neutral?

---

## Part 6: Research Questions — Applying What You Know

These are real questions from your research, written as SQL.

---

### Q1: Does believing animals shouldn't be in captivity correlate with walking past upsetting exhibits?

```sql
SELECT
    belong_captivity,
    COUNT(*) AS total,
    SUM(walked_by_binary) AS walked_by_count,
    ROUND(AVG(walked_by_binary) * 100, 1) AS pct_walked_by
FROM survey2
GROUP BY belong_captivity
ORDER BY pct_walked_by DESC;
```

---

### Q2: Which emotions are most common among people who see zoo purpose as "Recreational"?

```sql
SELECT
    SUM(feel_guilty) AS guilty,
    SUM(feel_sad) AS sad,
    SUM(feel_curious) AS curious,
    SUM(feel_hopeful) AS hopeful,
    SUM(feel_uncomfortable) AS uncomfortable,
    COUNT(*) AS total_respondents
FROM survey2
WHERE purpose = 'Recreational/Entertainment';
```

---

### Q3: Do people who believe gorillas are emotionally intelligent also prefer seeing them in zoos over extinction?

```sql
SELECT
    gorillas_emo_intel_binary AS believes_gorillas_feel,
    COUNT(*) AS total,
    SUM(extinct_vs_caged_binary) AS prefer_zoo_over_extinction,
    ROUND(AVG(extinct_vs_caged_binary) * 100, 1) AS pct_prefer_zoo
FROM survey2
GROUP BY gorillas_emo_intel_binary;
```

---

### Q4: What's the average "non-anthropocentric score" by zoo purpose belief?

```sql
SELECT
    purpose,
    ROUND(AVG(non_anthro_score), 2) AS avg_non_anthro_score,
    COUNT(*) AS n
FROM survey2
GROUP BY purpose
ORDER BY avg_non_anthro_score DESC;
```

---

### Q5: From Survey 1 — which opinion rating is most common among people who feel guilty?

```sql
SELECT opinion_rating, COUNT(*) AS count
FROM survey1
WHERE feelings LIKE '%Guilty%'
GROUP BY opinion_rating
ORDER BY count DESC;
```

---

### Q6: How often do people question zoo ethics, by their belief about captivity?

```sql
SELECT
    animals_belong_in_zoos,
    questioned_ethics,
    COUNT(*) AS count
FROM survey1
GROUP BY animals_belong_in_zoos, questioned_ethics
ORDER BY animals_belong_in_zoos, count DESC;
```

---

### Q7: Do people who'd visit a tech-only zoo also feel more aligned with their beliefs?

```sql
SELECT
    tech_zoo,
    ROUND(AVG(belief_alignment_code), 2) AS avg_alignment,
    COUNT(*) AS n
FROM survey2
GROUP BY tech_zoo;
```

---

## Part 7: CASE WHEN — Creating Categories

Sometimes you want to recode a value on the fly without changing your data.

**Example: group opinion ratings into Low / Mid / High**
```sql
SELECT
    CASE
        WHEN opinion_rating <= 2 THEN 'Low (1-2)'
        WHEN opinion_rating = 3  THEN 'Mid (3)'
        WHEN opinion_rating >= 4 THEN 'High (4-5)'
        ELSE 'Unknown'
    END AS rating_group,
    COUNT(*) AS count
FROM survey1
GROUP BY rating_group
ORDER BY count DESC;
```

**Example: label non-anthro score as low/high**
```sql
SELECT
    CASE
        WHEN non_anthro_score >= 4.5 THEN 'High non-anthro'
        WHEN non_anthro_score >= 3.5 THEN 'Mid non-anthro'
        ELSE 'Low non-anthro'
    END AS worldview_group,
    COUNT(*) AS n,
    ROUND(AVG(CAST(child_visit_binary AS FLOAT)) * 100, 1) AS pct_want_child_to_visit
FROM survey2
GROUP BY worldview_group;
```

---

## Part 8: Cross-Survey Queries

Both surveys are in the same database. You can query them together using a shared variable — in this case, **age_range** and **gender** appear in both.

**Compare emotion patterns by age across both surveys:**
```sql
-- Survey 1: who felt guilty, by age
SELECT age_range, COUNT(*) AS guilty_s1
FROM survey1
WHERE feelings LIKE '%Guilty%'
GROUP BY age_range;
```

```sql
-- Survey 2: who felt guilty, by age
SELECT age_range, SUM(feel_guilty) AS guilty_s2, COUNT(*) AS total_s2
FROM survey2
GROUP BY age_range;
```

> Run these side by side and compare. SQL doesn't auto-merge unless the columns match exactly — so separate queries and then compare is the clean approach for now.

---

## Quick Reference Card

| Goal | Syntax |
|---|---|
| See all columns | `SELECT * FROM table` |
| See specific columns | `SELECT col1, col2 FROM table` |
| Filter rows | `WHERE col = 'value'` |
| Pattern match | `WHERE col LIKE '%text%'` |
| Count rows | `SELECT COUNT(*) FROM table` |
| Count by group | `GROUP BY col` |
| Sort results | `ORDER BY col DESC` |
| Average a number | `AVG(col)` |
| Sum binary flags | `SUM(col)` |
| Filter after grouping | `HAVING COUNT(*) > 5` |
| Recode on the fly | `CASE WHEN ... THEN ... END` |

---

## What's in `queries.sql`

All the queries from this tutorial are in `queries.sql` — ready to copy and paste. Each one has a comment above it explaining what it does.

---

*Data: Zoo Perception & Purpose Survey (Survey 1) and Trust, Emotion, and Belief in Zoos (Survey 2), Amber Davis, UNT Capstone, 2025.*
