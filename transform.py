import pandas as pd
from sqlalchemy import create_engine, text

DB_URL = "postgresql://admin:admin123@localhost:5432/movies_db"

def transform_data():
    print("🔄 Starting data transformation...")
    
    engine = create_engine(DB_URL)
    
    # Read from raw_data
    df = pd.read_sql("SELECT * FROM raw_data.movies", engine)
    print(f"✅ Loaded {len(df)} rows from raw_data.movies")
    
    # Data Cleaning
    df = df.dropna(subset=['Title', 'Genre', 'ReleaseYear'])
    
    # Convert data types
    numeric_cols = ['BudgetUSD', 'US_BoxOfficeUSD', 'Global_BoxOfficeUSD', 
                    'Opening_Day_SalesUSD', 'One_Week_SalesUSD', 'IMDbRating']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Feature Engineering
    df['Profit'] = df['Global_BoxOfficeUSD'] - df['BudgetUSD']
    df['ROI'] = (df['Profit'] / df['BudgetUSD'] * 100).round(2)
    df['Is_Profitable'] = df['Profit'] > 0
    
    # Create production schema
    with engine.connect() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS production"))
        conn.commit()
    
    # Save to production
    df.to_sql('movies_clean', engine, schema='production', if_exists='replace', index=False)
    print(f"✅ Transformed data saved to production.movies_clean ({len(df)} rows)")
    
    # Create aggregated tables for dashboard
    
    # 1. Revenue by Genre
    genre_stats = df.groupby('Genre').agg({
        'Global_BoxOfficeUSD': 'mean',
        'BudgetUSD': 'mean',
        'Profit': 'mean',
        'MovieID': 'count'
    }).round(2).reset_index()
    genre_stats.columns = ['Genre', 'Avg_Revenue', 'Avg_Budget', 'Avg_Profit', 'Movie_Count']
    genre_stats.to_sql('genre_revenue', engine, schema='production', if_exists='replace', index=False)
    
    # 2. Revenue by Year
    year_stats = df.groupby('ReleaseYear').agg({
        'Global_BoxOfficeUSD': 'sum',
        'MovieID': 'count'
    }).round(2).reset_index()
    year_stats.columns = ['Year', 'Total_Revenue', 'Movie_Count']
    year_stats.to_sql('yearly_trends', engine, schema='production', if_exists='replace', index=False)
    
    # 3. Top Directors
    director_stats = df.groupby('Director').agg({
        'Global_BoxOfficeUSD': 'mean',
        'MovieID': 'count'
    }).round(2).reset_index()
    director_stats = director_stats[director_stats['MovieID'] >= 3]  # At least 3 movies
    director_stats.columns = ['Director', 'Avg_Revenue', 'Movie_Count']
    director_stats = director_stats.sort_values('Avg_Revenue', ascending=False).head(50)
    director_stats.to_sql('top_directors', engine, schema='production', if_exists='replace', index=False)
    
    # 4. Rating by Country
    country_stats = df.groupby('Country').agg({
        'IMDbRating': 'mean',
        'MovieID': 'count'
    }).round(2).reset_index()
    country_stats = country_stats[country_stats['MovieID'] >= 5]
    country_stats.columns = ['Country', 'Avg_Rating', 'Movie_Count']
    country_stats.to_sql('country_ratings', engine, schema='production', if_exists='replace', index=False)
    
    print("✅ All aggregated tables created")

if __name__ == "__main__":
    transform_data()
