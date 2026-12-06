import os
import asyncio
import csv
import certifi
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

# Load environment variables (.env file)
load_dotenv()

async def export_users_to_csv():
    # Retrieve MongoDB connection string
    mongo_uri = os.getenv("MONGO_URI") or os.getenv("MONGO_DETAILS")
    if not mongo_uri:
        print("Error: MONGO_URI not found in your environment variables.")
        return

    print("Connecting to the database...")
    client = AsyncIOMotorClient(mongo_uri, tlsCAFile=certifi.where())
    db = client.digital_carrier # Targeting your specific database

    print("Fetching user data...")
    # Query all documents in the 'users' collection
    cursor = db.users.find({})
    users = await cursor.to_list(length=None) 

    if not users:
        print("No users found in the database.")
        return

    csv_filename = "student_data_export.csv"
    
    # Open CSV file and write data
    with open(csv_filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        # Write CSV Headers
        writer.writerow(["Full Name", "Academic Year (Class)", "Email ID"])
        
        count = 0
        for user in users:
            # Safely access the nested 'profile' dictionary
            profile = user.get("profile", {})
            full_name = profile.get("fullName", "Not Provided")
            academic_year = profile.get("academicYear", "Not Provided")
            email = user.get("email", "Not Provided")
            
            # Write the row
            writer.writerow([full_name, academic_year, email])
            count += 1

    print(f"✅ Successfully exported {count} users to '{csv_filename}'.")

if __name__ == "__main__":
    # Run the asynchronous function
    asyncio.run(export_users_to_csv())