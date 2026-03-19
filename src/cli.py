"""
Interactive CLI for InterviewHelperAI
"""

import sys
import time
from typing import Optional
from loguru import logger
from src.main import get_assistant
from src.config.languages import LanguageManager, SUPPORTED_LANGUAGES
from src.config.settings import AppSettings, AIProvider


class CLI:
    """Command-line interface for the application"""

    def __init__(self):
        """Initialize CLI"""
        self.assistant = get_assistant()
        self.language_manager = LanguageManager()
        self.running = True

    def run(self):
        """Run the CLI"""
        self._print_banner()
        self._print_menu()
        
        while self.running:
            try:
                user_input = input("\n> ").strip().lower()
                self._handle_command(user_input)
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                self.running = False
            except Exception as e:
                print(f"Error: {e}")

    def _print_banner(self):
        """Print application banner"""
        print("\n" + "=" * 60)
        print("  INTERVIEW HELPER AI - Real-Time Interview Assistant")
        print("=" * 60)
        print(f"  Version: {AppSettings.APP_VERSION}")
        print(f"  AI Provider: {AppSettings.DEFAULT_AI_PROVIDER.value}")
        print(f"  Stealth Mode: {'✓ Enabled' if AppSettings.STEALTH_MODE_ENABLED else '✗ Disabled'}")
        print("=" * 60 + "\n")

    def _print_menu(self):
        """Print main menu"""
        menu = """
COMMANDS:
  start         - Start listening to interview
  stop          - Stop listening
  status        - Show application status
  settings      - Show current settings
  language      - Change language
  provider      - Change AI provider
  stealth       - Toggle stealth mode
  history       - Show conversation history
  help          - Show help message
  exit          - Exit application

HOTKEYS (during operation):
  Ctrl+Shift+A  - Toggle listening
  Ctrl+Shift+H  - Show/hide overlay
  Ctrl+Shift+C  - Toggle stealth mode
        """
        print(menu)

    def _handle_command(self, command: str):
        """Handle CLI command"""
        if not command:
            return
        
        if command == 'start':
            self._cmd_start()
        elif command == 'stop':
            self._cmd_stop()
        elif command == 'status':
            self._cmd_status()
        elif command == 'settings':
            self._cmd_settings()
        elif command == 'language':
            self._cmd_language()
        elif command == 'provider':
            self._cmd_provider()
        elif command == 'stealth':
            self._cmd_stealth()
        elif command == 'history':
            self._cmd_history()
        elif command == 'help':
            self._print_menu()
        elif command == 'exit' or command == 'quit':
            self.running = False
        else:
            print(f"Unknown command: {command}. Type 'help' for available commands.")

    def _cmd_start(self):
        """Start listening"""
        print("🎤 Starting interview assistant...")
        self.assistant.start()
        print("✓ Assistant started. Listening for interview questions...")
        print("   Press Ctrl+C to stop, or use 'stop' command")

    def _cmd_stop(self):
        """Stop listening"""
        print("⏹️  Stopping assistant...")
        self.assistant.stop()
        print("✓ Assistant stopped")

    def _cmd_status(self):
        """Show status"""
        stats = self.assistant.show_stats()
        print("\n📊 STATUS:")
        for key, value in stats.items():
            print(f"   {key}: {value}")

    def _cmd_settings(self):
        """Show settings"""
        print("\n⚙️  CURRENT SETTINGS:")
        settings = AppSettings.to_dict()
        for key, value in settings.items():
            print(f"   {key.upper()}: {value}")

    def _cmd_language(self):
        """Change language"""
        print("\n🌐 AVAILABLE LANGUAGES:")
        languages = self.language_manager.list_languages()
        
        # Show in columns
        for i, lang in enumerate(languages, 1):
            print(f"   {i:2d}. {lang['code']:5s} - {lang['name']:<20s} ({lang['native']})")
        
        try:
            choice = input("\nSelect language code (e.g., 'en' for English): ").strip().lower()
            if choice in SUPPORTED_LANGUAGES:
                self.assistant.set_language(choice)
                print(f"✓ Language changed to {self.language_manager.get_language_name(choice)}")
            else:
                print(f"✗ Invalid language code: {choice}")
        except Exception as e:
            print(f"Error: {e}")

    def _cmd_provider(self):
        """Change AI provider"""
        print("\n🤖 AVAILABLE PROVIDERS:")
        providers = [
            ("openai", "OpenAI GPT-4"),
            ("google", "Google Gemini"),
            ("anthropic", "Anthropic Claude"),
            ("ollama", "Local Ollama (requires local setup)"),
        ]
        
        for i, (code, name) in enumerate(providers, 1):
            print(f"   {i}. {code:<15s} - {name}")
        
        try:
            choice = input("\nEnter provider number or code: ").strip().lower()
            
            # Try numeric input
            if choice.isdigit():
                choice = int(choice) - 1
                if 0 <= choice < len(providers):
                    choice = providers[choice][0]
            
            # Validate and switch
            try:
                provider = AIProvider(choice)
                self.assistant.response_engine.switch_provider(provider)
                print(f"✓ Provider changed to {choice}")
            except ValueError:
                print(f"✗ Invalid provider: {choice}")
        except Exception as e:
            print(f"Error: {e}")

    def _cmd_stealth(self):
        """Toggle stealth mode"""
        self.assistant.toggle_stealth_mode()
        status = "enabled" if self.assistant.stealth_mode.is_enabled() else "disabled"
        print(f"✓ Stealth mode {status}")

    def _cmd_history(self):
        """Show conversation history"""
        history = self.assistant.get_conversation_history()
        
        if not history:
            print("\n📝 No conversation history")
            return
        
        print(f"\n📝 CONVERSATION HISTORY ({len(history)} messages):")
        print("-" * 60)
        
        for msg in history:
            role = msg['role'].upper()
            content = msg['content']
            
            # Truncate long content
            if len(content) > 80:
                content = content[:77] + "..."
            
            print(f"{role:12s}: {content}")
        
        print("-" * 60)
        
        # Ask if user wants to clear
        if input("\nClear history? (y/n): ").lower() == 'y':
            self.assistant.clear_history()
            print("✓ History cleared")


def main():
    """Main entry point"""
    try:
        # Configure logging
        logger.remove()
        logger.add(
            sys.stderr,
            level="INFO",
            format="<level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>"
        )
        
        # Run CLI
        cli = CLI()
        cli.run()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
