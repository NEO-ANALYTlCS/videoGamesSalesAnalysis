import pandas as pd
import re
import unicodedata
from pathlib import Path

# Paths
RAW_GAMES = Path("../../data/raw/games.csv")
RAW_VGSALES = Path("../../data/raw/vgsales.csv")
PROCESSED_GAMES = Path("../../data/processed/games_clean.csv")
PROCESSED_VGSALES = Path("../../data/processed/vgsales_clean.csv")

# Load CSVs
games = pd.read_csv(RAW_GAMES)
vgsales = pd.read_csv(RAW_VGSALES)

# Normalization function
def normalize_name(name):
    if pd.isna(name):
        return ''
    # Unicode normalization
    name = unicodedata.normalize('NFKD', str(name)).encode('ascii', 'ignore').decode('utf-8')
    name = name.lower()
    # Remove special characters
    name = re.sub(r'[^a-z0-9 ]', '', name)
    # Replace Roman numerals with numbers
    roman_to_int = {'iii': '3', 'ii': '2', 'iv': '4', 'v': '5'}
    for k, v in roman_to_int.items():
        name = re.sub(r'\b' + k + r'\b', v, name)
    # Remove extra spaces
    name = re.sub(r'\s+', ' ', name).strip()
    return name

# Apply normalization safely
if 'Title' in games.columns:
    games['Title_normalized'] = games['Title'].apply(normalize_name)

if 'Name' in vgsales.columns:
    vgsales['Name_normalized'] = vgsales['Name'].apply(normalize_name)

# Save cleaned files
games.to_csv(PROCESSED_GAMES, index=False)
vgsales.to_csv(PROCESSED_VGSALES, index=False)

print("Game names normalized and saved for merging.")
