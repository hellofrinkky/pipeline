import sys
from ingest import ingest_data
from transform import transform_data
from publish import publish_to_sheets

def run_pipeline():
    print("=" * 60)
    print("🚀 MOVIES DATA PIPELINE - STARTING")
    print("=" * 60)
    
    try:
        # Step 1: Ingest
        print("\n📥 STEP 1: DATA INGESTION")
        ingest_data()
        
        # Step 2: Transform
        print("\n🔧 STEP 2: DATA TRANSFORMATION")
        transform_data()
        
        # Step 3: Publish
        print("\n📤 STEP 3: PUBLISH TO GOOGLE SHEETS")
        publish_to_sheets()
        
        print("\n" + "=" * 60)
        print("✅ PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    run_pipeline()
