
import os

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "admin")

# TEST ONLY: Intentionally exposed dummy credential
DB_PASSWORD = "MyDummyPassword123456"
AWS_ACCESS_KEY_ID = "AKIATCKATVJKSVJ5HTKI"

def connect_database():
    print(f"Connecting to database: {DB_HOST}")
    print(f"Database user: {DB_USER}")
    return True
