"""
Package initialization
"""

__version__ = "1.0.0"
__author__ = "InterviewHelperAI"
__description__ = "Real-time AI interview assistant"

# Lazy imports to avoid circular dependencies and missing dependencies during testing
def __getattr__(name):
    """Lazy load modules on attribute access"""
    if name == "get_assistant":
        from src.main import get_assistant
        return get_assistant
    elif name == "AppSettings":
        from src.config.settings import AppSettings
        return AppSettings
    elif name == "LanguageManager":
        from src.config.languages import LanguageManager
        return LanguageManager
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = [
    "get_assistant",
    "AppSettings", 
    "LanguageManager",
]
