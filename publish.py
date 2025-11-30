import pandas as pd
from sqlalchemy import create_engine
import gspread
from gspread_dataframe import set_with_dataframe

DB_URL = "postgresql://admin:admin123@localhost:5432/movies_db"

def publish_to_sheets():
    print("🔄 Starting data publication to Google Sheets...")
    
    # Connect to PostgreSQL
    engine = create_engine(DB_URL)
    
    # Connect to Google Sheets
    gc = gspread.service_account(filename='credentials.json')
    
    # Open spreadsheet (you need to create this first and share with service account)
    spreadsheet_name = "Movies Dashboard Data"
    sh = gc.open(spreadsheet_name)
    
    # Tables to export
    tables = {
        'movies_clean': 'Movies',
        'genre_revenue': 'Genre Revenue',
        'yearly_trends': 'Yearly Trends',
        'top_directors': 'Top Directors',
        'country_ratings': 'Country Ratings'
    }
    
    for table_name, sheet_name in tables.items():
        print(f"📤 Exporting {table_name}...")
        
        # Read from PostgreSQL
        df = pd.read_sql(f"SELECT * FROM production.{table_name}", engine)
        
        # Limit rows for Google Sheets (max 5M cells)
        # Adjust this number based on your needs
        max_rows = 100000  # เพิ่มเป็น 100,000 แถว
        if len(df) > max_rows:
            df = df.head(max_rows)
            print(f"⚠️  Limited to {max_rows:,} rows")
        
        # Create or get worksheet
        try:
            worksheet = sh.worksheet(sheet_name)
            worksheet.clear()
        except:
            worksheet = sh.add_worksheet(title=sheet_name, rows=len(df)+1, cols=len(df.columns))
        
        # Upload data
        set_with_dataframe(worksheet, df)
        print(f"✅ {sheet_name} uploaded ({len(df)} rows)")
    
    print(f"✅ All data published to Google Sheets: {spreadsheet_name}")

if __name__ == "__main__":
    publish_to_sheets()
