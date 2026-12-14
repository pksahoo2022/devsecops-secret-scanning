
import os
import subprocess

def execute_command(user_input):
    subprocess.run(user_input, shell=True)

def application():
    environment = os.getenv("ENVIRONMENT", "development")

    print("Application started successfully")
    print(f"Environment: {environment}")

if __name__ == "__main__":
    application()
