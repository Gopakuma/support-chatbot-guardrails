import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

API_KEY = os.getenv("GEMINI_API_KEY")
GEN_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
EMBED_MODEL = "gemini-embedding-001"
EMBED_DIM = 768
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://postgres:ragpass@localhost:5433/supportdb"
)
HELP_CENTER_DIR = Path(__file__).resolve().parent.parent / "data" / "help_center"

MIN_SCORE = 0.48
TOP_K = 3
