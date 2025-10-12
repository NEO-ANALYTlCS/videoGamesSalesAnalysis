import pandas as pd
import numpy as np
import re
import os
from ast import literal_eval
from pathlib import Path

# -------------------------------
# Cleaning games.csv
# -------------------------------

# Paths
RAW_PATH = Path("../../data/raw/games.csv")
PROCESSED_PATH = Path("../../data/processed/games_clean.csv")

# Load raw data
games = pd.read_csv(RAW_PATH)

# -------------------------------
# Release Date
# -------------------------------
games['Release Date'] = pd.to_datetime(games['Release Date'], format='%d-%b-%y', errors='coerce')
games['Release Date'] = games['Release Date'].fillna('Unknown')



# -------------------------------
# Missing Values
# -------------------------------
# Fill missing with empty list
if 'Team' in games.columns:
    games['Team'] = games['Team'].apply(lambda x: [] if pd.isna(x) else x)

# Fill missing with empty string
if 'Summary' in games.columns:
    games['Summary'] = games['Summary'].apply(lambda x: str(x).strip('"') if pd.notna(x) else "No summary available.")




# -------------------------------
# Numeric columns
# -------------------------------
numeric_cols = ['Rating', 'Times Listed', 'Number of Reviews', 'Plays', 'Playing', 'Backlogs', 'Wishlist']

for col in numeric_cols:
    if col in games.columns:
        games[col] = games[col].astype(str).str.replace('K', '000', regex=False).str.replace('M', '000000', regex=False)
        games[col] = pd.to_numeric(games[col], errors='coerce')
        median_val = games[col].median()
        games[col] = games[col].fillna(median_val)
        games[col] = games[col].apply(lambda x: x if x >= 0 else median_val)

# -------------------------------
# Team & Genres parsing
# -------------------------------
def parse_list_column(col):
    parsed = []
    for val in col:
        # Check for missing or empty values safely
        if val is None or (isinstance(val, float) and np.isnan(val)) or (isinstance(val, (list, np.ndarray)) and len(val) == 0):
            parsed.append([])
        else:
            try:
                # If it's a string representation of a list
                parsed.append(literal_eval(val))
            except:
                # Otherwise split by comma
                parsed.append([v.strip() for v in str(val).split(',')])
    return parsed

# -------------------------------
# Text cleaning
# -------------------------------
def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text)
    # Remove extra whitespaces and non-ASCII
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', '', text)
    return text.strip()

games['Summary'] = games['Summary'].apply(clean_text)

# -------------------------------
# Reviews
# -------------------------------
def parse_reviews(val):
    if pd.isna(val):
        return []
    try:
        return [clean_text(r) for r in literal_eval(val)]
    except:
        return [clean_text(val)]

if 'Reviews' in games.columns:
    games['Reviews'] = games['Reviews'].apply(parse_reviews)

# -------------------------------
# Title normalization
# -------------------------------
def normalize_title(title):
    title = str(title).lower()
    title = re.sub(r'[^a-z0-9 ]+', '', title)
    title = title.strip()
    return title

games['Title_normalized'] = games['Title'].apply(normalize_title)

# -------------------------------
# Feature engineering
# -------------------------------
games['Total_Interactions'] = games[['Plays', 'Playing', 'Backlogs', 'Wishlist']].sum(axis=1)

# -------------------------------
# Remove duplicates
# -------------------------------
games.drop_duplicates(subset='Title_normalized', inplace=True)

# Save cleaned CSV
games.to_csv(PROCESSED_PATH, index=False)
print("games.csv cleaned and saved at:", PROCESSED_PATH)

# -------------------------------
# Cleaning vgsales.csv
# -------------------------------

# Paths
RAW_PATH = Path("../../data/raw/vgsales.csv")
PROCESSED_PATH = Path("../../data/processed/vgsales_clean.csv")

# Load raw data
vgsales = pd.read_csv(RAW_PATH)

# -------------------------------
# Year as numeric
# -------------------------------
vgsales['Year'] = pd.to_numeric(vgsales['Year'], errors='coerce')

# -------------------------------
# Missing Values
# -------------------------------

# Fill missing with median
if 'Year' in vgsales.columns:
    median_year = vgsales['Year'].median()
    vgsales['Year'] = vgsales['Year'].fillna(median_year)

# Fill missing with 'Unknown'
if 'Publisher' in vgsales.columns:
    vgsales['Publisher'] = vgsales['Publisher'].fillna('Unknown')

# -------------------------------
# Sales columns
# -------------------------------
sales_cols = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales', 'Global_Sales']
for col in sales_cols:
    vgsales[col] = pd.to_numeric(vgsales[col], errors='coerce').fillna(0)

# Correct Global Sales if mismatch
vgsales['Global_Sales'] = vgsales[['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales']].sum(axis=1)

# -------------------------------
# Name normalization
# -------------------------------
def normalize_name(name):
    name = str(name).lower()
    name = re.sub(r'[^a-z0-9 ]+', '', name)
    name = name.strip()
    return name

vgsales['Name_normalized'] = vgsales['Name'].apply(normalize_name)

# -------------------------------
# Remove duplicates
# -------------------------------
vgsales.drop_duplicates(subset=['Name_normalized', 'Platform', 'Year'], inplace=True)

# Save cleaned CSV
vgsales.to_csv(PROCESSED_PATH, index=False)
print("vgsales.csv cleaned and saved at:", PROCESSED_PATH)
