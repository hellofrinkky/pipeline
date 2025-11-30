import pandas as pd
from sqlalchemy import create_engine

DB_URL = "postgresql://admin:admin123@localhost:5432/movies_db"

def check_data_counts():
    print("=" * 60)
    print("📊 DATA COUNT VERIFICATION")
    print("=" * 60)
    
    engine = create_engine(DB_URL)
    
    # Check raw data
    try:
        raw_count = pd.read_sql("SELECT COUNT(*) FROM raw_data.movies", engine).iloc[0, 0]
        print(f"\n✅ raw_data.movies: {raw_count:,} rows")
    except:
        print("\n❌ raw_data.movies: Not found (run ingest.py first)")
    
    # Check cleaned data
    try:
        clean_count = pd.read_sql("SELECT COUNT(*) FROM production.movies_clean", engine).iloc[0, 0]
        print(f"✅ production.movies_clean: {clean_count:,} rows")
        
        if raw_count > 0:
            kept_percent = (clean_count / raw_count) * 100
            removed = raw_count - clean_count
            print(f"\n📈 Data Quality:")
            print(f"   - Kept: {kept_percent:.1f}%")
            print(f"   - Removed: {removed:,} rows ({100-kept_percent:.1f}%)")
    except:
        print("❌ production.movies_clean: Not found (run transform.py first)")
    
    # Check aggregated tables
    print(f"\n📊 Aggregated Tables:")
    tables = ['genre_revenue', 'yearly_trends', 'top_directors', 'country_ratings']
    for table in tables:
        try:
            count = pd.read_sql(f"SELECT COUNT(*) FROM production.{table}", engine).iloc[0, 0]
            print(f"   - {table}: {count:,} rows")
        except:
            print(f"   - {table}: Not found")
    
    # Check missing values in raw data
    print(f"\n🔍 Missing Values Analysis:")
    try:
        df = pd.read_sql("SELECT * FROM raw_data.movies LIMIT 100000", engine)
        important_cols = ['Title', 'Genre', 'ReleaseYear']
        for col in important_cols:
            if col in df.columns:
                missing = df[col].isna().sum()
                missing_pct = (missing / len(df)) * 100
                print(f"   - {col}: {missing:,} missing ({missing_pct:.2f}%)")
    except:
        print("   - Cannot analyze (data not loaded)")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    check_data_counts()
