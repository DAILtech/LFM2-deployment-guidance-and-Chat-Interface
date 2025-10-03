#!/usr/bin/env python3
"""
LFM2-350M Multilingual Chat Interface Installation Script
Automated installation and setup script with language support
"""

import os
import sys
import subprocess
import shutil
import locale
from pathlib import Path

# Add src directory to path for i18n
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

try:
    from i18n import i18n, t
except ImportError:
    # Fallback if i18n not available
    class FallbackI18n:
        def __init__(self):
            self.lang = 'en'
        
        def t(self, key, **kwargs):
            translations = {
                'installer.title': 'LFM2-350M Multilingual Chat Interface',
                'installer.subtitle': 'Installation Script',
                'installer.language_detected': 'Language detected: {lang}',
                'installer.installing_deps': 'Installing dependencies...',
                'installer.success': 'Installation completed successfully!',
                'installer.error': 'Installation failed: {error}',
                'installer.checking_python': 'Checking Python version...',
                'installer.python_ok': 'Python version OK: {version}',
                'installer.checking_deps': 'Checking dependencies...',
                'installer.deps_ok': 'All dependencies available',
                'installer.checking_files': 'Checking project files...',
                'installer.files_ok': 'All project files found',
                'installer.checking_model': 'Checking model files...',
                'installer.model_missing': 'Model files missing. Please download with:',
                'installer.model_ok': 'Model files found',
                'installer.creating_launcher': 'Creating launcher script...',
                'installer.launcher_created': 'Launcher script created',
                'installer.ready': 'Everything is ready!',
                'installer.next_steps': 'Next steps:',
                'installer.run_chat': 'Start chat: python run_chat.py',
                'installer.open_browser': 'Open browser: http://localhost:7860',
                'installer.enjoy': 'Enjoy multilingual AI chat!',
            }
            return translations.get(key, key).format(**kwargs)
    
    t = FallbackI18n().t

def detect_system_language():
    """Detect system language"""
    try:
        system_locale, _ = locale.getdefaultlocale()
        if system_locale:
            lang_code = system_locale.split('_')[0].lower()
            lang_names = {
                'zh': '中文', 'en': 'English', 'ja': '日本語', 'ko': '한국어',
                'fr': 'Français', 'es': 'Español', 'de': 'Deutsch', 'ar': 'العربية'
            }
            return lang_names.get(lang_code, 'English')
    except:
        pass
    return 'English'

def print_banner():
    """Print installation banner"""
    banner = f"""
    ╔══════════════════════════════════════════════════════════════╗
    ║            🌍 {t('installer.title')}            ║
    ║                  {t('installer.subtitle')}                   ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)
    
    detected_lang = detect_system_language()
    print(f"🌍 {t('installer.language_detected', lang=detected_lang)}")
    print()

def check_python_version():
    """Check Python version"""
    print(f"🔍 {t('installer.checking_python')}")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required, found {version.major}.{version.minor}")
        return False
    
    print(f"✅ {t('installer.python_ok', version=f'{version.major}.{version.minor}')}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print(f"\n🔄 {t('installer.installing_deps')}")
    
    # Upgrade pip first
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"], 
                      check=True, capture_output=True)
        print("✅ pip upgraded successfully")
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Warning: Failed to upgrade pip: {e}")
    
    # Install requirements
    try:
        req_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), "requirements.txt")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", req_file], 
                      check=True, capture_output=True)
        print(f"✅ {t('installer.deps_ok')}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {t('installer.error', error=e)}")
        return False

def check_project_files():
    """Check if all project files are present"""
    print(f"\n🔍 {t('installer.checking_files')}")
    
    project_root = os.path.dirname(os.path.dirname(__file__))
    required_files = [
        "src/gradio_chat.py",
        "src/i18n.py", 
        "src/locales/en.json",
        "src/locales/zh.json",
        "README.md",
        "requirements.txt",
        "run_chat.py"
    ]
    
    all_present = True
    for file in required_files:
        file_path = os.path.join(project_root, file)
        if os.path.exists(file_path):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} - Missing")
            all_present = False
    
    if all_present:
        print(f"✅ {t('installer.files_ok')}")
    
    return all_present

def check_model_files():
    """Check if model files exist"""
    print(f"\n🔍 {t('installer.checking_model')}")
    
    project_root = os.path.dirname(os.path.dirname(__file__))
    model_files = [
        "model/config.json",
        "model/tokenizer.json", 
        "model/special_tokens_map.json",
        "model/tokenizer_config.json"
    ]
    
    missing_files = []
    for file in model_files:
        file_path = os.path.join(project_root, file)
        if not os.path.exists(file_path):
            missing_files.append(file.replace("model/", ""))
    
    if missing_files:
        print(f"\n⚠️  {t('installer.model_missing')}")
        print("   hf download LiquidAI/LFM2-350M --local-dir model")
        return False
    else:
        print(f"✅ {t('installer.model_ok')}")
        return True

def create_launcher_scripts():
    """Create launcher scripts for different platforms"""
    print(f"\n🔧 {t('installer.creating_launcher')}")
    
    project_root = os.path.dirname(os.path.dirname(__file__))
    
    if os.name == 'nt':  # Windows
        script_content = """@echo off
title LFM2-350M Multilingual Chat
echo 🌍 Starting LFM2-350M Multilingual Chat Interface...
echo 🔗 Access at: http://localhost:7860
python run_chat.py
pause
"""
        script_path = os.path.join(project_root, "start_multilingual_chat.bat")
        with open(script_path, "w", encoding='utf-8') as f:
            f.write(script_content)
        print("✅ Created start_multilingual_chat.bat for Windows")
    else:  # Unix-like
        script_content = """#!/bin/bash
echo "🌍 Starting LFM2-350M Multilingual Chat Interface..."
echo "🔗 Access at: http://localhost:7860"
python3 run_chat.py
"""
        script_path = os.path.join(project_root, "start_multilingual_chat.sh")
        with open(script_path, "w", encoding='utf-8') as f:
            f.write(script_content)
        os.chmod(script_path, 0o755)
        print("✅ Created start_multilingual_chat.sh for Unix/Linux")
    
    print(f"✅ {t('installer.launcher_created')}")

def print_success_message():
    """Print success message with next steps"""
    print(f"\n🎉 {t('installer.success')}")
    print(f"\n📋 {t('installer.next_steps')}")
    
    if os.name == 'nt':
        print("   • Double-click start_multilingual_chat.bat")
        print(f"   • Or run: {t('installer.run_chat')}")
    else:
        print("   • Run: ./start_multilingual_chat.sh")
        print(f"   • Or run: {t('installer.run_chat')}")
    
    print(f"   • {t('installer.open_browser')}")
    print(f"\n🎊 {t('installer.enjoy')}")
    
    # Show supported languages
    print("\n🌍 Supported Languages:")
    languages = [
        "🇺🇸 English", "🇨🇳 中文", "🇯🇵 日本語", "🇰🇷 한국어",
        "🇫🇷 Français", "🇪🇸 Español", "🇩🇪 Deutsch", "🇸🇦 العربية"
    ]
    for i, lang in enumerate(languages):
        if i % 4 == 0:
            print("   ", end="")
        print(f"{lang:<15}", end=" ")
        if (i + 1) % 4 == 0:
            print()
    print()

def main():
    """Main installation process"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        print("\n❌ Python version check failed. Please install Python 3.8+")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print(f"\n❌ {t('installer.error', error='Dependency installation failed')}")
        sys.exit(1)
    
    # Check project files
    if not check_project_files():
        print(f"\n❌ {t('installer.error', error='Missing project files')}")
        sys.exit(1)
    
    # Check model files
    model_ready = check_model_files()
    
    # Create launcher scripts
    create_launcher_scripts()
    
    # Print success message
    if model_ready:
        print_success_message()
    else:
        print(f"\n📥 {t('installer.next_steps')}:")
        print("1. Download model files:")
        print("   hf download LiquidAI/LFM2-350M --local-dir model")
        print("2. Start the multilingual chat interface:")
        print(f"   {t('installer.run_chat')}")
        print(f"\n🎊 {t('installer.enjoy')}")

if __name__ == "__main__":
    main()
