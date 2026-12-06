import os
import asyncio
import pandas as pd
import certifi
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    print("Error: MONGO_URI not found in .env file.")
    exit(1)

async def export_to_csv():
    print("Connecting to database...")
    # Connecting to the same database used in your main.py
    client = AsyncIOMotorClient(MONGO_URI, tlsCAFile=certifi.where())
    db = client.digital_carrier 

    # 1. Export Courses
    print("Fetching courses...")
    courses_cursor = db.courses.find({})
    courses_list = await courses_cursor.to_list(length=None)
    
    if courses_list:
        # Convert MongoDB ObjectId to standard string so pandas can export it cleanly
        for c in courses_list:
            c['_id'] = str(c['_id'])
            
        df_courses = pd.DataFrame(courses_list)
        df_courses.to_csv("courses_export.csv", index=False, encoding="utf-8")
        print(f"✅ Successfully exported {len(courses_list)} courses to 'courses_export.csv'")
    else:
        print("⚠️ No courses found in the database.")

    # 2. Export Scholarships
    print("Fetching scholarships...")
    scholarships_cursor = db.scholarships.find({})
    scholarships_list = await scholarships_cursor.to_list(length=None)
    
    if scholarships_list:
        for s in scholarships_list:
            s['_id'] = str(s['_id'])
            
        df_scholarships = pd.DataFrame(scholarships_list)
        df_scholarships.to_csv("scholarships_export.csv", index=False, encoding="utf-8")
        print(f"✅ Successfully exported {len(scholarships_list)} scholarships to 'scholarships_export.csv'")
    else:
        print("⚠️ No scholarships found in the database.")

if __name__ == "__main__":
    asyncio.run(export_to_csv())