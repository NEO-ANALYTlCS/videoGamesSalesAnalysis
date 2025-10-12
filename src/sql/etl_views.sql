-- -----------------------------
-- 1. TOP "Genre"S (total sales and interactions)
--    - Explode "Genre"s array and aggregate
-- -----------------------------
DROP VIEW IF EXISTS v_top_Genres;
CREATE VIEW v_top_Genres AS
WITH exploded AS (
  SELECT
    gs.*,
    trim(both ' ' from unnest(string_to_array(gs."Genres", ','))) AS genre_exploded
  FROM games_sales gs
)
SELECT
  genre_exploded AS "Genre",
  COUNT(DISTINCT exploded."Title") AS num_games,
  SUM(exploded."Total_Interactions") AS total_interactions,
  SUM(exploded."Global_Sales") AS total_sales,
  ROUND(AVG(exploded."Rating")::numeric, 2) AS avg_Rating,
  ROUND( (SUM(exploded."Global_Sales") / NULLIF(SUM(exploded."Total_Interactions"),0))::numeric, 6 ) AS sales_per_interaction
FROM exploded
GROUP BY genre_exploded
ORDER BY total_sales DESC;

-- Usage:
SELECT * FROM v_top_Genres LIMIT 20;

-- -----------------------------
-- 2. TOP PLATFORMS & "Publisher"S
-- -----------------------------
DROP VIEW IF EXISTS v_top_Platforms;
CREATE VIEW v_top_Platforms AS
SELECT
  "Platform",
  COUNT(DISTINCT "Title")         AS num_games,
  SUM("Total_Interactions")       AS total_interactions,
  SUM("Global_Sales")             AS total_sales,
  ROUND(AVG("Rating")::numeric,2) AS avg_Rating
FROM games_sales
GROUP BY "Platform"
ORDER BY total_sales DESC;
-- Usage:
SELECT * FROM v_top_Platforms;

DROP VIEW IF EXISTS v_top_Publishers;
CREATE VIEW v_top_Publishers AS
SELECT
  COALESCE(NULLIF("Publisher", ''), 'Unknown') AS publisher,
  COUNT(DISTINCT "Title")                      AS num_games,
  SUM("Total_Interactions")                    AS total_interactions,
  SUM("Global_Sales")                          AS total_sales,
  ROUND(AVG("Rating")::numeric, 2)             AS avg_Rating
FROM games_sales
GROUP BY publisher
ORDER BY total_sales DESC;
-- Usage:
SELECT * FROM v_top_Publishers LIMIT 10;

-- -----------------------------
-- 3. TOP GAMES (interactions, sales) with rankings
-- -----------------------------
DROP VIEW IF EXISTS v_top_games_ranked;
CREATE VIEW v_top_games_ranked AS
SELECT
  "Title",
  "Platform",
  "Publisher",
  "Total_Interactions",
  "Global_Sales",
  RANK() OVER (ORDER BY "Total_Interactions" DESC) AS rank_by_interactions,
  RANK() OVER (ORDER BY "Global_Sales" DESC)       AS rank_by_sales
FROM games_sales;

-- Usage:
SELECT * FROM v_top_games_ranked WHERE rank_by_sales <= 20 ORDER BY rank_by_sales;


-- -----------------------------
-- 4. CORRELATION: interactions vs global sales (and by "Platform")
-- -----------------------------
-- Overall Pearson correlation
SELECT
  corr("Total_Interactions", "Global_Sales") AS corr_interactions_Global_Sales
FROM games_sales;

-- By "Platform": correlation per "Platform" (filter "Platform"s with enough data)
WITH Platform_stats AS (
  SELECT "Platform", corr("Total_Interactions", "Global_Sales") AS corr_val, count(*) AS n
  FROM games_sales
  GROUP BY "Platform"
)
SELECT *
FROM Platform_stats
WHERE n >= 30   -- only "Platform"s with >= 30 rows to avoid noisy estimates
ORDER BY corr_val DESC;


-- -----------------------------
-- 5. YEARLY TRENDS & GROWTH METRICS
--    - Games released per year
--    - Global sales per year
--    - CAGR for top "Genre"s/"Platform"s between two years (example)
-- -----------------------------
-- Games released per year
DROP VIEW IF EXISTS v_games_per_year;
CREATE VIEW v_games_per_year AS
SELECT
    COALESCE(
        "Year",
        EXTRACT(YEAR FROM TO_DATE("Release_Date", 'YYYY-MM-DD'))::int
    ) AS year,
    COUNT(DISTINCT "Title") AS num_games
FROM games_sales
GROUP BY year
ORDER BY year;

-- Global sales per year
DROP VIEW IF EXISTS v_sales_per_year;
CREATE VIEW v_sales_per_year AS
SELECT
    COALESCE(
        "Year",
        EXTRACT(YEAR FROM TO_DATE("Release_Date", 'YYYY-MM-DD'))::int
    ) AS year,
  SUM("NA_Sales") AS na_sales,
  SUM("EU_Sales") AS eu_sales,
  SUM("JP_Sales") AS jp_sales,
  SUM("Other_Sales") AS other_sales
FROM games_sales
GROUP BY year
ORDER BY year;

-- CAGR calculation per Genre between first and last year in data
-- Explode genres and get year
WITH exploded AS (
    SELECT
        TRIM(genre) AS genre,
        COALESCE(
            "Year",
            EXTRACT(YEAR FROM TO_DATE("Release_Date", 'YYYY-MM-DD'))::int
        ) AS year,
        "Global_Sales"
    FROM games_sales,
    LATERAL unnest(string_to_array("Genres", ',')) AS genre
),

-- Get first and last year per genre
genre_years AS (
    SELECT
        genre,
        MIN(year) AS start_year,
        MAX(year) AS end_year
    FROM exploded
    GROUP BY genre
),

-- Compute sales in start and end years
genre_sales AS (
    SELECT
        e.genre,
        gy.start_year,
        gy.end_year,
        SUM(CASE WHEN e.year = gy.start_year THEN e."Global_Sales" ELSE 0 END) AS start_sales,
        SUM(CASE WHEN e.year = gy.end_year THEN e."Global_Sales" ELSE 0 END) AS end_sales
    FROM exploded e
    JOIN genre_years gy ON e.genre = gy.genre
    GROUP BY e.genre, gy.start_year, gy.end_year
)

-- Calculate CAGR
SELECT
    genre,
    POWER(end_sales::numeric / NULLIF(start_sales,0), 1.0/(end_year - start_year)) - 1 AS cagr
FROM genre_sales
WHERE start_sales > 0 
  AND end_sales > 0
  AND end_year > start_year  -- avoid division by zero
ORDER BY cagr DESC;



-- -----------------------------
-- 6. REGIONAL BREAKDOWN
--    - Share of regions for each top "Genre"/"Platform"
-- -----------------------------
DROP VIEW IF EXISTS v_Genres_region_split;
CREATE VIEW v_Genres_region_split AS
WITH exploded AS (
  SELECT 
    TRIM(genre) AS "Genre", 
    "NA_Sales", 
    "EU_Sales", 
    "JP_Sales", 
    "Other_Sales", 
    "Global_Sales"
  FROM games_sales,
       LATERAL unnest(string_to_array("Genres", ',')) AS genre
)
SELECT
  "Genre",
  SUM("NA_Sales")    AS na_sales,
  SUM("EU_Sales")    AS eu_sales,
  SUM("JP_Sales")    AS jp_sales,
  SUM("Other_Sales") AS other_sales,
  SUM("Global_Sales") AS total_sales,
  ROUND((100.0 * SUM("NA_Sales") / NULLIF(SUM("Global_Sales"),0))::numeric, 2)    AS pct_na,
  ROUND((100.0 * SUM("EU_Sales") / NULLIF(SUM("Global_Sales"),0))::numeric, 2)    AS pct_eu,
  ROUND((100.0 * SUM("JP_Sales") / NULLIF(SUM("Global_Sales"),0))::numeric, 2)    AS pct_jp,
  ROUND((100.0 * SUM("Other_Sales") / NULLIF(SUM("Global_Sales"),0))::numeric, 2) AS pct_other
FROM exploded
GROUP BY "Genre"
ORDER BY total_sales DESC;
-- Usage:
SELECT * 
FROM v_Genres_region_split



-- -----------------------------
-- 7. "Genre" x "Platform" COMBINATIONS (top performing)
-- -----------------------------
DROP VIEW IF EXISTS v_Genres_Platform;
CREATE VIEW v_Genres_Platform AS
WITH exploded AS (
  SELECT 
    "Title", 
    "Platform", 
    TRIM(genre) AS "Genre",        -- remove extra spaces
    "Total_Interactions", 
    "Global_Sales"
  FROM games_sales,
       LATERAL unnest(string_to_array("Genres", ',')) AS genre
)
SELECT
  "Genre",
  "Platform",
  COUNT(DISTINCT "Title") AS num_games,
  SUM("Total_Interactions")   AS "Total_Interactions",
  SUM("Global_Sales")         AS total_sales,
  ROUND( (SUM("Global_Sales") / NULLIF(SUM("Total_Interactions"),0))::numeric, 6) AS sales_per_interaction
FROM exploded
GROUP BY "Genre", "Platform"
ORDER BY total_sales DESC; 
-- Usage:
SELECT *
FROM v_Genres_Platform
LIMIT 20;



-- -----------------------------
-- 8. "Publisher" ANALYSIS (avg sales, median sales, top "Title"s)
-- -----------------------------
DROP VIEW IF EXISTS v_Publisher_summary;
CREATE VIEW v_Publisher_summary AS
SELECT
  "Publisher",
  COUNT(DISTINCT "Title") AS num_games,
  SUM("Global_Sales") AS total_sales,
  ROUND(AVG("Global_Sales")::numeric,4) AS avg_sales,
  PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY "Global_Sales") AS median_sales,
  ROUND(AVG("Total_Interactions")::numeric,2) AS avg_interactions
FROM games_sales
GROUP BY "Publisher"
ORDER BY total_sales DESC;


-- Top "Title"s per "Publisher" (windowed list)
DROP VIEW IF EXISTS v_top_Titles_per_Publisher;
CREATE VIEW v_top_Titles_per_Publisher AS
SELECT "Publisher", "Title", "Platform", "Global_Sales", "Total_Interactions",
       RANK() OVER (PARTITION BY "Publisher" ORDER BY "Global_Sales" DESC) AS sales_rank
FROM games_sales
ORDER BY "Publisher", sales_rank;
-- Usage:
SELECT *
FROM v_Publisher_summary
LIMIT 10;



-- -----------------------------
-- 9. OUTLIER DETECTION
--    - Games in top 1% by sales or top 1% by interactions
-- -----------------------------
DROP VIEW IF EXISTS v_outliers;
CREATE VIEW v_outliers AS
WITH stats AS (
  SELECT
    percentile_disc(0.99) WITHIN GROUP (ORDER BY "Global_Sales") AS p99_sales,
    percentile_disc(0.99) WITHIN GROUP (ORDER BY "Total_Interactions") AS p99_interactions
  FROM games_sales
)
SELECT g.*
FROM games_sales g
CROSS JOIN stats s
WHERE g."Global_Sales" >= s.p99_sales OR g."Total_Interactions" >= s.p99_interactions
ORDER BY GREATEST((g."Global_Sales" / NULLIF(s.p99_sales,0)), (g."Total_Interactions" / NULLIF(s.p99_interactions,0))) DESC;
-- Usage:
SELECT *
FROM v_outliers
LIMIT 10;


-- -----------------------------
-- 10. SALES PER ENGAGEMENT METRICS
--     - Which games and categories generate most sales per unit engagement
-- -----------------------------
DROP VIEW IF EXISTS v_sales_per_interaction;
CREATE VIEW v_sales_per_interaction AS
SELECT
  "Title",
  "Platform",
  "Publisher",
  "Total_Interactions",
  "Global_Sales",
  ROUND( ("Global_Sales" / NULLIF("Total_Interactions",0))::numeric, 6) AS sales_per_interaction
FROM games_sales
ORDER BY sales_per_interaction DESC
LIMIT 200;
-- Usage:
SELECT *
FROM v_sales_per_interaction
LIMIT 10;


