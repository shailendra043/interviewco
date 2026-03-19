"""
Speech-to-text transcription using multiple providers
"""

import io
from typing import Optional
import openai
from loguru import logger
from src.config.settings import AppSettings, AIProvider


class Transcriber:
    """Multi-provider speech-to-text transcription"""

    def __init__(self, provider: Optional[AIProvider] = None):
        """
        Initialize transcriber
        
        Args:
            provider: AI provider to use (default from settings)
        """
        self.provider = provider or AppSettings.DEFAULT_AI_PROVIDER
        self.language = AppSettings.DEFAULT_LANGUAGE.value
        
        if self.provider == AIProvider.OPENAI:
            openai.api_key = AppSettings.OPENAI_API_KEY
        
        logger.info(f"Transcriber initialized with provider: {self.provider}")

    def transcribe(self, audio_data: bytes, language: Optional[str] = None) -> str:
        """
        Transcribe audio to text
        
        Args:
            audio_data: Audio file in bytes
            language: Language code (e.g., 'en', 'es')
            
        Returns:
            Transcribed text
        """
        if self.provider == AIProvider.OPENAI:
            return self._transcribe_openai(audio_data, language)
        elif self.provider == AIProvider.GOOGLE:
            return self._transcribe_google(audio_data, language)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

    def _transcribe_openai(self, audio_data: bytes, language: Optional[str] = None) -> str:
        """Transcribe using OpenAI Whisper"""
        try:
            # Convert bytes to file-like object
            audio_file = io.BytesIO(audio_data)
            audio_file.name = "audio.wav"
            
            response = openai.Audio.transcribe(
                model="whisper-1",
                file=audio_file,
                language=language,
                response_format="text"
            )
            
            return response
        except Exception as e:
            logger.error(f"OpenAI transcription error: {e}")
            raise

    def _transcribe_google(self, audio_data: bytes, language: Optional[str] = None) -> str:
        """Transcribe using Google Cloud Speech-to-Text"""
        try:
            from google.cloud import speech
            
            client = speech.SpeechClient()
            
            audio = speech.RecognitionAudio(content=audio_data)
            config = speech.RecognitionConfig(
                encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
                sample_rate_hertz=AppSettings.SAMPLE_RATE,
                language_code=language or self.language,
            )
            
            response = client.recognize(config=config, audio=audio)
            
            # Combine results
            transcript = ""
            for result in response.results:
                for alternative in result.alternatives:
                    transcript += alternative.transcript + " "
            
            return transcript.strip()
        except Exception as e:
            logger.error(f"Google transcription error: {e}")
            raise

    def set_language(self, language: str):
        """Set transcription language"""
        self.language = language
        logger.info(f"Transcription language set to: {language}")


class StreamingTranscriber:
    """Real-time streaming transcription"""

    def __init__(self, provider: Optional[AIProvider] = None, 
                 on_transcript: Optional[callable] = None):
        """
        Initialize streaming transcriber
        
        Args:
            provider: AI provider to use
            on_transcript: Callback function for transcription results
        """
        self.provider = provider or AppSettings.DEFAULT_AI_PROVIDER
        self.on_transcript = on_transcript
        self.language = AppSettings.DEFAULT_LANGUAGE.value
        
        logger.info(f"StreamingTranscriber initialized with provider: {self.provider}")

    def start_stream(self):
        """Start streaming transcription"""
        if self.provider == AIProvider.OPENAI:
            logger.info("OpenAI streaming transcription requires chunked audio")
        elif self.provider == AIProvider.GOOGLE:
            self._start_google_stream()

    def _start_google_stream(self):
        """Start Google Cloud streaming recognition"""
        try:
            from google.cloud import speech
            import threading
            
            self.client = speech.SpeechClient()
            self.stream_thread = threading.Thread(target=self._google_stream_loop, daemon=True)
            self.stream_thread.start()
            logger.info("Google streaming started")
        except Exception as e:
            logger.error(f"Failed to start Google stream: {e}")

    def _google_stream_loop(self):
        """Google streaming loop"""
        try:
            from google.cloud import speech
            
            def request_generator():
                # Send config first
                yield speech.StreamingRecognizeRequest(
                    streaming_config=speech.StreamingRecognitionConfig(
                        config=speech.RecognitionConfig(
                            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
                            sample_rate_hertz=AppSettings.SAMPLE_RATE,
                            language_code=self.language,
                        ),
                        interim_results=True,
                    )
                )
            
            # This would need audio input generator
            # responses = self.client.streaming_recognize(request_generator())
            
        except Exception as e:
            logger.error(f"Google stream loop error: {e}")

    def add_audio_chunk(self, chunk: bytes):
        """Add audio chunk to stream"""
        # Implementation depends on provider
        pass

    def stop_stream(self):
        """Stop streaming transcription"""
        logger.info("Streaming stopped")
