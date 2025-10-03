#!/usr/bin/env python3
"""
LFM2-350M Installation Test Script
Quick test to verify that everything is installed and working correctly
"""

import sys
import os
import importlib.util
from pathlib import Path

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"🔍 {title}")
    print("="*60)

def check_python_version():
    """Check Python version compatibility"""
    print(f"Python version: {sys.version}")
    
    if sys.version_info >= (3, 8):
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python 3.8+ required")
        return False

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        "torch", "transformers", "gradio", "accelerate", "huggingface_hub"
    ]
    
    results = {}
    for package in required_packages:
        try:
            spec = importlib.util.find_spec(package)
            if spec is not None:
                module = importlib.import_module(package)
                version = getattr(module, "__version__", "Unknown")
                print(f"✅ {package}: {version}")
                results[package] = True
            else:
                print(f"❌ {package}: Not installed")
                results[package] = False
        except ImportError:
            print(f"❌ {package}: Import error")
            results[package] = False
    
    return all(results.values())

def check_model_files():
    """Check if model files are present"""
    required_files = [
        "model/config.json",
        "model/tokenizer.json",
        "model/tokenizer_config.json",
        "model/special_tokens_map.json",
    ]
    
    optional_files = [
        "model/model.safetensors",
        "model/generation_config.json",
        "model/chat_template.jinja"
    ]
    
    print("Required model files:")
    required_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            required_present = False
    
    print("\nOptional model files:")
    for file in optional_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"⚠️  {file} - Missing (optional)")
    
    return required_present

def check_project_files():
    """Check if all project files are present"""
    project_files = [
        "src/gradio_chat.py",
        "README.md",
        "requirements.txt",
        "docs/DEPLOYMENT.md",
        "scripts/install.py"
    ]
    
    all_present = True
    for file in project_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            all_present = False
    
    return all_present

def test_imports():
    """Test importing the main module"""
    try:
        # Add src directory to path
        import sys
        src_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src')
        sys.path.insert(0, src_path)
        
        import gradio_chat
        print("✅ gradio_chat module imports successfully")
        
        # Test if main components exist
        if hasattr(gradio_chat, 'LFM2ChatBot'):
            print("✅ LFM2ChatBot class found")
        else:
            print("❌ LFM2ChatBot class not found")
            return False
            
        if hasattr(gradio_chat, 'main'):
            print("✅ main function found")
        else:
            print("❌ main function not found")
            return False
            
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_torch_setup():
    """Test PyTorch configuration"""
    try:
        import torch
        print(f"PyTorch version: {torch.__version__}")
        
        # Check CUDA availability
        if torch.cuda.is_available():
            print(f"✅ CUDA available - {torch.cuda.device_count()} device(s)")
            print(f"   Current device: {torch.cuda.get_device_name()}")
        else:
            print("ℹ️  CUDA not available - will use CPU")
        
        # Test tensor creation
        x = torch.randn(2, 3)
        print("✅ PyTorch tensor operations work")
        
        return True
    except Exception as e:
        print(f"❌ PyTorch test failed: {e}")
        return False

def test_gradio_setup():
    """Test Gradio installation"""
    try:
        import gradio as gr
        print(f"Gradio version: {gr.__version__}")
        
        # Test basic interface creation (don't launch)
        def dummy_fn(x):
            return f"Echo: {x}"
        
        demo = gr.Interface(fn=dummy_fn, inputs="text", outputs="text")
        print("✅ Gradio interface creation works")
        
        return True
    except Exception as e:
        print(f"❌ Gradio test failed: {e}")
        return False

def provide_recommendations(issues):
    """Provide recommendations based on found issues"""
    print_header("Recommendations")
    
    if not issues:
        print("🎉 Everything looks good! You can start using the chat interface.")
        print("\nNext steps:")
        print("1. Run: python src/gradio_chat.py")
        print("2. Open: http://localhost:7860")
        print("3. Check examples: python examples/basic_usage.py")
        return
    
    print("Found the following issues:")
    for issue in issues:
        print(f"❌ {issue}")
    
    print("\n🔧 Suggested fixes:")
    
    if "Python version" in str(issues):
        print("• Upgrade Python to version 3.8 or higher")
    
    if "Dependencies" in str(issues):
        print("• Run: pip install -r requirements.txt")
        print("• Or run: python install.py")
    
    if "Model files" in str(issues):
        print("• Download model: hf download LiquidAI/LFM2-350M --local-dir model")
        print("• Or run: python scripts/install.py")
    
    if "Project files" in str(issues):
        print("• Make sure you have all project files")
        print("• Re-clone the repository if needed")
    
    if "Import" in str(issues):
        print("• Check dependencies installation")
        print("• Verify all project files are present")

def main():
    """Run all installation tests"""
    print("🧪 LFM2-350M Installation Test")
    print("Testing your installation to ensure everything works correctly...")
    
    issues = []
    
    # Test Python version
    print_header("Python Version Check")
    if not check_python_version():
        issues.append("Python version compatibility")
    
    # Test dependencies
    print_header("Dependencies Check")
    if not check_dependencies():
        issues.append("Dependencies missing or broken")
    
    # Test model files
    print_header("Model Files Check")
    if not check_model_files():
        issues.append("Model files missing")
    
    # Test project files
    print_header("Project Files Check")
    if not check_project_files():
        issues.append("Project files missing")
    
    # Test imports
    print_header("Import Test")
    if not test_imports():
        issues.append("Import errors")
    
    # Test PyTorch
    print_header("PyTorch Test")
    if not test_torch_setup():
        issues.append("PyTorch setup issues")
    
    # Test Gradio
    print_header("Gradio Test")
    if not test_gradio_setup():
        issues.append("Gradio setup issues")
    
    # Provide recommendations
    provide_recommendations(issues)
    
    # Summary
    if not issues:
        print("\n🎉 All tests passed! Your installation is ready to use.")
        return 0
    else:
        print(f"\n⚠️  Found {len(issues)} issue(s). Please fix them before using the chat interface.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

