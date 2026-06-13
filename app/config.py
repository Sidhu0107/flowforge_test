"""Configuration management for yex application."""
import os
from pathlib import Path

DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{Path(__file__).parent.parent}/students.db")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")