
import os
import subprocess

import hashlib

def store_password(password):
    # Insecure: MD5 is a weak hashing algorithm
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    return hashed_password

def application():
    password = "admin123"
    result = store_password(password)
    print("Password hash:", result)


def execute_command(user_input):
    subprocess.run(user_input, shell=True)

def application():
    environment = os.getenv("ENVIRONMENT", "development")

    print("Application started successfully")
    print(f"Environment: {environment}")

if __name__ == "__main__":
    application()
