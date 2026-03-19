"""
Screen capture and OCR for detecting coding problems
"""

import mss
import numpy as np
from PIL import Image
from typing import Optional, Tuple
from loguru import logger


class ScreenCapture:
    """Capture screenshots and screen regions"""

    def __init__(self):
        """Initialize screen capture"""
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[1]  # Primary monitor
        logger.info(f"Screen capture initialized: {self.monitor}")

    def capture_screen(self, monitor_index: int = 1) -> Image.Image:
        """
        Capture full screen
        
        Args:
            monitor_index: Monitor index (1 = primary)
            
        Returns:
            PIL Image of the screen
        """
        try:
            screenshot = self.sct.grab(self.sct.monitors[monitor_index])
            return Image.frombytes('RGB', screenshot.size, screenshot.rgb)
        except Exception as e:
            logger.error(f"Screen capture error: {e}")
            raise

    def capture_region(self, x: int, y: int, width: int, height: int) -> Image.Image:
        """
        Capture screen region
        
        Args:
            x, y: Top-left coordinates
            width, height: Region dimensions
            
        Returns:
            PIL Image of the region
        """
        try:
            bbox = {"top": y, "left": x, "width": width, "height": height}
            screenshot = self.sct.grab(bbox)
            return Image.frombytes('RGB', screenshot.size, screenshot.rgb)
        except Exception as e:
            logger.error(f"Region capture error: {e}")
            raise

    def list_monitors(self) -> list:
        """List available monitors"""
        monitors = []
        for i, monitor in enumerate(self.sct.monitors):
            monitors.append({
                "index": i,
                "left": monitor["left"],
                "top": monitor["top"],
                "width": monitor["width"],
                "height": monitor["height"],
            })
        return monitors

    def __del__(self):
        """Cleanup"""
        try:
            if self.sct:
                self.sct.close()
        except:
            pass


class ProblemDetector:
    """Detect coding problems from screen"""

    def __init__(self):
        """Initialize problem detector"""
        self.screen_capture = ScreenCapture()
        self.ocr_engine = OCREngine()
        self.platforms = {
            "leetcode": self._detect_leetcode,
            "hackerrank": self._detect_hackerrank,
            "codewars": self._detect_codewars,
            "codeforces": self._detect_codeforces,
        }
        logger.info("ProblemDetector initialized")

    def detect_coding_problem(self) -> Optional[dict]:
        """
        Detect if screen has a coding problem
        
        Returns:
            Problem details dict or None
        """
        try:
            # Capture screen
            screenshot = self.screen_capture.capture_screen()
            text = self.ocr_engine.extract_text(screenshot)
            
            # Check for known platforms
            for platform, detector in self.platforms.items():
                if detector(text):
                    problem_info = {
                        "platform": platform,
                        "title": self._extract_problem_title(text),
                        "description": self._extract_problem_description(text),
                        "difficulty": self._estimate_difficulty(text),
                    }
                    logger.info(f"Detected {platform} problem: {problem_info['title']}")
                    return problem_info
            
            return None
        except Exception as e:
            logger.error(f"Problem detection error: {e}")
            return None

    def _detect_leetcode(self, text: str) -> bool:
        """Check if screen shows LeetCode"""
        keywords = ["LeetCode", "Problem", "Constraints", "Example", "Submission", "Solutions"]
        return any(keyword in text for keyword in keywords)

    def _detect_hackerrank(self, text: str) -> bool:
        """Check if screen shows HackerRank"""
        keywords = ["HackerRank", "Problem", "Difficulty", "Score"]
        return any(keyword in text for keyword in keywords)

    def _detect_codewars(self, text: str) -> bool:
        """Check if screen shows CodeWars"""
        keywords = ["CodeWars", "Kata", "Difficulty"]
        return any(keyword in text for keyword in keywords)

    def _detect_codeforces(self, text: str) -> bool:
        """Check if screen shows Codeforces"""
        keywords = ["Codeforces", "Problem", "Time limit"]
        return any(keyword in text for keyword in keywords)

    def _extract_problem_title(self, text: str) -> str:
        """Extract problem title from OCR text"""
        lines = text.split('\n')
        # Usually title is in first few lines
        for line in lines[:5]:
            if len(line) > 5 and len(line) < 100:
                return line.strip()
        return "Unknown Problem"

    def _extract_problem_description(self, text: str) -> str:
        """Extract problem description"""
        # This is simplified; real implementation would be more sophisticated
        if "Description" in text:
            start = text.find("Description")
            return text[start:start+500]
        return text[:500]

    def _estimate_difficulty(self, text: str) -> str:
        """Estimate problem difficulty"""
        if any(word in text for word in ["Hard", "Advanced"]):
            return "Hard"
        elif any(word in text for word in ["Medium", "Intermediate"]):
            return "Medium"
        else:
            return "Easy"


class OCREngine:
    """Optical character recognition from images"""

    def __init__(self):
        """Initialize OCR engine"""
        try:
            import pytesseract
            self.pytesseract = pytesseract
            logger.info("OCR engine initialized with Tesseract")
        except ImportError:
            logger.warning("Tesseract not available, using fallback")
            self.pytesseract = None

    def extract_text(self, image: Image.Image) -> str:
        """
        Extract text from image using OCR
        
        Args:
            image: PIL Image
            
        Returns:
            Extracted text
        """
        try:
            if self.pytesseract:
                # Use Tesseract for better accuracy
                text = self.pytesseract.image_to_string(image)
                return text
            else:
                # Fallback: use EasyOCR if available
                return self._extract_with_easyocr(image)
        except Exception as e:
            logger.error(f"OCR error: {e}")
            return ""

    def _extract_with_easyocr(self, image: Image.Image) -> str:
        """Fallback OCR using EasyOCR"""
        try:
            import easyocr
            reader = easyocr.Reader(['en'])
            image_np = np.array(image)
            results = reader.readtext(image_np)
            
            text = ""
            for detection in results:
                text += detection[1] + " "
            
            return text
        except Exception as e:
            logger.error(f"EasyOCR error: {e}")
            return ""

    def extract_from_region(self, image: Image.Image, region: Tuple[int, int, int, int]) -> str:
        """
        Extract text from specific region
        
        Args:
            image: PIL Image
            region: (left, top, right, bottom)
            
        Returns:
            Extracted text
        """
        cropped = image.crop(region)
        return self.extract_text(cropped)
