-- ============================================================
-- queries.sql — Zoo Survey Analysis
-- All queries from sql_tutorial.md, ready to copy and paste.
-- Run using: python3 run_query.py
-- ============================================================


-- ── PART 1: BASICS ──────────────────────────────────────────

-- See the first 10 rows of Survey 1
SELECT first_word, opinion_rating, feelings
FROM survey1
LIMIT 10;

-- See the first 10 rows of Survey 2
SELECT purpose, belong_captivity, feel, non_anthro_score
FROM survey2
LIMIT 10;

-- Count how many responses in each survey
SELECT COUNT(*) FROM survey1;
SELECT COUNT(*) FROM survey2;


-- ── PART 2: WHERE FILTERING ──────────────────────────────────

-- Everyone who said animals should NOT be in zoos
SELECT first_word, feelings, opinion_rating
FROM survey1
WHERE animals_belong_in_zoos = 'No';

-- Low-opinion respondents (rating 1 or 2)
SELECT first_word, opinion_rating, trust_animal_welfare
FROM survey1
WHERE opinion_rating <= 2;

-- People who said No to captivity AND have a low opinion rating
SELECT age_range, feelings, questioned_ethics
FROM survey1
WHERE animals_belong_in_zoos = 'No'
AND opinion_rating <= 2;

-- Anyone who felt Guilty OR Sad
SELECT age_range, gender, feelings
FROM survey1
WHERE feelings LIKE '%Guilty%'
OR feelings LIKE '%Sad%';

-- Anyone who felt Guilty (LIKE handles multi-select semicolon fields)
SELECT age_range, gender, feelings
FROM survey1
WHERE feelings LIKE '%Guilty%';


-- ── PART 3: COUNT + GROUP BY ─────────────────────────────────

-- How many people said Yes / No / Depends / Not sure to captivity?
SELECT animals_belong_in_zoos, COUNT(*) AS count
FROM survey1
GROUP BY animals_belong_in_zoos;

-- Captivity belief by age group
SELECT age_range, animals_belong_in_zoos, COUNT(*) AS count
FROM survey1
GROUP BY age_range, animals_belong_in_zoos;

-- Average zoo opinion rating by captivity belief
SELECT animals_belong_in_zoos, AVG(opinion_rating) AS avg_rating
FROM survey1
GROUP BY animals_belong_in_zoos;

-- Total emotion counts across all Survey 2 respondents
SELECT
    COUNT(*) AS total,
    SUM(feel_guilty) AS felt_guilty,
    SUM(feel_sad) AS felt_sad,
    SUM(feel_hopeful) AS felt_hopeful,
    SUM(feel_curious) AS felt_curious,
    SUM(feel_uncomfortable) AS felt_uncomfortable
FROM survey2;


-- ── PART 4: ORDER BY ─────────────────────────────────────────

-- Ethics questioning frequency, most to least common
SELECT questioned_ethics, COUNT(*) AS count
FROM survey1
GROUP BY questioned_ethics
ORDER BY count DESC;

-- Age group by average non-anthropocentric score (most non-anthro first)
SELECT age_range, AVG(non_anthro_score) AS avg_score
FROM survey2
GROUP BY age_range
ORDER BY avg_score DESC;


-- ── PART 5: HAVING ───────────────────────────────────────────

-- Only show purpose categories with more than 5 responses
SELECT purpose, COUNT(*) AS count
FROM survey2
GROUP BY purpose
HAVING count > 5;

-- Age groups with average zoo opinion below 3
SELECT age_range, AVG(opinion_rating) AS avg_rating
FROM survey1
GROUP BY age_range
HAVING avg_rating < 3;


-- ── PART 6: RESEARCH QUESTIONS ───────────────────────────────

-- Q1: Does captivity belief predict walking past upsetting exhibits?
SELECT
    belong_captivity,
    COUNT(*) AS total,
    SUM(walked_by_binary) AS walked_by_count,
    ROUND(AVG(walked_by_binary) * 100, 1) AS pct_walked_by
FROM survey2
GROUP BY belong_captivity
ORDER BY pct_walked_by DESC;

-- Q2: Emotions among people who see zoo purpose as Recreational
SELECT
    SUM(feel_guilty) AS guilty,
    SUM(feel_sad) AS sad,
    SUM(feel_curious) AS curious,
    SUM(feel_hopeful) AS hopeful,
    SUM(feel_uncomfortable) AS uncomfortable,
    COUNT(*) AS total_respondents
FROM survey2
WHERE purpose = 'Recreational/Entertainment';

-- Q3: Do people who think gorillas are emotionally intelligent
--     prefer seeing them in zoos over extinction?
SELECT
    gorillas_emo_intel_binary AS believes_gorillas_feel,
    COUNT(*) AS total,
    SUM(extinct_vs_caged_binary) AS prefer_zoo_over_extinction,
    ROUND(AVG(extinct_vs_caged_binary) * 100, 1) AS pct_prefer_zoo
FROM survey2
GROUP BY gorillas_emo_intel_binary;

-- Q4: Average non-anthropocentric score by zoo purpose belief
SELECT
    purpose,
    ROUND(AVG(non_anthro_score), 2) AS avg_non_anthro_score,
    COUNT(*) AS n
FROM survey2
GROUP BY purpose
ORDER BY avg_non_anthro_score DESC;

-- Q5: Opinion rating distribution among people who felt guilty (Survey 1)
SELECT opinion_rating, COUNT(*) AS count
FROM survey1
WHERE feelings LIKE '%Guilty%'
GROUP BY opinion_rating
ORDER BY count DESC;

-- Q6: Ethics questioning frequency by captivity belief
SELECT
    animals_belong_in_zoos,
    questioned_ethics,
    COUNT(*) AS count
FROM survey1
GROUP BY animals_belong_in_zoos, questioned_ethics
ORDER BY animals_belong_in_zoos, count DESC;

-- Q7: Does willingness to visit a tech-only zoo correlate with belief alignment?
SELECT
    tech_zoo,
    ROUND(AVG(belief_alignment_code), 2) AS avg_alignment,
    COUNT(*) AS n
FROM survey2
GROUP BY tech_zoo;


-- ── PART 7: CASE WHEN ────────────────────────────────────────

-- Group opinion ratings into Low / Mid / High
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

-- Non-anthro score groups vs. wanting their child to visit a zoo
SELECT
    CASE
        WHEN non_anthro_score >= 4.5 THEN 'High non-anthro (4.5+)'
        WHEN non_anthro_score >= 3.5 THEN 'Mid non-anthro (3.5-4.4)'
        ELSE 'Low non-anthro (<3.5)'
    END AS worldview_group,
    COUNT(*) AS n,
    ROUND(AVG(CAST(child_visit_binary AS FLOAT)) * 100, 1) AS pct_want_child_to_visit
FROM survey2
GROUP BY worldview_group
ORDER BY pct_want_child_to_visit DESC;


-- ── BONUS QUERIES ─────────────────────────────────────────────

-- How many people felt ONLY positive emotions (hopeful or joyful, no guilt/sad/uncomfortable)?
SELECT COUNT(*) AS positive_only
FROM survey2
WHERE feel_hopeful = 1 OR feel_joyful = 1
AND feel_guilty = 0
AND feel_sad = 0
AND feel_uncomfortable = 0;

-- Trust in animal welfare vs. first word mentioned (Survey 1)
SELECT trust_animal_welfare, first_word, COUNT(*) AS count
FROM survey1
GROUP BY trust_animal_welfare, first_word
ORDER BY trust_animal_welfare, count DESC;

-- Photo of a sad animal × social media unease: how many do both?
SELECT
    photo_sad_binary,
    socials_uneasy_binary,
    COUNT(*) AS count
FROM survey2
GROUP BY photo_sad_binary, socials_uneasy_binary
ORDER BY count DESC;

-- Average non-anthro score for people who walked by an exhibit
SELECT
    walked_by_exhibit,
    ROUND(AVG(non_anthro_score), 2) AS avg_score,
    COUNT(*) AS n
FROM survey2
GROUP BY walked_by_exhibit;
