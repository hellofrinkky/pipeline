from sqlalchemy import create_engine, text

DB_URL = "postgresql://admin:admin123@localhost:5432/movies_db"

try:
    engine = create_engine(DB_URL)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version()"))
        version = result.fetchone()[0]
        print("✅ PostgreSQL connected successfully!")
        print(f"📌 Version: {version[:50]}...")
except Exception as e:
    print(f"❌ Connection failed: {e}")
    print("\n💡 Make sure Docker is running:")
    print("   docker-compose up -d")
