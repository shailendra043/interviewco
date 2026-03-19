"""
Tests for audio module
"""

import unittest
import numpy as np
from src.audio.capture import AudioProcessor


class TestAudioProcessor(unittest.TestCase):
    """Test audio processing functions"""

    def setUp(self):
        """Set up test fixtures"""
        self.processor = AudioProcessor(sample_rate=16000)

    def test_normalize(self):
        """Test audio normalization"""
        # Create test audio with known RMS
        audio = np.ones(16000, dtype=np.float32) * 0.1
        normalized = self.processor.normalize(audio, target_db=-20)
        
        # Check that output is in valid range
        self.assertTrue(np.all(normalized >= -1))
        self.assertTrue(np.all(normalized <= 1))

    def test_voice_activity_detection(self):
        """Test voice activity detection"""
        # Silent audio
        silent = np.zeros(16000, dtype=np.float32)
        self.assertFalse(self.processor.detect_voice_activity(silent, threshold=0.02))
        
        # Loud audio
        loud = np.ones(16000, dtype=np.float32) * 0.5
        self.assertTrue(self.processor.detect_voice_activity(loud, threshold=0.02))

    def test_buffer_management(self):
        """Test buffer add and clear"""
        chunk = np.ones(1024, dtype=np.float32)
        self.processor.add_chunk(chunk)
        
        buffer = self.processor.get_buffer()
        self.assertEqual(len(buffer), 1024)
        
        self.processor.clear_buffer()
        buffer = self.processor.get_buffer()
        self.assertEqual(len(buffer), 0)


if __name__ == '__main__':
    unittest.main()
