import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv
import os
from pathlib import Path

# -------------------------------
# Load environment variables
# -------------------------------
env_path = Path("../../.env")
load_dotenv(dotenv_path=env_path)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")

if not all([DB_USER, DB_PASSWORD, DB_NAME]):
    raise ValueError("Database credentials are not fully set in the .env file.")

# -------------------------------
# Connect to PostgreSQL
# -------------------------------
try:
    engine = create_engine(f'postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}')
    print("PostgreSQL engine created successfully.")
except SQLAlchemyError as e:
    print("Error creating PostgreSQL engine:", e)
    raise

# -------------------------------
# Load cleaned CSVs
# -------------------------------
games_path = Path("../../data/processed/games_clean.csv")
vgsales_path = Path("../../data/processed/vgsales_clean.csv")

games = pd.read_csv(games_path)
vgsales = pd.read_csv(vgsales_path)

# -------------------------------
# Upload function with chunks
# -------------------------------
def upload_to_sql(df, table_name, engine, chunksize=5000):
    try:
        df.to_sql(table_name, engine, if_exists='replace', index=False, chunksize=chunksize, method='multi')
        print(f"Table '{table_name}' uploaded successfully. Rows: {len(df)}")
    except SQLAlchemyError as e:
        print(f"Error uploading table '{table_name}':", e)
        raise

# -------------------------------
# Upload individual tables
# -------------------------------
upload_to_sql(games, "games", engine)
upload_to_sql(vgsales, "vgsales", engine)

# -------------------------------
# Create merged table
# -------------------------------
try:
    merged = pd.merge(
        games,
        vgsales,
        left_on='Title_normalized',
        right_on='Name_normalized',
        how='inner',
        suffixes=('_games', '_sales')
    )
    upload_to_sql(merged, "games_sales", engine)
except Exception as e:
    print("Error creating merged table:", e)
    raise

print("All data uploaded to PostgreSQL successfully.")
