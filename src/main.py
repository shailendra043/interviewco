"""
Main application entry point and coordinator
"""

import sys
import threading
import time
from typing import Optional
from loguru import logger

from src.config.settings import AppSettings
from src.config.languages import LanguageManager
from src.audio.capture import AudioCapture, AudioProcessor
from src.audio.transcriber import Transcriber
from src.ai.response_engine import ResponseEngine, ConversationManager
from src.screen.capture import ProblemDetector
from src.ui.overlay import get_ui_manager
from src.stealth.modes import get_stealth_mode


class InterviewAssistant:
    """Main interview assistant application"""

    def __init__(self):
        """Initialize interview assistant"""
        self.is_running = False
        self.is_listening = False
        self.thread = None
        
        # Components
        self.audio_capture = None
        self.audio_processor = AudioProcessor()
        self.transcriber = Transcriber()
        self.response_engine = ResponseEngine()
        self.problem_detector = ProblemDetector()
        self.ui_manager = get_ui_manager()
        self.stealth_mode = get_stealth_mode()
        self.language_manager = LanguageManager()
        self.conversation_manager = ConversationManager()
        
        logger.info("InterviewAssistant initialized")

    def start(self):
        """Start the interview assistant"""
        if self.is_running:
            logger.warning("Assistant already running")
            return
        
        try:
            # Validate settings
            AppSettings.validate()
            
            # Enable stealth mode if configured
            if AppSettings.STEALTH_MODE_ENABLED:
                self.stealth_mode.enable()
            
            # Start audio capture
            self.audio_capture = AudioCapture(callback=self._on_audio_chunk)
            self.audio_capture.start()
            
            # Start main loop
            self.is_running = True
            self.thread = threading.Thread(target=self._main_loop, daemon=False)
            self.thread.start()
            
            self.ui_manager.show_status("🎤 Listening started")
            logger.info("InterviewAssistant started")
        except Exception as e:
            logger.error(f"Failed to start assistant: {e}")
            self.ui_manager.show_status(f"❌ Error: {str(e)}")

    def stop(self):
        """Stop the interview assistant"""
        if not self.is_running:
            return
        
        self.is_running = False
        
        # Stop components
        if self.audio_capture:
            self.audio_capture.stop()
        
        # Disable stealth mode
        if self.stealth_mode.is_enabled():
            self.stealth_mode.disable()
        
        # Wait for thread
        if self.thread:
            self.thread.join(timeout=5)
        
        self.ui_manager.show_status("⏹️ Listening stopped")
        logger.info("InterviewAssistant stopped")

    def _on_audio_chunk(self, chunk):
        """Callback when audio chunk is received"""
        self.audio_processor.add_chunk(chunk)

    def _main_loop(self):
        """Main assistant loop"""
        buffer_size = int(AppSettings.SAMPLE_RATE * 2)  # 2-second chunks
        
        while self.is_running:
            try:
                audio_buffer = self.audio_processor.get_buffer()
                
                # Process when we have enough data
                if len(audio_buffer) >= buffer_size:
                    # Detect voice activity
                    if self.audio_processor.detect_voice_activity(audio_buffer):
                        self.is_listening = True
                        self.ui_manager.show_status("🎤 Listening...")
                        
                        # Process audio
                        self._process_audio_chunk(audio_buffer)
                        
                        # Clear buffer
                        self.audio_processor.clear_buffer()
                    else:
                        self.is_listening = False
                
                time.sleep(0.1)
            except Exception as e:
                logger.error(f"Main loop error: {e}")

    def _process_audio_chunk(self, audio_chunk):
        """Process audio chunk for transcription and response"""
        try:
            self.ui_manager.show_status("⏳ Processing...")
            
            # Convert audio to WAV
            import io
            import wave
            
            wav_buffer = io.BytesIO()
            with wave.open(wav_buffer, 'wb') as wav_file:
                wav_file.setnchannels(AppSettings.CHANNELS)
                wav_file.setsampwidth(2)
                wav_file.setframerate(AppSettings.SAMPLE_RATE)
                wav_file.writeframes(audio_chunk.tobytes())
            
            wav_buffer.seek(0)
            audio_data = wav_buffer.read()
            
            # Transcribe
            self.ui_manager.show_status("📝 Transcribing...")
            question = self.transcriber.transcribe(audio_data)
            
            if not question or len(question.strip()) < 3:
                logger.debug("Transcription too short, skipping")
                return
            
            logger.info(f"Transcribed: {question}")
            self.conversation_manager.add_message("interviewer", question)
            
            # Check for coding problems on screen
            context = {}
            problem = self.problem_detector.detect_coding_problem()
            if problem:
                context['problem'] = problem
                logger.info(f"Detected problem: {problem['title']}")
            
            # Generate response
            self.ui_manager.show_status("🤖 Generating response...")
            response = self.response_engine.generate_response(question, context)
            
            if response:
                self.conversation_manager.add_message("assistant", response)
                self.ui_manager.show_response(response)
                logger.info(f"Response: {response}")
            else:
                self.ui_manager.show_status("❌ Failed to generate response")
        
        except Exception as e:
            logger.error(f"Error processing audio: {e}")
            self.ui_manager.show_status(f"❌ Error: {str(e)[:50]}")

    def set_language(self, language: str):
        """Set response language"""
        if self.language_manager.set_language(language):
            self.transcriber.set_language(language)
            self.response_engine.set_language(language)
            logger.info(f"Language changed to {language}")
        else:
            logger.warning(f"Unsupported language: {language}")

    def toggle_stealth_mode(self):
        """Toggle stealth mode"""
        if self.stealth_mode.is_enabled():
            self.stealth_mode.disable()
        else:
            self.stealth_mode.enable()

    def show_stats(self):
        """Show application statistics"""
        stats = {
            "Status": "Running" if self.is_running else "Stopped",
            "Listening": self.is_listening,
            "Language": self.language_manager.get_language_name(),
            "Stealth Mode": self.stealth_mode.is_enabled(),
            "AI Provider": AppSettings.DEFAULT_AI_PROVIDER.value,
            "Conversation Length": len(self.conversation_manager.get_history()),
        }
        return stats

    def get_conversation_history(self):
        """Get conversation history"""
        return self.conversation_manager.get_history()

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_manager.clear_history()


# Global assistant instance
_assistant = None


def get_assistant() -> InterviewAssistant:
    """Get or create global assistant instance"""
    global _assistant
    if _assistant is None:
        _assistant = InterviewAssistant()
    return _assistant
