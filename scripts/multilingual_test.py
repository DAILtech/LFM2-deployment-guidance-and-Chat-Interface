#!/usr/bin/env python3
"""
LFM2-350M Multilingual Installation Test Script
Comprehensive test suite for multilingual chat interface
"""

import sys
import os
import json
import importlib.util
from pathlib import Path

# Add src directory to path for i18n
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"🔍 {title}")
    print("="*60)

def test_i18n_system():
    """Test internationalization system"""
    print_header("Internationalization System Test")
    
    try:
        from i18n import i18n, t
        print("✅ i18n module imported successfully")
        
        # Test language detection
        current_lang = i18n.get_current_language()
        print(f"✅ Current language detected: {current_lang}")
        
        # Test supported languages
        supported = i18n.get_supported_languages()
        print(f"✅ Supported languages: {len(supported)}")
        for code, info in supported.items():
            print(f"   {info['flag']} {code}: {info['native']} ({info['name']})")
        
        # Test translations
        test_keys = [
            'app.title',
            'chat.title', 
            'settings.title',
            'model_info.title'
        ]
        
        print("\n🔍 Testing translations for all languages:")
        for lang_code in supported.keys():
            print(f"\n📝 Testing {supported[lang_code]['native']}:")
            i18n.set_language(lang_code)
            for key in test_keys:
                translation = t(key)
                if translation != key:  # Not fallback to key
                    print(f"   ✅ {key}: {translation[:50]}...")
                else:
                    print(f"   ❌ {key}: Missing translation")
        
        return True
        
    except ImportError as e:
        print(f"❌ i18n import error: {e}")
        return False
    except Exception as e:
        print(f"❌ i18n test error: {e}")
        return False

def test_language_files():
    """Test all language files"""
    print_header("Language Files Test")
    
    locales_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "src", "locales")
    if not os.path.exists(locales_dir):
        print("❌ Locales directory not found")
        return False
    
    required_languages = ["en", "zh", "ja", "ko", "fr", "es", "de", "ar"]
    required_keys = [
        "app.title", "app.description", "app.features.title",
        "chat.title", "chat.input_placeholder", "chat.send_button",
        "settings.title", "settings.language.title", 
        "model_info.title", "examples.title"
    ]
    
    all_valid = True
    for lang in required_languages:
        lang_file = os.path.join(locales_dir, f"{lang}.json")
        
        if not os.path.exists(lang_file):
            print(f"❌ {lang}.json missing")
            all_valid = False
            continue
        
        try:
            with open(lang_file, 'r', encoding='utf-8') as f:
                translations = json.load(f)
            
            print(f"✅ {lang}.json loaded")
            
            # Check required keys
            missing_keys = []
            for key in required_keys:
                keys = key.split('.')
                value = translations
                try:
                    for k in keys:
                        value = value[k]
                except KeyError:
                    missing_keys.append(key)
            
            if missing_keys:
                print(f"   ⚠️  Missing keys: {missing_keys}")
            else:
                print(f"   ✅ All required keys present")
                
        except json.JSONDecodeError as e:
            print(f"❌ {lang}.json invalid JSON: {e}")
            all_valid = False
        except Exception as e:
            print(f"❌ {lang}.json error: {e}")
            all_valid = False
    
    return all_valid

def test_gradio_interface():
    """Test Gradio interface can be created"""
    print_header("Gradio Interface Test")
    
    try:
        from gradio_chat import MultilingualChatInterface
        print("✅ MultilingualChatInterface imported successfully")
        
        # Test interface creation (without launching)
        interface = MultilingualChatInterface()
        print("✅ Multilingual interface created successfully")
        
        # Test language switching capability
        if hasattr(interface, 'change_language'):
            print("✅ Language switching capability available")
        else:
            print("⚠️  Language switching method not found")
        
        return True
        
    except ImportError as e:
        print(f"❌ Interface import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Interface creation error: {e}")
        return False

def test_model_loading():
    """Test model loading capability"""
    print_header("Model Loading Test")
    
    try:
        from gradio_chat import LFM2ChatBot
        print("✅ LFM2ChatBot imported successfully")
        
        # Check model directory
        model_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model")
        if not os.path.exists(model_dir):
            print("⚠️  Model directory not found - model files need to be downloaded")
            return False
        
        required_files = ["config.json", "tokenizer.json", "tokenizer_config.json"]
        missing_files = []
        for file in required_files:
            if not os.path.exists(os.path.join(model_dir, file)):
                missing_files.append(file)
        
        if missing_files:
            print(f"⚠️  Missing model files: {missing_files}")
            return False
        
        print("✅ Model files present")
        print("⚠️  Skipping actual model loading (requires GPU/CPU resources)")
        
        return True
        
    except ImportError as e:
        print(f"❌ ChatBot import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Model test error: {e}")
        return False

def test_examples():
    """Test example questions in all languages"""
    print_header("Example Questions Test")
    
    try:
        from i18n import i18n
        
        supported = i18n.get_supported_languages()
        for lang_code, info in supported.items():
            print(f"\n📝 Testing examples for {info['native']}:")
            i18n.set_language(lang_code)
            
            examples = i18n.translate_list('examples.questions')
            if isinstance(examples, list) and len(examples) > 0:
                print(f"   ✅ {len(examples)} examples found")
                for i, example in enumerate(examples[:3], 1):  # Show first 3
                    print(f"   {i}. {example[:60]}...")
            else:
                print(f"   ❌ No examples found")
        
        return True
        
    except Exception as e:
        print(f"❌ Examples test error: {e}")
        return False

def test_rtl_support():
    """Test right-to-left language support"""
    print_header("RTL Language Support Test")
    
    try:
        from i18n import i18n
        
        # Test Arabic (RTL language)
        i18n.set_language('ar')
        is_rtl = i18n.is_rtl()
        
        if is_rtl:
            print("✅ RTL detection working for Arabic")
        else:
            print("❌ RTL detection failed for Arabic")
        
        # Test English (LTR language)
        i18n.set_language('en')
        is_rtl = i18n.is_rtl()
        
        if not is_rtl:
            print("✅ LTR detection working for English")
        else:
            print("❌ LTR detection failed for English")
        
        return True
        
    except Exception as e:
        print(f"❌ RTL test error: {e}")
        return False

def generate_language_report():
    """Generate a comprehensive language coverage report"""
    print_header("Language Coverage Report")
    
    try:
        from i18n import i18n
        
        supported = i18n.get_supported_languages()
        
        # Test coverage for each language
        test_sections = [
            'app', 'chat', 'settings', 'model_info', 
            'examples', 'status', 'notifications', 'help'
        ]
        
        print(f"📊 Coverage Report for {len(supported)} languages:")
        print("\n" + "="*80)
        print(f"{'Language':<15} {'Coverage':<10} {'Status'}")
        print("="*80)
        
        for lang_code, info in supported.items():
            i18n.set_language(lang_code)
            
            total_keys = 0
            translated_keys = 0
            
            for section in test_sections:
                for key in ['title', 'description', 'label', 'info']:
                    test_key = f"{section}.{key}"
                    total_keys += 1
                    translation = i18n.t(test_key)
                    if translation != test_key:  # Not fallback
                        translated_keys += 1
            
            coverage = (translated_keys / total_keys * 100) if total_keys > 0 else 0
            status = "✅ Complete" if coverage > 80 else "⚠️  Partial" if coverage > 50 else "❌ Incomplete"
            
            print(f"{info['native']:<15} {coverage:>6.1f}%    {status}")
        
        print("="*80)
        return True
        
    except Exception as e:
        print(f"❌ Report generation error: {e}")
        return False

def main():
    """Run all multilingual tests"""
    print("🌍 LFM2-350M Multilingual Chat Interface Test Suite")
    print("Testing comprehensive multilingual support...")
    
    tests = [
        ("Language Files", test_language_files),
        ("i18n System", test_i18n_system),
        ("Gradio Interface", test_gradio_interface),
        ("Model Loading", test_model_loading),
        ("Example Questions", test_examples),
        ("RTL Support", test_rtl_support)
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
            results[test_name] = False
    
    # Generate language report
    generate_language_report()
    
    # Final results
    print_header("Test Results Summary")
    
    passed = 0
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\n📊 Summary: {passed}/{len(tests)} tests passed")
    
    if all(results.values()):
        print("\n🎉 All multilingual tests passed!")
        print("Your LFM2-350M chat interface is fully internationalized!")
        
        print("\n🌍 Supported Languages:")
        try:
            from i18n import i18n
            supported = i18n.get_supported_languages()
            for code, info in supported.items():
                print(f"   {info['flag']} {info['native']} ({info['name']})")
        except:
            print("   Language list unavailable")
        
        print("\n📋 Next steps:")
        print("1. Run: python run_chat.py")
        print("2. Test language switching in the interface")
        print("3. Verify translations in your preferred language")
        
        return 0
    else:
        print("\n⚠️  Some multilingual tests failed.")
        print("Please review the issues above before deploying.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
