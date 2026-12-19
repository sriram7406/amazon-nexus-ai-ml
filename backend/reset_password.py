from database.connection import db
from database.security import hash_password, verify_password
from getpass import getpass

password = getpass("Enter the new password: ")
email = "testuser@gmail.com"

result = db.users.update_one(
    {"email": email},
    {"$set": {"password": hash_password(password)}}
)

print("Matched:", result.matched_count)
print("Updated:", result.modified_count)

user = db.users.find_one({"email": email})
print("Password verified:", verify_password(password, user["password"]) if user else False)
