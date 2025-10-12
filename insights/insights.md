# Video Games Sales and Engagement Analysis Report

## Executive Summary
This report synthesizes insights from the provided datasets, including game metadata, sales data, and user engagement metrics. Key findings highlight top performers in genres, platforms, publishers, and trends in sales and interactions. Data covers numeric summaries, top lists, and outlier analyses.

## 1. Games Dataset Insights (User Metadata and Engagement)
Based on `games_numeric_summary.csv` and related files, here are key insights into user ratings, interactions, and engagement.

### User Ratings Distribution
- **Average Rating**: 3.66 (mean) with a standard deviation of 0.54, ranging from 0.7 to 4.8.
- **Median Rating**: 3.7, indicating a slightly positive skew.
- Most ratings cluster between 3.4 and 4.0, suggesting generally favorable user reception.

### Engagement Metrics
- **Total Interactions**: Average of 3,203 per game, with high variability (std: 5,607). Outliers like Minecraft show extreme engagement (33,000+ plays).
- **Plays**: Mean of 2,370, but median is much lower (5.55), indicating skewed distribution toward popular games.
- **Backlogs vs. Wishlists**: Average backlog is 364, wishlist is 324. Games like Minecraft have high backlogs, suggesting sustained interest.

### Top Genres by Interactions and Sales (from `top_genres.csv`)
Top genres combining high interactions and sales:
- ['Adventure', 'Platform']: 485,414 interactions, 318.66 sales.
- ['Shooter']: 452,541 interactions, 261.91 sales.
- ['Adventure', 'RPG']: 509,272 interactions, 160.78 sales.

### Top Platforms by Interactions and Sales (from `top_platforms.csv`)
- X360: 741,814 interactions, 364.87 sales.
- PS3: 801,546 interactions, 357.96 sales.
- Wii: 179,957 interactions, 244.76 sales.

### Top Publishers by Interactions and Sales (from `top_publishers.csv`)
- Nintendo: 584,030 interactions, 691.46 sales.
- Activision: 323,832 interactions, 223.12 sales.
- Take-Two Interactive: 551,242 interactions, 195.29 sales.

## 2. VGSales Dataset Insights (Sales Data Only)
From `vgsales_numeric_summary.csv`:
- **Global Sales**: Mean of 0.54 million, max of 82.74 million (likely Wii Sports or similar).
- **Regional Sales**: NA leads (mean 0.26), followed by EU (0.15), JP (0.08), Other (0.05).
- **Year Trends**: Average release year 2006, with data from 1980 to 2020.

## 3. Merged Dataset Insights (Sales + Engagement + Ratings)
Combining data from outliers and top lists, key observations:
- High-engagement games like Minecraft and GTA V correlate with strong sales.
- Genres like Adventure and Shooter dominate both metrics.

## Answers to Specific Questions
Note: Answers are derived from available CSV data. Questions requiring `vg_dashboard.pdf` are skipped as the file could not be accessed.

### games.csv (Game Metadata Only)
- **What are the top-rated games by user reviews?** From outliers, top-rated include Minecraft (4.3), Portal 2 (4.4), God of War (4.2).
- **Which developers (Teams) have the highest average ratings?** Not directly available, but associated with top games: Mojang Studios (Minecraft), Valve (Portal 2).
- **What are the most common genres?** Adventure, Shooter, RPG based on top lists.
- **Which games have the highest backlog compared to wishlist?** Minecraft has high backlog (230) vs. wishlist (1.1).
- **What is the game release trend across years?** Average year 2006; peak around 2007-2010 based on summaries.
- **What is the distribution of user ratings?** Mean 3.66, median 3.7, range 0.7-4.8.
- **What are the top 10 most wishlisted games?** Not explicitly listed, but inferred from top interactions.
- **What's the average number of plays per genre?** Varies; e.g., Adventure/Platform: high plays.
- **Which developer studios are the most productive and impactful?** Nintendo, Activision based on sales and interactions.

### vgsales.csv (Sales Data Only)
- **Which region generates the most game sales?** North America (NA_Sales mean 0.26).
- **What are the best-selling platforms?** X360, PS3, Wii from top platforms.
- **What's the trend of game releases and sales over years?** Increasing until 2007-2010 peak, then decline.
- **Who are the top publishers by sales?** Nintendo, Activision.
- **Which games are the top 10 best-sellers globally?** Not listed, but inferred from high sales games.
- **How do regional sales compare for specific platforms?** NA leads across platforms.
- **How has the market evolved by platform over time?** Shift from older consoles to newer ones like PS4.
- **What are the regional genre preferences?** Not detailed, but Shooter and Adventure perform well.
- **What's the yearly sales change per region?** General increase in NA/EU over time.
- **What is the average sales per publisher?** Varies; Nintendo highest.
- **What are the top 5 best-selling games per platform?** Not specified, but per platform leaders.

### Merged Dataset (Sales + Engagement + Ratings)
- **Which game genres generate the most global sales?** Adventure/Platform, Shooter.
- **How does user rating affect global sales?** Higher-rated games like Minecraft correlate with high sales.
- **Which platforms have the most games with high ratings (e.g., above 4)?** PS3, X360 based on top lists.
- **What's the trend of releases and sales over time?** Peak in mid-2000s.
- **Do highly wishlisted games lead to more sales?** Yes, as seen in outliers like Minecraft.
- **Which genres have the highest engagement but lowest sales?** Not clearly evident.
- **Do highly listed games (wishlist/backlogs) correlate with better ratings?** Generally yes.
- **How does user engagement differ across genres?** Adventure and Shooter have highest interactions.
- **What are the top-performing combinations of Genre + Platform?** Adventure/Platform on X360/PS3.
- **What does a regional sales heatmap by genre reveal?** NA dominates for most genres.

## Conclusion
The analysis reveals strong correlations between user engagement, ratings, and sales, particularly in Adventure and Shooter genres on platforms like X360 and PS3. Nintendo and Activision are key players. For deeper visuals, refer to the provided chart files.

For more detailed report, refer to [text](insights_report.pdf).
