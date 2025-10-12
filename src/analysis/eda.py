import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# -------------------------------
# Paths
# -------------------------------
GAMES_PATH = Path("../../data/processed/games_clean.csv")
VGSALES_PATH = Path("../../data/processed/vgsales_clean.csv")
EDA_OUTPUT_DIR = Path("../../docs/eda")
INSIGHTS_OUTPUT_DIR = Path("../../docs/insights")

# -------------------------------
# Load data
# -------------------------------
games = pd.read_csv(GAMES_PATH)
vgsales = pd.read_csv(VGSALES_PATH)

# -------------------------------
# Basic Info & Stats
# -------------------------------
print("=== Games Data Info ===")
print(games.info())
print(games.describe(include='all'))

print("\n=== VG Sales Data Info ===")
print(vgsales.info())
print(vgsales.describe(include='all'))

# -------------------------------
# Missing Values
# -------------------------------
games_missing = games.isnull().sum()
vgsales_missing = vgsales.isnull().sum()
print("\nMissing values in games:\n", games_missing)
print("\nMissing values in vgsales:\n", vgsales_missing)

# -------------------------------
# -------------------------------
# EDA Data Visualization
# -------------------------------
# -------------------------------

# -------------------------------
# Distribution Plots (Numerical)
# -------------------------------
numeric_cols_games = ['Rating', 'Times Listed', 'Number of Reviews', 'Plays', 'Playing', 'Backlogs', 'Wishlist', 'Total_Interactions']
numeric_cols_vgsales = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales', 'Global_Sales', 'Year']

for col in numeric_cols_games:
    plt.figure(figsize=(8, 4))
    sns.histplot(games[col], kde=True, bins=50)
    plt.title(f"Distribution of {col} in Games")
    plt.savefig(EDA_OUTPUT_DIR / f"games_{col}_dist.png")
    plt.close()

for col in numeric_cols_vgsales:
    plt.figure(figsize=(8, 4))
    sns.histplot(vgsales[col], kde=True, bins=50)
    plt.title(f"Distribution of {col} in VG Sales")
    plt.savefig(EDA_OUTPUT_DIR / f"vgsales_{col}_dist.png")
    plt.close()

# -------------------------------
# Correlation Heatmaps
# -------------------------------
plt.figure(figsize=(10, 8))
sns.heatmap(games[numeric_cols_games].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Games Data Correlation")
plt.savefig(EDA_OUTPUT_DIR / "games_corr.png")
plt.close()

plt.figure(figsize=(10, 8))
sns.heatmap(vgsales[numeric_cols_vgsales].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("VG Sales Correlation")
plt.savefig(EDA_OUTPUT_DIR / "vgsales_corr.png")
plt.close()

# -------------------------------
# Top Games by Total Interactions
# -------------------------------
top_games = games.sort_values('Total_Interactions', ascending=False).head(20)
plt.figure(figsize=(12, 6))
sns.barplot(x='Total_Interactions', y='Title', data=top_games, palette='viridis')
plt.title("Top 20 Games by Total Interactions")
plt.tight_layout()
plt.savefig(EDA_OUTPUT_DIR / "top20_games_interactions.png")
plt.close()

# -------------------------------
# Top Games by Global Sales
# -------------------------------
top_sales = vgsales.sort_values('Global_Sales', ascending=False).head(20)
plt.figure(figsize=(12, 6))
sns.barplot(x='Global_Sales', y='Name', data=top_sales, palette='magma')
plt.title("Top 20 Games by Global Sales")
plt.tight_layout()
plt.savefig(EDA_OUTPUT_DIR / "top20_vgsales.png")
plt.close()

# -------------------------------
# Merge insights
# -------------------------------
merged = pd.merge(games, vgsales, left_on='Title_normalized', right_on='Name_normalized', how='inner')
merged.to_csv("../../data/processed/games_merged.csv", index=False)

# Correlation between Total Interactions and Global Sales
plt.figure(figsize=(8, 6))
sns.scatterplot(x='Total_Interactions', y='Global_Sales', data=merged)
plt.title("Total Interactions vs Global Sales")
plt.savefig(EDA_OUTPUT_DIR / "interactions_vs_sales.png")
plt.close()

print("EDA completed. Plots saved in:", EDA_OUTPUT_DIR)

# -------------------------------
# -------------------------------
# Insights Formulation
# -------------------------------
# -------------------------------

# -------------------------------
# Descriptive Statistics
# -------------------------------
def describe_numeric(df, cols):
    desc = df[cols].describe().T
    desc['variance'] = df[cols].var()
    desc['missing'] = df[cols].isnull().sum()
    return desc

numeric_cols_games = ['Rating', 'Times Listed', 'Number of Reviews', 'Plays', 'Playing', 'Backlogs', 'Wishlist', 'Total_Interactions']
numeric_cols_vgsales = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales', 'Global_Sales', 'Year']

games_stats = describe_numeric(games, numeric_cols_games)
vgsales_stats = describe_numeric(vgsales, numeric_cols_vgsales)

games_stats.to_csv(INSIGHTS_OUTPUT_DIR / "games_numeric_summary.csv")
vgsales_stats.to_csv(INSIGHTS_OUTPUT_DIR / "vgsales_numeric_summary.csv")

# -------------------------------
# Correlation Analysis
# -------------------------------
plt.figure(figsize=(10, 8))
sns.heatmap(games[numeric_cols_games].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Games Numeric Correlation")
plt.savefig(INSIGHTS_OUTPUT_DIR / "games_corr.png")
plt.close()

plt.figure(figsize=(10, 8))
sns.heatmap(vgsales[numeric_cols_vgsales].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("VG Sales Numeric Correlation")
plt.savefig(INSIGHTS_OUTPUT_DIR / "vgsales_corr.png")
plt.close()

plt.figure(figsize=(10, 8))
sns.heatmap(merged[['Total_Interactions', 'Global_Sales', 'Rating', 'Plays']].corr(), annot=True, cmap='viridis', fmt=".2f")
plt.title("Merged Data Correlation")
plt.savefig(INSIGHTS_OUTPUT_DIR / "merged_corr.png")
plt.close()

# -------------------------------
# Trend Analysis by Year
# -------------------------------
yearly_summary = merged.groupby('Year').agg({
    'Total_Interactions': 'sum',
    'Global_Sales': 'sum',
    'Title': 'count'
}).rename(columns={'Title': 'Games_Released'}).reset_index()

plt.figure(figsize=(12, 6))
sns.lineplot(x='Year', y='Total_Interactions', data=yearly_summary, marker='o', label='Total Interactions')
sns.lineplot(x='Year', y='Global_Sales', data=yearly_summary, marker='o', label='Global Sales')
plt.title("Yearly Total Interactions vs Global Sales")
plt.xlabel("Year")
plt.ylabel("Count / Sales")
plt.legend()
plt.savefig(INSIGHTS_OUTPUT_DIR / "yearly_trends.png")
plt.close()

# -------------------------------
# Top Genres / Platforms / Publishers
# -------------------------------
def top_categories(df, col, n=10):
    return df.explode(col).groupby(col).agg({
        'Total_Interactions': 'sum',
        'Global_Sales': 'sum'
    }).sort_values('Global_Sales', ascending=False).head(n)

top_genres = top_categories(merged, 'Genres')
top_platforms = merged.groupby('Platform').agg({'Total_Interactions': 'sum', 'Global_Sales': 'sum'}).sort_values('Global_Sales', ascending=False)
top_publishers = merged.groupby('Publisher').agg({'Total_Interactions': 'sum', 'Global_Sales': 'sum'}).sort_values('Global_Sales', ascending=False).head(10)

top_genres.to_csv(INSIGHTS_OUTPUT_DIR / "top_genres.csv")
top_platforms.to_csv(INSIGHTS_OUTPUT_DIR / "top_platforms.csv")
top_publishers.to_csv(INSIGHTS_OUTPUT_DIR / "top_publishers.csv")

import pandas as pd
from pathlib import Path

# -------------------------------
# Paths
# -------------------------------
MERGED_PATH = Path("../../data/processed/games_merged.csv")
INSIGHTS_OUTPUT_DIR = Path("../../docs/insights")
INSIGHTS_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -------------------------------
# Load merged data
# -------------------------------
merged = pd.read_csv(MERGED_PATH)

# -------------------------------
#  Average Rating per Platform
# -------------------------------
avg_rating_platform = (
    merged.groupby('Platform')['Rating']
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)
avg_rating_platform.to_csv(INSIGHTS_OUTPUT_DIR / "avg_rating_per_platform.csv", index=False)
print("Average rating per platform saved.")

# -------------------------------
# Games Released per Year
# -------------------------------
merged['Release Date'] = pd.to_datetime(merged['Release Date'], errors='coerce')
merged['Release_Year'] = merged['Release Date'].dt.year

games_per_year = (
    merged.groupby('Release_Year')['Title']
    .count()
    .sort_index()
    .reset_index()
    .rename(columns={'Title': 'Num_Games'})
)
games_per_year.to_csv(INSIGHTS_OUTPUT_DIR / "games_released_per_year.csv", index=False)
print("Games released per year saved.")

# -------------------------------
# Average Global Sales per Year
# -------------------------------
avg_sales_per_year = (
    merged.groupby('Release_Year')['Global_Sales']
    .mean()
    .sort_index()
    .reset_index()
)
avg_sales_per_year.to_csv(INSIGHTS_OUTPUT_DIR / "avg_global_sales_per_year.csv", index=False)
print("Average global sales per year saved.")

# -------------------------------
# Top Teams by Total Interactions
# -------------------------------
merged['Team'] = merged['Team'].apply(lambda x: eval(x) if isinstance(x, str) else x)
teams_exploded = merged.explode('Team')

top_teams_interactions = (
    teams_exploded.groupby('Team')['Total_Interactions']
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
top_teams_interactions.to_csv(INSIGHTS_OUTPUT_DIR / "top_teams_by_interactions.csv", index=False)
print("Top teams by total interactions saved.")

# -------------------------------
# Outlier Detection
# -------------------------------
outliers_interactions = merged[merged['Total_Interactions'] > merged['Total_Interactions'].quantile(0.95)]
outliers_sales = merged[merged['Global_Sales'] > merged['Global_Sales'].quantile(0.95)]

outliers_interactions.to_csv(INSIGHTS_OUTPUT_DIR / "outliers_interactions.csv")
outliers_sales.to_csv(INSIGHTS_OUTPUT_DIR / "outliers_sales.csv")

# -------------------------------
# Scatter Plots for Insights
# -------------------------------
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Total_Interactions', y='Global_Sales', data=merged)
plt.title("Total Interactions vs Global Sales")
plt.savefig(INSIGHTS_OUTPUT_DIR / "interactions_vs_sales.png")
plt.close()

plt.figure(figsize=(12, 6))
sns.scatterplot(x='Rating', y='Global_Sales', hue='Platform', data=merged, palette='tab10')
plt.title("Rating vs Global Sales by Platform")
plt.savefig(INSIGHTS_OUTPUT_DIR / "rating_vs_sales.png")
plt.close()

plt.figure(figsize=(12, 6))
sns.scatterplot(x='Plays', y='Global_Sales', hue='Genres', data=merged, palette='tab20', legend=False)
plt.title("Plays vs Global Sales by Genre")
plt.savefig(INSIGHTS_OUTPUT_DIR / "plays_vs_sales.png")
plt.close()

# -------------------------------
# Insight Messages
# -------------------------------
print("=== Expert-level Insights Generated ===")
print(f"Total Games: {len(games)}, Total VG Sales Entries: {len(vgsales)}, Merged Dataset: {len(merged)}")
print(f"Top Genre by Sales:\n{top_genres.head(3)}")
print(f"Top Platform by Sales:\n{top_platforms.head(3)}")
print(f"Top Publisher by Sales:\n{top_publishers.head(3)}")
print(f"Outliers (Top 5 Interactions):\n{outliers_interactions[['Title', 'Total_Interactions', 'Global_Sales']].head()}")
print(f"Outliers (Top 5 Sales):\n{outliers_sales[['Title', 'Total_Interactions', 'Global_Sales']].head()}")

print("All CSVs and plots saved in:", INSIGHTS_OUTPUT_DIR)
