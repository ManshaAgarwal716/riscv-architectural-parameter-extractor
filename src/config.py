"""
Application configuration.
Loads environment variables and exposes project-wide constants.
"""

from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()


GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = os.getenv(
    "MODEL",
    "llama-3.3-70b-versatile",
)

TEMPERATURE = float(
    os.getenv(
        "TEMPERATURE",
        "0"
    )
)


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_ROOT / "input"

PROMPTS_DIR = PROJECT_ROOT / "prompts"

OUTPUTS_DIR = PROJECT_ROOT / "outputs"