import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")

SERPAPI_KEY = os.getenv("SERPAPI_KEY")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")