# Video Games Sales & Engagement Analysis

## Overview

This project provides a comprehensive analysis of video games, combining metadata, sales, and user engagement metrics to extract actionable insights. Using SQL for data preparation and Power BI for visualization, the analysis explores trends, top performers, and correlations between ratings, sales, and user interactions.

---

## Datasets Used

1. **games.csv** – Game metadata including:

   * Title, Genre(s), Platform, Developer, Publisher
   * User Ratings, Wishlist, Backlog, Total Interactions

2. **vgsales.csv** – Game sales data including:

   * Global and regional sales (NA, EU, JP, Other)
   * Platform and publisher information
   * Release year

3. **Merged Dataset** – Combined metrics:

   * Sales, engagement, and user ratings in a single dataset
   * Used for correlation and combined insights

---

## Methodology

### 1. Data Preparation (PostgreSQL)

* Cleaned datasets using SQL views to extract key metrics:

  * `v_games_per_year` – Number of games released per year
  * `v_sales_per_year` – Total global and regional sales per year
  * `v_Genres_region_split` – Regional sales breakdown by genre
  * `v_Genres_Platform` – Sales & interactions by genre and platform
  * `v_Publisher_summary` – Publisher-level summary metrics
  * `v_top_Titles_per_Publisher` – Top titles per publisher
  * `v_outliers` – Outlier games by sales and engagement
  * `v_sales_per_interaction` – Efficiency of sales per interaction

* Calculated additional metrics:

  * Sales per interaction
  * CAGR (Compound Annual Growth Rate) for genres
  * Top-performing genres, platforms, publishers

### 2. Power BI Analysis

* Connected PostgreSQL to Power BI for interactive visualization
* Built multiple dashboards to answer business questions:

  * Game ratings and engagement distributions
  * Genre, platform, and publisher performance
  * Regional sales comparisons
  * Trends over years (releases and sales)
  * Correlations between user ratings, wishlist/backlogs, and sales

---

## Key Insights

### Games Dataset (Metadata & Engagement)

* Average rating: 3.66 (median 3.7), most games rated between 3.4–4.0
* Engagement outliers: Minecraft and GTA V with extremely high interactions
* Most popular genres: Adventure, Shooter, RPG
* Platforms with highest engagement: X360, PS3, Wii
* Developers/publishers with highest impact: Nintendo, Activision, Take-Two Interactive

### Sales Dataset

* Global sales peak: 82.74 million
* Top sales regions: NA > EU > JP > Other
* Trend: Peak releases 2007–2010, decline afterward
* Best-selling platforms: X360, PS3, Wii
* Top publishers: Nintendo, Activision

### Merged Insights (Sales + Engagement + Ratings)

* Genres like Adventure/Platform and Shooter dominate sales and engagement
* Highly wishlisted and highly-rated games correlate with strong sales
* NA dominates regional sales; JP prefers RPGs
* Platforms like PS3/X360 have most high-rated games

---

## Questions Answered

* Top-rated games and developers
* Most common genres
* Games with highest backlog vs. wishlist
* Release trends across years
* Distribution of user ratings
* Regional sales and platform trends
* Publisher and developer productivity
* Top-performing genre-platform combinations

---

## Tools & Technologies

* **EDA:** Python (pandas, sqlalchemy, python_dotenv, matplotlib, seaborn)
* **Data Preparation:** PostgreSQL (Views, Aggregations, Joins, Lateral Unnest)
* **Data Visualization & Analysis:** Power BI (Bar charts, Line charts, Scatter plots, Heatmaps, KPI cards, Histograms)
* **Reporting:** Insights summarized in CSVs and Markdown reports

---

## Conclusion

This analysis demonstrates the strong correlation between **user engagement, ratings, and global sales**, particularly in the Adventure and Shooter genres. Platforms like X360 and PS3 dominate high-rated games, while Nintendo and Activision lead as top publishers. Insights derived can guide marketing, platform focus, and genre prioritization strategies.

---

## Project Files

* [games.csv](data/raw/games.csv) – Game metadata
* [vgsales.csv](data/raw/vgsales.csv) – Sales data
* [insights.md](insights/insights.md) – Preliminary analysis and observations (REFER TO THIS FILE FOR MORE DETAILED INSIGHTS REPORT)
* [vg_dashboard.pbix](powerbi/vg_dashboard.pbix) – Interactive dashboard
* [vg_dashboard.pdf](powerbi/vg_dashboard.pdf) - Dashboard preview
* [analysis.sql](src/sql/analysis.sql) – SQL scripts for data preparation and view creation

---

## Author

**Nirmaldas Patel:**
Data Analyst / Video Games Research


