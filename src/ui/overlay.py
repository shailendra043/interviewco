"""
UI Overlay for displaying AI responses
"""

import sys
from typing import Optional
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QTextEdit, QWidget, QPushButton, QLabel
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QFont, QColor
from loguru import logger
from src.config.settings import AppSettings


class OverlayWindow(QMainWindow):
    """Floating overlay window for displaying responses"""

    def __init__(self):
        """Initialize overlay window"""
        super().__init__()
        self.init_ui()
        logger.info("OverlayWindow initialized")

    def init_ui(self):
        """Initialize UI components"""
        # Window properties
        self.setWindowTitle("InterviewHelperAI")
        self.setGeometry(100, 100, AppSettings.UI_WIDTH, AppSettings.UI_HEIGHT)
        self.setWindowOpacity(AppSettings.UI_OPACITY)
        
        # Keep on top
        self.setWindowFlags(
            self.windowFlags() | 
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.FramelessWindowHint
        )
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Title label
        title = QLabel("AI Response")
        title_font = QFont()
        title_font.setBold(True)
        title_font.setPointSize(10)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Response text area
        self.response_text = QTextEdit()
        self.response_text.setReadOnly(True)
        self.response_text.setMinimumHeight(150)
        self.response_text.setStyleSheet(self._get_text_style())
        layout.addWidget(self.response_text)
        
        # Status label
        self.status_label = QLabel("Ready")
        status_font = QFont()
        status_font.setPointSize(8)
        self.status_label.setFont(status_font)
        layout.addWidget(self.status_label)
        
        # Close button
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.hide)
        layout.addWidget(close_button)
        
        # Apply styling
        self.setStyleSheet(self._get_window_style())
        
        # Hide initially
        self.hide()

    def _get_window_style(self) -> str:
        """Get window stylesheet"""
        if AppSettings.DARK_MODE:
            return """
                QMainWindow {
                    background-color: #2b2b2b;
                    color: #ffffff;
                    border: 1px solid #444444;
                    border-radius: 8px;
                }
                QPushButton {
                    background-color: #0078d4;
                    color: white;
                    border: none;
                    padding: 5px;
                    border-radius: 4px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #106ebe;
                }
                QLabel {
                    color: #cccccc;
                }
            """
        else:
            return """
                QMainWindow {
                    background-color: #ffffff;
                    color: #000000;
                    border: 1px solid #cccccc;
                    border-radius: 8px;
                }
                QPushButton {
                    background-color: #0078d4;
                    color: white;
                    border: none;
                    padding: 5px;
                    border-radius: 4px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #106ebe;
                }
            """

    def _get_text_style(self) -> str:
        """Get text area stylesheet"""
        if AppSettings.DARK_MODE:
            return """
                QTextEdit {
                    background-color: #1e1e1e;
                    color: #00ff00;
                    border: 1px solid #444444;
                    border-radius: 4px;
                    padding: 5px;
                    font-family: 'Courier New', monospace;
                    font-size: 11px;
                }
            """
        else:
            return """
                QTextEdit {
                    background-color: #f5f5f5;
                    color: #000000;
                    border: 1px solid #cccccc;
                    border-radius: 4px;
                    padding: 5px;
                    font-family: 'Courier New', monospace;
                    font-size: 11px;
                }
            """

    def set_response(self, text: str, status: str = ""):
        """
        Display response in overlay
        
        Args:
            text: Response text to display
            status: Status message
        """
        self.response_text.setText(text)
        if status:
            self.status_label.setText(status)
        self.show()
        
        logger.debug(f"Response displayed: {text[:50]}...")

    def set_status(self, status: str):
        """Set status message"""
        self.status_label.setText(status)

    def clear(self):
        """Clear response"""
        self.response_text.clear()
        self.status_label.setText("Ready")

    def move_to_position(self, position: str):
        """
        Move overlay to predefined position
        
        Args:
            position: 'top-left', 'top-right', 'bottom-left', 'bottom-right'
        """
        screen = QApplication.primaryScreen()
        geometry = screen.geometry()
        
        x_offset = 20
        y_offset = 20
        
        positions = {
            "top-left": (x_offset, y_offset),
            "top-right": (geometry.width() - AppSettings.UI_WIDTH - x_offset, y_offset),
            "bottom-left": (x_offset, geometry.height() - AppSettings.UI_HEIGHT - y_offset),
            "bottom-right": (geometry.width() - AppSettings.UI_WIDTH - x_offset, 
                           geometry.height() - AppSettings.UI_HEIGHT - y_offset),
        }
        
        if position in positions:
            x, y = positions[position]
            self.move(int(x), int(y))
            logger.info(f"Overlay moved to {position}")


class UIManager:
    """Manage overlay window and UI interactions"""

    def __init__(self):
        """Initialize UI manager"""
        self.app = None
        self.overlay = None
        logger.info("UIManager initialized")

    def init_app(self):
        """Initialize Qt application"""
        if not QApplication.instance():
            self.app = QApplication(sys.argv)
        else:
            self.app = QApplication.instance()
        
        # Create overlay
        self.overlay = OverlayWindow()
        self.overlay.move_to_position(AppSettings.UI_POSITION)
        
        logger.info("Qt application initialized")

    def show_response(self, response: str, status: str = ""):
        """Display response"""
        if self.overlay:
            self.overlay.set_response(response, status)

    def show_status(self, status: str):
        """Show status message"""
        if self.overlay:
            self.overlay.set_status(status)

    def hide_overlay(self):
        """Hide overlay"""
        if self.overlay:
            self.overlay.hide()

    def show_overlay(self):
        """Show overlay"""
        if self.overlay:
            self.overlay.show()

    def clear(self):
        """Clear overlay"""
        if self.overlay:
            self.overlay.clear()

    def run(self):
        """Run Qt event loop"""
        if self.app:
            sys.exit(self.app.exec())

    def close(self):
        """Close application"""
        if self.app:
            self.app.quit()


# Global UI manager instance
_ui_manager = None


def get_ui_manager() -> UIManager:
    """Get or create global UI manager"""
    global _ui_manager
    if _ui_manager is None:
        _ui_manager = UIManager()
        _ui_manager.init_app()
    return _ui_manager
