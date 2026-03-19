"""
Package initialization
"""

__version__ = "1.0.0"
__author__ = "InterviewHelperAI"
__description__ = "Real-time AI interview assistant"

from src.main import get_assistant
from src.config.settings import AppSettings
from src.config.languages import LanguageManager

__all__ = [
    "get_assistant",
    "AppSettings",
    "LanguageManager",
]
