import os

APP_NAME = "Serenity AI"
API_KEY = os.getenv("OPENAI_API_KEY", None)

# Hybrid mode switch
USE_GPT = API_KEY is not None
