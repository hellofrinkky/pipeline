import pandas as pd
from sqlalchemy import create_engine, text

DB_URL = "postgresql://admin:admin123@localhost:5432/movies_db"

def ingest_data(csv_path="movies.csv"):
    print("🔄 Starting data ingestion...")
    
    # Read CSV
    df = pd.read_csv(csv_path)
    print(f"✅ Loaded {len(df)} rows from CSV")
    
    # Connect to PostgreSQL
    engine = create_engine(DB_URL)
    
    # Create raw_data schema
    with engine.connect() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS raw_data"))
        conn.commit()
    
    # Load to raw_data.movies
    df.to_sql('movies', engine, schema='raw_data', if_exists='replace', index=False)
    print(f"✅ Data loaded to raw_data.movies")

if __name__ == "__main__":
    ingest_data()
