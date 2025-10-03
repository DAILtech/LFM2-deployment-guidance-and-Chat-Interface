#!/usr/bin/env python3
"""
LFM2-350M Chat Interface Launcher
Launch the chat interface from the project root directory
"""

import sys
import os
from pathlib import Path

# Add src directory to Python path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

# Change to project root directory
os.chdir(Path(__file__).parent)

if __name__ == "__main__":
    try:
        from gradio_chat import main
        print("🌍 Starting Multilingual LFM2-350M Chat Interface...")
        main()
    except ImportError as e:
        print(f"❌ Error importing gradio_chat: {e}")
        print("Make sure all dependencies are installed:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error starting chat interface: {e}")
        sys.exit(1)
