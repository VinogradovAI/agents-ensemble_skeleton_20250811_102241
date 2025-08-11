
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
if env_path.exists():
    load_dotenv(env_path)

class Settings:
    ENV: str = os.getenv("ENV", "dev")
    TZ: str = os.getenv("TZ", "Europe/Oslo")
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")
    OPENAI_BASE_URL: str | None = os.getenv("OPENAI_BASE_URL")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-5")
    LANGSMITH_API_KEY: str | None = os.getenv("LANGSMITH_API_KEY")
    LANGSMITH_PROJECT: str = os.getenv("LANGSMITH_PROJECT", "agents-ensemble")
    GOOGLE_CREDENTIALS_FILE: str = os.getenv("GOOGLE_CREDENTIALS_FILE", "secrets/google_credentials.json")
    GOOGLE_TOKEN_FILE: str = os.getenv("GOOGLE_TOKEN_FILE", "secrets/google_token.json")
    GOOGLE_CALENDAR_ID: str = os.getenv("GOOGLE_CALENDAR_ID", "primary")
    GOOGLE_DRIVE_FOLDER_ID: str | None = os.getenv("GOOGLE_DRIVE_FOLDER_ID")
    GOOGLE_SHEETS_HABITS_ID: str | None = os.getenv("GOOGLE_SHEETS_HABITS_ID")
    MCP_DRIVE_URL: str | None = os.getenv("MCP_DRIVE_URL")
    MCP_CALENDAR_URL: str | None = os.getenv("MCP_CALENDAR_URL")
    TELEGRAM_API_ID: str | None = os.getenv("TELEGRAM_API_ID")
    TELEGRAM_API_HASH: str | None = os.getenv("TELEGRAM_API_HASH")
    TELEGRAM_BOT_TOKEN: str | None = os.getenv("TELEGRAM_BOT_TOKEN")
    TELEGRAM_SENDER: str = os.getenv("TELEGRAM_SENDER", "user")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
