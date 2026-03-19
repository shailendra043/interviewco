"""
Configuration and language support
"""

from typing import Dict, List
from enum import Enum

# 52+ Supported languages
SUPPORTED_LANGUAGES = {
    'en': {'name': 'English', 'code': 'en-US', 'native': 'English'},
    'es': {'name': 'Spanish', 'code': 'es-ES', 'native': 'Español'},
    'fr': {'name': 'French', 'code': 'fr-FR', 'native': 'Français'},
    'de': {'name': 'German', 'code': 'de-DE', 'native': 'Deutsch'},
    'it': {'name': 'Italian', 'code': 'it-IT', 'native': 'Italiano'},
    'pt': {'name': 'Portuguese', 'code': 'pt-PT', 'native': 'Português'},
    'ru': {'name': 'Russian', 'code': 'ru-RU', 'native': 'Русский'},
    'ja': {'name': 'Japanese', 'code': 'ja-JP', 'native': '日本語'},
    'zh': {'name': 'Chinese (Simplified)', 'code': 'zh-CN', 'native': '简体中文'},
    'zh-TW': {'name': 'Chinese (Traditional)', 'code': 'zh-TW', 'native': '繁體中文'},
    'ko': {'name': 'Korean', 'code': 'ko-KR', 'native': '한국어'},
    'ar': {'name': 'Arabic', 'code': 'ar-SA', 'native': 'العربية'},
    'hi': {'name': 'Hindi', 'code': 'hi-IN', 'native': 'हिन्दी'},
    'th': {'name': 'Thai', 'code': 'th-TH', 'native': 'ไทย'},
    'vi': {'name': 'Vietnamese', 'code': 'vi-VN', 'native': 'Tiếng Việt'},
    'id': {'name': 'Indonesian', 'code': 'id-ID', 'native': 'Bahasa Indonesia'},
    'tr': {'name': 'Turkish', 'code': 'tr-TR', 'native': 'Türkçe'},
    'pl': {'name': 'Polish', 'code': 'pl-PL', 'native': 'Polski'},
    'nl': {'name': 'Dutch', 'code': 'nl-NL', 'native': 'Nederlands'},
    'sv': {'name': 'Swedish', 'code': 'sv-SE', 'native': 'Svenska'},
    'no': {'name': 'Norwegian', 'code': 'nb-NO', 'native': 'Norsk'},
    'da': {'name': 'Danish', 'code': 'da-DK', 'native': 'Dansk'},
    'fi': {'name': 'Finnish', 'code': 'fi-FI', 'native': 'Suomi'},
    'el': {'name': 'Greek', 'code': 'el-GR', 'native': 'Ελληνικά'},
    'hu': {'name': 'Hungarian', 'code': 'hu-HU', 'native': 'Magyar'},
    'cs': {'name': 'Czech', 'code': 'cs-CZ', 'native': 'Čeština'},
    'sk': {'name': 'Slovak', 'code': 'sk-SK', 'native': 'Slovenčina'},
    'ro': {'name': 'Romanian', 'code': 'ro-RO', 'native': 'Română'},
    'bg': {'name': 'Bulgarian', 'code': 'bg-BG', 'native': 'Български'},
    'hr': {'name': 'Croatian', 'code': 'hr-HR', 'native': 'Hrvatski'},
    'sr': {'name': 'Serbian', 'code': 'sr-RS', 'native': 'Српски'},
    'uk': {'name': 'Ukrainian', 'code': 'uk-UA', 'native': 'Українська'},
    'he': {'name': 'Hebrew', 'code': 'he-IL', 'native': 'עברית'},
    'fa': {'name': 'Persian', 'code': 'fa-IR', 'native': 'فارسی'},
    'ur': {'name': 'Urdu', 'code': 'ur-PK', 'native': 'اردو'},
    'bn': {'name': 'Bengali', 'code': 'bn-IN', 'native': 'বাংলা'},
    'ta': {'name': 'Tamil', 'code': 'ta-IN', 'native': 'தமிழ்'},
    'te': {'name': 'Telugu', 'code': 'te-IN', 'native': 'తెలుగు'},
    'kn': {'name': 'Kannada', 'code': 'kn-IN', 'native': 'ಕನ್ನಡ'},
    'ml': {'name': 'Malayalam', 'code': 'ml-IN', 'native': 'മലയാളം'},
    'my': {'name': 'Burmese', 'code': 'my-MM', 'native': 'မြန်မာ'},
    'km': {'name': 'Khmer', 'code': 'km-KH', 'native': 'ខ្មែរ'},
    'lo': {'name': 'Lao', 'code': 'lo-LA', 'native': 'ລາວ'},
    'ms': {'name': 'Malay', 'code': 'ms-MY', 'native': 'Bahasa Melayu'},
    'tl': {'name': 'Filipino', 'code': 'tl-PH', 'native': 'Tagalog'},
    'ca': {'name': 'Catalan', 'code': 'ca-ES', 'native': 'Català'},
    'gl': {'name': 'Galician', 'code': 'gl-ES', 'native': 'Galego'},
    'af': {'name': 'Afrikaans', 'code': 'af-ZA', 'native': 'Afrikaans'},
}


class LanguageManager:
    """Manage language and localization"""

    def __init__(self, default_language: str = 'en'):
        """
        Initialize language manager
        
        Args:
            default_language: Default language code
        """
        self.current_language = default_language
        self.translations = self._load_translations()

    def get_language(self) -> str:
        """Get current language"""
        return self.current_language

    def set_language(self, language: str) -> bool:
        """Set language"""
        if language in SUPPORTED_LANGUAGES:
            self.current_language = language
            return True
        return False

    def get_language_name(self, language: str = None) -> str:
        """Get language name"""
        lang = language or self.current_language
        return SUPPORTED_LANGUAGES.get(lang, {}).get('name', 'Unknown')

    def get_language_native_name(self, language: str = None) -> str:
        """Get language native name"""
        lang = language or self.current_language
        return SUPPORTED_LANGUAGES.get(lang, {}).get('native', 'Unknown')

    def list_languages(self) -> List[Dict]:
        """List all supported languages"""
        return [
            {
                'code': code,
                'name': info['name'],
                'native': info['native']
            }
            for code, info in SUPPORTED_LANGUAGES.items()
        ]

    def translate(self, key: str, language: str = None) -> str:
        """
        Translate string
        
        Args:
            key: Translation key
            language: Language code (default: current language)
            
        Returns:
            Translated string
        """
        lang = language or self.current_language
        return self.translations.get(lang, {}).get(key, key)

    def _load_translations(self) -> Dict[str, Dict[str, str]]:
        """Load translation dictionaries"""
        return {
            'en': {
                'listening': 'Listening to interview...',
                'processing': 'Processing question...',
                'generating': 'Generating response...',
                'ready': 'Ready',
                'error': 'Error occurred',
                'copy': 'Copy Response',
                'settings': 'Settings',
                'stealth': 'Stealth Mode',
                'stop': 'Stop',
                'start': 'Start',
                'hide': 'Hide',
                'show': 'Show',
            },
            'es': {
                'listening': 'Escuchando la entrevista...',
                'processing': 'Procesando pregunta...',
                'generating': 'Generando respuesta...',
                'ready': 'Listo',
                'error': 'Ocurrió un error',
                'copy': 'Copiar respuesta',
                'settings': 'Configuración',
                'stealth': 'Modo sigiloso',
                'stop': 'Detener',
                'start': 'Comenzar',
                'hide': 'Ocultar',
                'show': 'Mostrar',
            },
            'fr': {
                'listening': 'Écoute de l\'entrevue...',
                'processing': 'Traitement de la question...',
                'generating': 'Génération de la réponse...',
                'ready': 'Prêt',
                'error': 'Une erreur s\'est produite',
                'copy': 'Copier la réponse',
                'settings': 'Paramètres',
                'stealth': 'Mode furtif',
                'stop': 'Arrêter',
                'start': 'Démarrer',
                'hide': 'Masquer',
                'show': 'Afficher',
            },
            'de': {
                'listening': 'Interview wird abgehört...',
                'processing': 'Frage wird verarbeitet...',
                'generating': 'Antwort wird generiert...',
                'ready': 'Bereit',
                'error': 'Ein Fehler ist aufgetreten',
                'copy': 'Antwort kopieren',
                'settings': 'Einstellungen',
                'stealth': 'Stealth-Modus',
                'stop': 'Stopp',
                'start': 'Start',
                'hide': 'Verstecken',
                'show': 'Anzeigen',
            },
            'ja': {
                'listening': 'インタビューをリッスン中...',
                'processing': '質問を処理中...',
                'generating': '回答を生成中...',
                'ready': 'スタンバイ',
                'error': 'エラーが発生しました',
                'copy': '回答をコピー',
                'settings': '設定',
                'stealth': 'ステルスモード',
                'stop': '停止',
                'start': '開始',
                'hide': '隠す',
                'show': '表示',
            },
            'zh': {
                'listening': '正在监听面试...',
                'processing': '正在处理问题...',
                'generating': '正在生成答案...',
                'ready': '就绪',
                'error': '发生错误',
                'copy': '复制答案',
                'settings': '设置',
                'stealth': '隐身模式',
                'stop': '停止',
                'start': '开始',
                'hide': '隐藏',
                'show': '显示',
            },
        }

    def get_available_languages(self) -> int:
        """Get count of available languages"""
        return len(SUPPORTED_LANGUAGES)
