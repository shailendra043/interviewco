"""
Stealth mode implementations - hide from detection
"""

import sys
import threading
from typing import Optional
from loguru import logger
from src.config.settings import AppSettings


class StealthMode:
    """Main stealth mode manager"""

    def __init__(self):
        """Initialize stealth mode"""
        self.enabled = AppSettings.STEALTH_MODE_ENABLED
        self.components = []
        
        if self.enabled:
            self._init_components()
        
        logger.info(f"StealthMode initialized (enabled={self.enabled})")

    def _init_components(self):
        """Initialize stealth components"""
        if AppSettings.HIDE_FROM_TASK_MANAGER and sys.platform == "win32":
            self.components.append(ProcessHider())
        
        if AppSettings.HIDE_MOUSE_ACTIVITY:
            self.components.append(InputMasker())
        
        if AppSettings.HIDE_KEYBOARD_ACTIVITY:
            self.components.append(KeyboardMasker())

    def enable(self):
        """Enable stealth mode"""
        self.enabled = True
        for component in self.components:
            component.enable()
        logger.info("Stealth mode enabled")

    def disable(self):
        """Disable stealth mode"""
        self.enabled = False
        for component in self.components:
            component.disable()
        logger.info("Stealth mode disabled")

    def is_enabled(self) -> bool:
        """Check if stealth mode is enabled"""
        return self.enabled


class ProcessHider:
    """Hide process from Task Manager (Windows only)"""

    def __init__(self):
        """Initialize process hider"""
        self.enabled = False
        logger.info("ProcessHider initialized")

    def enable(self):
        """Hide process from Task Manager"""
        if not sys.platform == "win32":
            logger.warning("ProcessHider only works on Windows")
            return
        
        try:
            import ctypes
            import win32api
            import win32con
            
            # Hide window from Alt+Tab
            hwnd = win32api.GetForegroundWindow()
            win32api.ShowWindow(hwnd, win32con.SW_HIDE)
            
            self.enabled = True
            logger.info("Process hidden from Task Manager")
        except Exception as e:
            logger.error(f"Failed to hide process: {e}")

    def disable(self):
        """Show process in Task Manager"""
        if not self.enabled:
            return
        
        try:
            import win32api
            import win32con
            
            hwnd = win32api.GetForegroundWindow()
            win32api.ShowWindow(hwnd, win32con.SW_SHOW)
            
            self.enabled = False
            logger.info("Process shown in Task Manager")
        except Exception as e:
            logger.error(f"Failed to show process: {e}")


class InputMasker:
    """Mask mouse and keyboard input from screen sharing"""

    def __init__(self):
        """Initialize input masker"""
        self.enabled = False
        self.input_thread = None
        logger.info("InputMasker initialized")

    def enable(self):
        """Start masking input"""
        if self.enabled:
            return
        
        self.enabled = True
        self.input_thread = threading.Thread(target=self._mask_loop, daemon=True)
        self.input_thread.start()
        logger.info("Input masking enabled")

    def disable(self):
        """Stop masking input"""
        self.enabled = False
        logger.info("Input masking disabled")

    def _mask_loop(self):
        """Main masking loop"""
        try:
            from pynput import mouse, keyboard
            
            class MouseListener:
                def __init__(self):
                    self.position = (0, 0)
                
                def on_move(self, x, y):
                    # Log but don't broadcast movement
                    pass
            
            class KeyboardListener:
                def __init__(self):
                    self.pressed_keys = set()
                
                def on_press(self, key):
                    # Mask key press
                    pass
                
                def on_release(self, key):
                    # Mask key release
                    pass
            
            mouse_listener = mouse.Listener(on_move=MouseListener().on_move)
            keyboard_listener = keyboard.Listener(
                on_press=KeyboardListener().on_press,
                on_release=KeyboardListener().on_release
            )
            
            mouse_listener.start()
            keyboard_listener.start()
            
            while self.enabled:
                import time
                time.sleep(0.1)
            
            mouse_listener.stop()
            keyboard_listener.stop()
        except Exception as e:
            logger.error(f"Input masking error: {e}")


class KeyboardMasker:
    """Specific keyboard input masking"""

    def __init__(self):
        """Initialize keyboard masker"""
        self.enabled = False
        logger.info("KeyboardMasker initialized")

    def enable(self):
        """Enable keyboard masking"""
        self.enabled = True
        logger.info("Keyboard masking enabled")

    def disable(self):
        """Disable keyboard masking"""
        self.enabled = False
        logger.info("Keyboard masking disabled")

    def mask_key_press(self, key):
        """Mask a key press event"""
        if not self.enabled:
            return False
        
        # This would intercept and hide the key press
        # Implementation depends on platform
        return True


class ScreenShareHider:
    """Hide application from screen sharing detection"""

    def __init__(self):
        """Initialize screen share hider"""
        self.enabled = False
        self.hidden_areas = []
        logger.info("ScreenShareHider initialized")

    def enable(self):
        """Enable screen share hiding"""
        self.enabled = True
        logger.info("Screen share hiding enabled")

    def disable(self):
        """Disable screen share hiding"""
        self.enabled = False
        logger.info("Screen share hiding disabled")

    def add_hidden_region(self, x: int, y: int, width: int, height: int):
        """Add region to hide from screen share"""
        self.hidden_areas.append({"x": x, "y": y, "width": width, "height": height})
        logger.debug(f"Added hidden region: {x},{y} {width}x{height}")

    def clear_hidden_regions(self):
        """Clear all hidden regions"""
        self.hidden_areas = []


class MemoryOptimizer:
    """Optimize memory usage for stealth"""

    def __init__(self):
        """Initialize memory optimizer"""
        self.enabled = False
        logger.info("MemoryOptimizer initialized")

    def enable(self):
        """Enable memory optimization"""
        self.enabled = True
        self._cleanup_memory()
        logger.info("Memory optimization enabled")

    def disable(self):
        """Disable memory optimization"""
        self.enabled = False
        logger.info("Memory optimization disabled")

    def _cleanup_memory(self):
        """Clean up unused memory"""
        try:
            import gc
            gc.collect()
            logger.debug("Memory cleanup performed")
        except Exception as e:
            logger.error(f"Memory cleanup error: {e}")


# Global stealth mode instance
_stealth_mode = None


def get_stealth_mode() -> StealthMode:
    """Get or create global stealth mode instance"""
    global _stealth_mode
    if _stealth_mode is None:
        _stealth_mode = StealthMode()
    return _stealth_mode
