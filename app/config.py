"""
Application configuration for AgentMastery Hub.

Centralize settings here so you can add environment-specific
configs later (dev vs production) without touching routes.
"""

import os
from pathlib import Path

# Project root is one level above /app
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"


class Config:
    """Default Flask configuration."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-agentmastery-hub-key")
    DEBUG = os.environ.get("FLASK_DEBUG", "1") == "1"
    JSON_SORT_KEYS = False

    # Paths exposed to templates / modules
    DATA_DIR = DATA_DIR