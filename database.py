from pymongo import MongoClient
import os, random
from dotenv import load_dotenv
from resend_api import send_welcome_email

load_dotenv()
mongo_uri = os.getenv("MONGODB_URI")
if not mongo_uri:
    raise RuntimeError("MONGODB_URI is not set")

client = MongoClient(mongo_uri)
    
db = client["astro_db"]
collection = db["astro_users"]
coll_1 = db["courses"]

def sign_up(name, email):
    user_id = f"ASTRO_{random.randint(10,99)}"
    
    if collection.find_one({"email": email}):
        print("Already a member")
    
    else:
        user = {
            "_id": user_id,
            "name": name,
            "email": email
        }
        collection.insert_one(user)
        
        try:
            send_welcome_email(name, email, user_id)
        except Exception as e:
            print("Email sending failed:", e)
        
def log_in(astro_id):
    if collection.find_one({"_id": astro_id}):
        astro_user = collection.find_one({"_id": astro_id})
        if astro_user:
            return astro_user.get('name')
    
def lesson():
    course = coll_1.find_one()
    return len(course)
    
if __name__ == "__main__":
    try: 
        client.admin.command("ping")
        print("MongoDB Atlas connected successfully!")
    except Exception as e:
        print("Connection failed:", e)    