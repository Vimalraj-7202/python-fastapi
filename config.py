import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

APP_ENV = os.getenv("APP_ENV", "dev").lower()

if APP_ENV not in ["dev", "qa"]:
    raise ValueError("Invalid application profile")

env_file = BASE_DIR / "properties" / f"{APP_ENV}.properties"

if not env_file.exists():
    raise FileNotFoundError(f"Configuration file not found: {env_file}")

load_dotenv(env_file, override=True)

print(f"Running in {APP_ENV.upper()} profile")