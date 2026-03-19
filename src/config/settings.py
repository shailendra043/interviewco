"""
Configuration and settings management for InterviewHelperAI
"""

from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Language(str, Enum):
    """Supported languages"""
    EN = "en"
    ES = "es"
    FR = "fr"
    DE = "de"
    JA = "ja"
    ZH = "zh"
    AR = "ar"
    HI = "hi"
    PT = "pt"
    RU = "ru"


class AIProvider(str, Enum):
    """Supported AI providers"""
    OPENAI = "openai"
    GOOGLE = "google"
    ANTHROPIC = "anthropic"
    OLLAMA = "ollama"


class ResponseTone(str, Enum):
    """Response tone options"""
    FORMAL = "formal"
    CASUAL = "casual"
    TECHNICAL = "technical"
    BEGINNER_FRIENDLY = "beginner_friendly"


class AppSettings:
    """Main application settings"""

    # Application
    APP_NAME = "InterviewHelperAI"
    APP_VERSION = "1.0.0"
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"

    # Audio Settings
    SAMPLE_RATE = 16000
    CHUNK_SIZE = 1024
    CHANNELS = 1
    AUDIO_FORMAT = "float32"
    VOICE_ACTIVATION_THRESHOLD = 0.3

    # AI Settings
    DEFAULT_AI_PROVIDER = AIProvider(os.getenv("AI_PROVIDER", "openai"))
    DEFAULT_LANGUAGE = Language(os.getenv("DEFAULT_LANGUAGE", "en"))
    DEFAULT_RESPONSE_TONE = ResponseTone(os.getenv("RESPONSE_TONE", "technical"))
    
    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")
    
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    GOOGLE_PROJECT_ID = os.getenv("GOOGLE_PROJECT_ID", "")
    
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-3-opus")

    # Stealth Mode
    STEALTH_MODE_ENABLED = os.getenv("STEALTH_MODE", "true").lower() == "true"
    HIDE_FROM_TASK_MANAGER = os.getenv("HIDE_TASK_MANAGER", "true").lower() == "true"
    HIDE_MOUSE_ACTIVITY = os.getenv("HIDE_MOUSE", "true").lower() == "true"
    HIDE_KEYBOARD_ACTIVITY = os.getenv("HIDE_KEYBOARD", "true").lower() == "true"

    # UI Settings
    UI_POSITION = os.getenv("UI_POSITION", "bottom-right")
    UI_OPACITY = float(os.getenv("UI_OPACITY", "0.9"))
    UI_WIDTH = int(os.getenv("UI_WIDTH", "400"))
    UI_HEIGHT = int(os.getenv("UI_HEIGHT", "300"))
    DARK_MODE = os.getenv("DARK_MODE", "true").lower() == "true"

    # Performance
    RESPONSE_TIMEOUT = int(os.getenv("RESPONSE_TIMEOUT", "5"))
    MAX_RESPONSE_LENGTH = int(os.getenv("MAX_RESPONSE_LENGTH", "500"))
    CACHE_ENABLED = os.getenv("CACHE_ENABLED", "true").lower() == "true"

    # Paths
    BASE_DIR = Path(__file__).parent.parent.parent
    CONFIG_DIR = BASE_DIR / "config"
    LOGS_DIR = BASE_DIR / "logs"
    DATA_DIR = BASE_DIR / "data"

    @classmethod
    def validate(cls) -> bool:
        """Validate settings"""
        if cls.DEFAULT_AI_PROVIDER == AIProvider.OPENAI and not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not set")
        if cls.DEFAULT_AI_PROVIDER == AIProvider.GOOGLE and not cls.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY not set")
        if cls.DEFAULT_AI_PROVIDER == AIProvider.ANTHROPIC and not cls.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY not set")
        return True

    @classmethod
    def to_dict(cls) -> Dict:
        """Convert settings to dictionary"""
        return {
            "app_name": cls.APP_NAME,
            "app_version": cls.APP_VERSION,
            "ai_provider": cls.DEFAULT_AI_PROVIDER.value,
            "language": cls.DEFAULT_LANGUAGE.value,
            "stealth_mode": cls.STEALTH_MODE_ENABLED,
            "dark_mode": cls.DARK_MODE,
        }


# Language names mapping
LANGUAGE_NAMES = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "ja": "Japanese",
    "zh": "Chinese (Simplified)",
    "ar": "Arabic",
    "hi": "Hindi",
    "pt": "Portuguese",
    "ru": "Russian",
    "it": "Italian",
    "ko": "Korean",
    "th": "Thai",
    "pl": "Polish",
    "nl": "Dutch",
    "sv": "Swedish",
    "tr": "Turkish",
    "vi": "Vietnamese",
}

# Platform-specific prompts
PLATFORM_PROMPTS = {
    "leetcode": "You are helping someone solve a LeetCode problem during a technical interview. Provide a clear, concise solution with explanation.",
    "hackerrank": "You are helping someone solve a HackerRank problem. Provide working code and explanation.",
    "system_design": "You are helping in a system design interview. Provide clear architectural insights and trade-offs.",
    "behavioral": "You are helping in a behavioral interview. Provide thoughtful, authentic answers using the STAR method.",
    "technical": "You are helping in a technical interview. Provide clear, technical explanations.",
}
