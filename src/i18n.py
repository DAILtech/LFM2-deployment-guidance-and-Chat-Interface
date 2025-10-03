#!/usr/bin/env python3
"""
Internationalization (i18n) Module for LFM2-350M Chat Interface
Handles language detection, loading, and management
"""

import json
import os
import locale
import re
from typing import Dict, Any, Optional, List
from pathlib import Path

class I18nManager:
    """Internationalization manager for the chat interface"""
    
    def __init__(self):
        self.locales_dir = Path(__file__).parent / "locales"
        self.current_language = "en"  # Default language
        self.translations: Dict[str, Dict[str, Any]] = {}
        self.supported_languages = {
            "en": {"name": "English", "native": "English", "flag": "🇺🇸"},
            "zh": {"name": "Chinese", "native": "中文", "flag": "🇨🇳"},
            "ja": {"name": "Japanese", "native": "日本語", "flag": "🇯🇵"},
            "ko": {"name": "Korean", "native": "한국어", "flag": "🇰🇷"},
            "fr": {"name": "French", "native": "Français", "flag": "🇫🇷"},
            "es": {"name": "Spanish", "native": "Español", "flag": "🇪🇸"},
            "de": {"name": "German", "native": "Deutsch", "flag": "🇩🇪"},
            "ar": {"name": "Arabic", "native": "العربية", "flag": "🇸🇦"}
        }
        
        # Load all translations
        self.load_all_translations()
        
        # Auto-detect language
        self.auto_detect_language()
    
    def load_all_translations(self):
        """Load all translation files"""
        for lang_code in self.supported_languages.keys():
            self.load_translation(lang_code)
    
    def load_translation(self, lang_code: str) -> bool:
        """Load translation file for a specific language"""
        translation_file = self.locales_dir / f"{lang_code}.json"
        
        try:
            with open(translation_file, 'r', encoding='utf-8') as f:
                self.translations[lang_code] = json.load(f)
            return True
        except FileNotFoundError:
            print(f"Warning: Translation file not found for {lang_code}")
            return False
        except json.JSONDecodeError as e:
            print(f"Warning: Invalid JSON in translation file for {lang_code}: {e}")
            return False
    
    def auto_detect_language(self):
        """Auto-detect user's preferred language based on system locale"""
        try:
            # Get system locale
            system_locale, _ = locale.getdefaultlocale()
            
            if system_locale:
                # Extract language code (e.g., 'zh_CN' -> 'zh')
                lang_code = system_locale.split('_')[0].lower()
                
                # Check if we support this language
                if lang_code in self.supported_languages:
                    self.current_language = lang_code
                    return
                
                # Special cases
                if lang_code in ['zh-cn', 'zh-tw', 'zh-hk']:
                    self.current_language = 'zh'
                elif lang_code in ['ja-jp']:
                    self.current_language = 'ja'
                elif lang_code in ['ko-kr']:
                    self.current_language = 'ko'
                elif lang_code in ['fr-fr', 'fr-ca']:
                    self.current_language = 'fr'
                elif lang_code in ['es-es', 'es-mx', 'es-ar']:
                    self.current_language = 'es'
                elif lang_code in ['de-de', 'de-at', 'de-ch']:
                    self.current_language = 'de'
                elif lang_code in ['ar-sa', 'ar-ae', 'ar-eg']:
                    self.current_language = 'ar'
        
        except Exception as e:
            print(f"Language auto-detection failed: {e}")
            # Fall back to English
            self.current_language = "en"
    
    def set_language(self, lang_code: str) -> bool:
        """Set the current language"""
        if lang_code in self.supported_languages:
            self.current_language = lang_code
            return True
        return False
    
    def get_current_language(self) -> str:
        """Get the current language code"""
        return self.current_language
    
    def get_language_info(self, lang_code: Optional[str] = None) -> Dict[str, str]:
        """Get information about a language"""
        code = lang_code or self.current_language
        return self.supported_languages.get(code, self.supported_languages["en"])
    
    def get_supported_languages(self) -> Dict[str, Dict[str, str]]:
        """Get all supported languages"""
        return self.supported_languages
    
    def get_language_choices(self) -> List[str]:
        """Get language choices for Gradio dropdown"""
        choices = []
        for code, info in self.supported_languages.items():
            choices.append(f"{info['flag']} {info['native']} ({info['name']})")
        return choices
    
    def get_language_code_from_choice(self, choice: str) -> str:
        """Extract language code from Gradio dropdown choice"""
        # Extract the native name from the choice
        match = re.search(r'🇺🇸|🇨🇳|🇯🇵|🇰🇷|🇫🇷|🇪🇸|🇩🇪|🇸🇦', choice)
        if not match:
            return "en"
        
        flag = match.group()
        flag_to_code = {
            "🇺🇸": "en", "🇨🇳": "zh", "🇯🇵": "ja", "🇰🇷": "ko",
            "🇫🇷": "fr", "🇪🇸": "es", "🇩🇪": "de", "🇸🇦": "ar"
        }
        return flag_to_code.get(flag, "en")
    
    def t(self, key: str, lang_code: Optional[str] = None, **kwargs) -> str:
        """
        Translate a key to the current or specified language
        
        Args:
            key: Translation key in dot notation (e.g., 'app.title')
            lang_code: Language code (optional, uses current language if not specified)
            **kwargs: Variables to substitute in the translation
        
        Returns:
            Translated string or the key if translation not found
        """
        code = lang_code or self.current_language
        
        # Get translations for the language
        translations = self.translations.get(code, self.translations.get("en", {}))
        
        # Navigate through nested dictionary using dot notation
        keys = key.split('.')
        value = translations
        
        try:
            for k in keys:
                value = value[k]
            
            # Handle string substitution
            if kwargs and isinstance(value, str):
                try:
                    value = value.format(**kwargs)
                except KeyError as e:
                    print(f"Warning: Missing variable {e} in translation for key '{key}'")
            
            return value
        
        except (KeyError, TypeError):
            # Fallback to English
            if code != "en":
                return self.t(key, "en", **kwargs)
            
            # If English also fails, return the key
            print(f"Warning: Translation not found for key '{key}'")
            return key
    
    def translate_list(self, key: str, lang_code: Optional[str] = None) -> List[str]:
        """Translate a key that contains a list"""
        result = self.t(key, lang_code)
        if isinstance(result, list):
            return result
        return [result] if isinstance(result, str) else []
    
    def get_system_prompt_default(self, lang_code: Optional[str] = None) -> str:
        """Get default system prompt for the current language"""
        code = lang_code or self.current_language
        
        # Language-specific default system prompts
        defaults = {
            "en": "You are a helpful assistant trained by Liquid AI. Please respond accurately and helpfully.",
            "zh": "你是一个由Liquid AI训练的有用助手。请用简洁、准确的方式回答问题。",
            "ja": "あなたはLiquid AIによって訓練された有用なアシスタントです。正確で役立つ回答をしてください。",
            "ko": "당신은 Liquid AI에서 훈련된 도움이 되는 어시스턴트입니다. 정확하고 도움이 되는 답변을 해주세요。",
            "fr": "Vous êtes un assistant utile entraîné par Liquid AI. Veuillez répondre de manière précise et utile.",
            "es": "Eres un asistente útil entrenado por Liquid AI. Por favor responde de manera precisa y útil.",
            "de": "Sie sind ein hilfreicher Assistent, der von Liquid AI trainiert wurde. Bitte antworten Sie genau und hilfreich.",
            "ar": "أنت مساعد مفيد تم تدريبك بواسطة Liquid AI. يرجى الرد بدقة ومساعدة."
        }
        
        return defaults.get(code, defaults["en"])
    
    def is_rtl(self, lang_code: Optional[str] = None) -> bool:
        """Check if the language is right-to-left"""
        code = lang_code or self.current_language
        rtl_languages = ["ar", "he", "fa", "ur"]
        return code in rtl_languages

# Global i18n manager instance
i18n = I18nManager()

def t(key: str, **kwargs) -> str:
    """Convenience function for translation"""
    return i18n.t(key, **kwargs)

def set_language(lang_code: str) -> bool:
    """Convenience function to set language"""
    return i18n.set_language(lang_code)
