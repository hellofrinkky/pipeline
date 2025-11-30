import gspread

try:
    # Connect to Google Sheets
    gc = gspread.service_account(filename='credentials.json')
    
    # Try to open the spreadsheet
    sh = gc.open("Movies Dashboard Data")
    
    print("✅ Google Sheets connected successfully!")
    print(f"📊 Spreadsheet: {sh.title}")
    print(f"🔗 URL: {sh.url}")
    print(f"📄 Worksheets: {len(sh.worksheets())}")
    
except FileNotFoundError:
    print("❌ credentials.json not found!")
    print("💡 Make sure credentials.json is in the project folder")
    
except gspread.exceptions.SpreadsheetNotFound:
    print("❌ Spreadsheet 'Movies Dashboard Data' not found!")
    print("💡 Make sure you:")
    print("   1. Created a Google Sheet named 'Movies Dashboard Data'")
    print("   2. Shared it with the service account email")
    
except Exception as e:
    print(f"❌ Error: {e}")
