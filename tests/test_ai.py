"""
Tests for AI response engine
"""

import unittest
from unittest.mock import patch, MagicMock
from src.ai.response_engine import ResponseEngine, ConversationManager
from src.config.settings import AIProvider, ResponseTone


class TestResponseEngine(unittest.TestCase):
    """Test response engine"""

    def setUp(self):
        """Set up test fixtures"""
        self.engine = ResponseEngine(provider=AIProvider.OPENAI)

    def test_initialization(self):
        """Test engine initialization"""
        self.assertEqual(self.engine.provider, AIProvider.OPENAI)
        self.assertIsNotNone(self.engine.response_engine)

    def test_set_language(self):
        """Test setting language"""
        self.engine.set_language('es')
        self.assertEqual(self.engine.language, 'es')

    def test_set_tone(self):
        """Test setting tone"""
        self.engine.set_tone(ResponseTone.CASUAL)
        self.assertEqual(self.engine.tone, ResponseTone.CASUAL)


class TestConversationManager(unittest.TestCase):
    """Test conversation management"""

    def setUp(self):
        """Set up test fixtures"""
        self.manager = ConversationManager(max_history=5)

    def test_add_message(self):
        """Test adding messages"""
        self.manager.add_message("user", "Hello")
        history = self.manager.get_history()
        
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]['role'], "user")
        self.assertEqual(history[0]['content'], "Hello")

    def test_max_history(self):
        """Test history size limit"""
        for i in range(10):
            self.manager.add_message("user", f"Message {i}")
        
        history = self.manager.get_history()
        self.assertEqual(len(history), 5)  # max_history=5

    def test_clear_history(self):
        """Test clearing history"""
        self.manager.add_message("user", "Test")
        self.assertEqual(len(self.manager.get_history()), 1)
        
        self.manager.clear_history()
        self.assertEqual(len(self.manager.get_history()), 0)


if __name__ == '__main__':
    unittest.main()
