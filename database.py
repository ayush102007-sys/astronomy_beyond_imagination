from pymongo import MongoClient
import os, random
from dotenv import load_dotenv

load_dotenv()
mongo_uri = os.getenv("MONGODB_URI")
if not mongo_uri:
    raise RuntimeError("MONGODB_URI is not set")

client = MongoClient(mongo_uri)
    
db = client["astro_db"]
collection = db["astro_users"]

def sign_up(name, email):
    user_id = f"ASTRO_{random.randint(1,100)}"
    
    if collection.find_one({"email": email}):
        print("Already a member")
    
    else:
        user = {
            "_id": user_id,
            "name": name,
            "email": email
        }
        collection.insert_one(user)
    
if __name__ == "__main__":
    try: 
        client.admin.command("ping")
        print("MongoDB Atlas connected successfully!")
    except Exception as e:
        print("Connection failed:", e)    