import os

APP_NAME = os.getenv("APP_NAME", "FastApi App")
DEBUG = os.getenv("DEBUG", "true").lower() == "true"