"""
Audio capture and processing for real-time interview listening
"""

import pyaudio
import numpy as np
import threading
from typing import Callable, Optional
from loguru import logger
from src.config.settings import AppSettings


class AudioCapture:
    """Real-time audio capture from system and microphone"""

    def __init__(self, callback: Optional[Callable] = None):
        """
        Initialize audio capture
        
        Args:
            callback: Function to call when audio chunk is captured
        """
        self.callback = callback
        self.is_running = False
        self.thread = None
        
        # Audio settings
        self.sample_rate = AppSettings.SAMPLE_RATE
        self.chunk_size = AppSettings.CHUNK_SIZE
        self.channels = AppSettings.CHANNELS
        self.format = pyaudio.paFloat32
        
        # PyAudio instance
        self.audio = pyaudio.PyAudio()
        self.stream = None
        
        logger.info("AudioCapture initialized")

    def start(self):
        """Start audio capture"""
        if self.is_running:
            logger.warning("Audio capture already running")
            return
        
        try:
            # Open audio stream
            self.stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size,
            )
            
            self.is_running = True
            self.thread = threading.Thread(target=self._capture_loop, daemon=True)
            self.thread.start()
            logger.info("Audio capture started")
        except Exception as e:
            logger.error(f"Failed to start audio capture: {e}")
            raise

    def stop(self):
        """Stop audio capture"""
        if not self.is_running:
            return
        
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=2)
        
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        
        logger.info("Audio capture stopped")

    def _capture_loop(self):
        """Main capture loop"""
        try:
            while self.is_running and self.stream:
                try:
                    # Read audio chunk
                    data = self.stream.read(self.chunk_size, exception_on_overflow=False)
                    audio_chunk = np.frombuffer(data, dtype=np.float32)
                    
                    # Call callback if provided
                    if self.callback:
                        self.callback(audio_chunk)
                        
                except Exception as e:
                    logger.error(f"Error in capture loop: {e}")
                    break
        except Exception as e:
            logger.error(f"Capture loop exception: {e}")
        finally:
            self.is_running = False

    def get_available_devices(self) -> list:
        """Get list of available audio devices"""
        devices = []
        info = self.audio.get_host_api_info_by_index(0)
        device_count = info.get('device_count')
        
        for i in range(device_count):
            device_info = self.audio.get_device_info_by_host_api_device_index(0, i)
            if device_info.get('maxInputChannels') > 0:
                devices.append({
                    'index': i,
                    'name': device_info.get('name'),
                    'channels': device_info.get('maxInputChannels'),
                    'sample_rate': int(device_info.get('defaultSampleRate'))
                })
        
        return devices

    def __del__(self):
        """Cleanup"""
        try:
            self.stop()
            if self.audio:
                self.audio.terminate()
        except:
            pass


class AudioProcessor:
    """Process audio chunks for transcription"""

    def __init__(self, sample_rate: int = 16000):
        """Initialize audio processor"""
        self.sample_rate = sample_rate
        self.buffer = np.array([], dtype=np.float32)
        self.lock = threading.Lock()

    def add_chunk(self, chunk: np.ndarray):
        """Add audio chunk to buffer"""
        with self.lock:
            self.buffer = np.concatenate([self.buffer, chunk])

    def get_buffer(self) -> np.ndarray:
        """Get current buffer"""
        with self.lock:
            return self.buffer.copy()

    def clear_buffer(self):
        """Clear buffer"""
        with self.lock:
            self.buffer = np.array([], dtype=np.float32)

    def apply_noise_reduction(self, audio: np.ndarray) -> np.ndarray:
        """Apply noise reduction using simple high-pass filter"""
        # Simple high-pass filter
        b = np.array([1, -1])
        a = np.array([1, -0.95])
        
        filtered = np.convolve(audio, b, mode='same') / np.convolve(np.ones_like(audio), a, mode='same')
        return np.clip(filtered, -1, 1).astype(np.float32)

    def normalize(self, audio: np.ndarray, target_db: float = -20) -> np.ndarray:
        """Normalize audio to target dB level"""
        rms = np.sqrt(np.mean(audio ** 2))
        if rms == 0:
            return audio
        
        # Calculate target amplitude
        target_amplitude = 10 ** (target_db / 20)
        normalized = audio * (target_amplitude / rms)
        
        return np.clip(normalized, -1, 1).astype(np.float32)

    def detect_voice_activity(self, audio: np.ndarray, threshold: float = 0.02) -> bool:
        """Simple voice activity detection"""
        rms = np.sqrt(np.mean(audio ** 2))
        return rms > threshold
