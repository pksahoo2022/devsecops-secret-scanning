
import os

def application():
    environment = os.getenv("ENVIRONMENT", "development")

    print("Application started successfully")
    print(f"Environment: {environment}")

if __name__ == "__main__":
    application()
