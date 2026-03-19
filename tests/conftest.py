"""
Pytest configuration and fixtures
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Ensure all dependencies are available before running tests
import pytest


@pytest.fixture(scope="session", autouse=True)
def check_dependencies():
    """Verify all required dependencies are installed"""
    required_modules = [
        'numpy',
        'scipy',
        'pyaudio',
        'openai',
        'google.cloud.speech',
        'google.generativeai',
        'anthropic',
        'mss',
        'PIL',
        'cv2',
        'PyQt6',
        'pynput',
        'psutil',
        'dotenv',
        'loguru',
        'pydantic',
    ]
    
    missing = []
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            missing.append(module)
    
    if missing:
        pytest.skip(f"Missing dependencies: {', '.join(missing)}")


@pytest.fixture
def mock_settings():
    """Create mock settings for testing"""
    from src.config.settings import AppSettings, AIProvider, ResponseTone
    
    settings = AppSettings()
    settings.ai_provider = AIProvider.OPENAI
    settings.response_tone = ResponseTone.PROFESSIONAL
    settings.language = 'en'
    return settings


@pytest.fixture
def mock_openai_api_key(monkeypatch):
    """Mock OpenAI API key for testing"""
    monkeypatch.setenv('OPENAI_API_KEY', 'sk-test-1234567890abcdefghijklmn')
