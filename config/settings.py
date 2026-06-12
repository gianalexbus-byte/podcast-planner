import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

GOOGLE_SHEETS_CREDENTIALS_JSON = os.getenv("GOOGLE_SHEETS_CREDENTIALS_JSON", "config/google_credentials.json")
GOOGLE_SPREADSHEET_ID = os.getenv("GOOGLE_SPREADSHEET_ID", "")

N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "")
ZAPIER_WEBHOOK_URL = os.getenv("ZAPIER_WEBHOOK_URL", "")

SECRET_KEY = os.getenv("SECRET_KEY", "podcast-planner-dev-key")
COOKIE_EXPIRY_DAYS = int(os.getenv("COOKIE_EXPIRY_DAYS", "30"))

CREDENTIALS_FILE = os.path.join(os.path.dirname(__file__), "credentials.yaml")
