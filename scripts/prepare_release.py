#!/usr/bin/env python3
"""
GitHub Release Preparation Script
Automates the final steps for preparing the LFM2-350M Chat Interface for GitHub release
"""

import os
import sys
import re
import subprocess
from pathlib import Path
import json

def print_banner():
    """Print release preparation banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║               🚀 GitHub Release Preparation                 ║
    ║              LFM2-350M Chat Interface v1.0.0               ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_git_repo():
    """Check if this is a git repository"""
    if not os.path.exists('.git'):
        print("❌ Error: This is not a git repository!")
        print("   Initialize with: git init")
        return False
    print("✅ Git repository detected")
    return True

def get_github_username():
    """Get GitHub username from user input"""
    print("\n📝 GitHub Repository Configuration")
    print("=" * 50)
    
    # Try to detect from git remote
    try:
        result = subprocess.run(['git', 'remote', 'get-url', 'origin'], 
                              capture_output=True, text=True, check=True)
        remote_url = result.stdout.strip()
        if 'github.com' in remote_url:
            # Extract username from URL like git@github.com:username/repo.git
            if '@github.com:' in remote_url:
                username = remote_url.split(':')[1].split('/')[0]
                print(f"🔍 Detected GitHub username from remote: {username}")
                use_detected = input(f"Use this username? (y/n): ").lower().strip()
                if use_detected == 'y':
                    return username
            # Extract from https URL
            elif 'https://github.com/' in remote_url:
                username = remote_url.split('/')[-2]
                print(f"🔍 Detected GitHub username from remote: {username}")
                use_detected = input(f"Use this username? (y/n): ").lower().strip()
                if use_detected == 'y':
                    return username
    except subprocess.CalledProcessError:
        pass
    
    # Manual input
    username = input("📝 Enter your GitHub username: ").strip()
    if not username:
        print("❌ Username cannot be empty!")
        return None
    
    return username

def get_repo_name():
    """Get repository name from user input"""
    print("\n📁 Repository Name Configuration")
    default_name = "lfm2-chat-interface"
    repo_name = input(f"📝 Enter repository name (default: {default_name}): ").strip()
    return repo_name if repo_name else default_name

def update_links_in_file(file_path, username, repo_name):
    """Update GitHub links in a specific file"""
    if not os.path.exists(file_path):
        return False
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace template URLs
        content = content.replace('your-username', username)
        content = content.replace('lfm2-chat-interface', repo_name)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
    except Exception as e:
        print(f"⚠️  Warning: Could not update {file_path}: {e}")
        return False

def update_all_links(username, repo_name):
    """Update GitHub links in all relevant files"""
    print("\n🔗 Updating GitHub links...")
    
    files_to_update = [
        "README.md",
        "README_EN.md", "README_ZH.md", "README_JA.md", 
        "README_KO.md", "README_FR.md", "README_ES.md",
        "CONTRIBUTING.md",
        "RELEASE_NOTES.md",
        "setup.py",
        "PROJECT_CHECKLIST.md"
    ]
    
    updated_count = 0
    for file_path in files_to_update:
        if update_links_in_file(file_path, username, repo_name):
            print(f"  ✅ Updated {file_path}")
            updated_count += 1
        else:
            print(f"  ⚠️  Skipped {file_path}")
    
    print(f"\n📊 Updated {updated_count}/{len(files_to_update)} files")

def run_tests():
    """Run basic tests to verify everything works"""
    print("\n🧪 Running basic tests...")
    
    tests = [
        ("Python syntax check", [sys.executable, "-m", "py_compile", "gradio_chat.py"]),
        ("Installation test", [sys.executable, "test_installation.py"]),
        ("Import test", [sys.executable, "-c", "import gradio_chat; print('✅ Import successful')"]),
    ]
    
    all_passed = True
    for test_name, command in tests:
        try:
            result = subprocess.run(command, capture_output=True, text=True, timeout=30)
            if result.returncode == 0:
                print(f"  ✅ {test_name}")
            else:
                print(f"  ❌ {test_name} failed: {result.stderr}")
                all_passed = False
        except subprocess.TimeoutExpired:
            print(f"  ⏰ {test_name} timed out")
            all_passed = False
        except Exception as e:
            print(f"  ❌ {test_name} error: {e}")
            all_passed = False
    
    return all_passed

def create_git_setup_script(username, repo_name):
    """Create a script to help with git setup"""
    script_content = f"""#!/bin/bash
# Git Setup Script for LFM2-350M Chat Interface

echo "🔧 Setting up Git repository..."

# Initialize git if needed
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
fi

# Add all files
echo "📝 Adding files to Git..."
git add .

# Commit if there are changes
if ! git diff --cached --exit-code > /dev/null; then
    echo "💾 Committing changes..."
    git commit -m "feat: initial release of LFM2-350M chat interface v1.0.0

- Complete multilingual chat interface for LiquidAI LFM2-350M
- 6 language documentation (EN, ZH, JA, KO, FR, ES)
- Automated installation and testing scripts
- GitHub Actions CI/CD pipeline
- Production-ready deployment guides"
else
    echo "ℹ️  No changes to commit"
fi

# Set up remote
echo "🔗 Setting up GitHub remote..."
git branch -M main

# Check if remote exists
if git remote get-url origin > /dev/null 2>&1; then
    echo "ℹ️  Remote 'origin' already exists"
    git remote -v
else
    echo "📡 Adding remote origin..."
    git remote add origin https://github.com/{username}/{repo_name}.git
fi

echo ""
echo "🎉 Git setup complete!"
echo ""
echo "Next steps:"
echo "1. Create repository at: https://github.com/{username}/{repo_name}"
echo "2. Run: git push -u origin main"
echo "3. Create release at: https://github.com/{username}/{repo_name}/releases/new"
echo ""
echo "Repository URL: https://github.com/{username}/{repo_name}"
"""
    
    # Save as shell script
    with open("setup_git.sh", "w") as f:
        f.write(script_content)
    
    # Make executable on Unix systems
    try:
        os.chmod("setup_git.sh", 0o755)
    except:
        pass
    
    # Also create Windows batch file
    batch_content = f"""@echo off
echo 🔧 Setting up Git repository...

REM Initialize git if needed
if not exist ".git" (
    echo 📁 Initializing Git repository...
    git init
)

REM Add all files
echo 📝 Adding files to Git...
git add .

REM Commit changes
echo 💾 Committing changes...
git commit -m "feat: initial release of LFM2-350M chat interface v1.0.0"

REM Set up remote
echo 🔗 Setting up GitHub remote...
git branch -M main
git remote add origin https://github.com/{username}/{repo_name}.git

echo.
echo 🎉 Git setup complete!
echo.
echo Next steps:
echo 1. Create repository at: https://github.com/{username}/{repo_name}
echo 2. Run: git push -u origin main
echo 3. Create release at: https://github.com/{username}/{repo_name}/releases/new
echo.
echo Repository URL: https://github.com/{username}/{repo_name}
pause
"""
    
    with open("setup_git.bat", "w") as f:
        f.write(batch_content)
    
    print("✅ Created Git setup scripts: setup_git.sh and setup_git.bat")

def generate_release_checklist(username, repo_name):
    """Generate a personalized release checklist"""
    checklist = f"""
# 🚀 GitHub Release Checklist for {username}/{repo_name}

## Pre-Release Steps
- [ ] Verify all links point to correct repository
- [ ] Test installation on clean environment  
- [ ] Run all test scripts successfully
- [ ] Review all documentation for accuracy

## GitHub Repository Setup
- [ ] Create repository: https://github.com/{username}/{repo_name}
- [ ] Set repository description: "Interactive chat interface for LiquidAI's LFM2-350M language model with multilingual support"
- [ ] Add topics: ai, chatbot, gradio, liquid-ai, lfm2, language-model
- [ ] Enable Issues and Discussions

## Release Creation
- [ ] Push code: `git push -u origin main`
- [ ] Create release: https://github.com/{username}/{repo_name}/releases/new
- [ ] Tag version: v1.0.0
- [ ] Use RELEASE_NOTES.md content for release description
- [ ] Mark as "Latest release"

## Post-Release
- [ ] Test download and installation from GitHub
- [ ] Update project status in social media (optional)
- [ ] Monitor for issues and user feedback
- [ ] Star the repository to show it's active! ⭐

## URLs to Bookmark
- Repository: https://github.com/{username}/{repo_name}
- Issues: https://github.com/{username}/{repo_name}/issues  
- Releases: https://github.com/{username}/{repo_name}/releases
- Actions: https://github.com/{username}/{repo_name}/actions
"""
    
    with open("release_checklist.md", "w") as f:
        f.write(checklist)
    
    print("✅ Created personalized release checklist: release_checklist.md")

def main():
    """Main release preparation process"""
    print_banner()
    
    # Check prerequisites
    if not check_git_repo():
        sys.exit(1)
    
    # Get configuration
    username = get_github_username()
    if not username:
        print("❌ Cannot proceed without GitHub username")
        sys.exit(1)
    
    repo_name = get_repo_name()
    
    print(f"\n🔧 Configuration Summary:")
    print(f"   GitHub Username: {username}")
    print(f"   Repository Name: {repo_name}")
    print(f"   Repository URL: https://github.com/{username}/{repo_name}")
    
    confirm = input(f"\nProceed with this configuration? (y/n): ").lower().strip()
    if confirm != 'y':
        print("❌ Aborted by user")
        sys.exit(1)
    
    # Update all links
    update_all_links(username, repo_name)
    
    # Run tests
    print("\n" + "="*60)
    if run_tests():
        print("✅ All tests passed!")
    else:
        print("⚠️  Some tests failed - please review before release")
        continue_anyway = input("Continue anyway? (y/n): ").lower().strip()
        if continue_anyway != 'y':
            print("❌ Aborted due to test failures")
            sys.exit(1)
    
    # Create helper scripts
    print("\n" + "="*60)
    print("📝 Creating release helper files...")
    create_git_setup_script(username, repo_name)
    generate_release_checklist(username, repo_name)
    
    # Final instructions
    print("\n" + "="*60)
    print("🎉 Release preparation complete!")
    print("="*60)
    
    print(f"\n✅ Your LFM2-350M Chat Interface project is ready for GitHub!")
    print(f"\n🔗 Repository will be at: https://github.com/{username}/{repo_name}")
    
    print(f"\n📋 Next steps:")
    print(f"1. Create the repository on GitHub:")
    print(f"   👉 https://github.com/new")
    print(f"   📝 Name: {repo_name}")
    print(f"   📄 Description: Interactive chat interface for LiquidAI's LFM2-350M")
    print(f"   🏷️  Topics: ai, chatbot, gradio, liquid-ai, lfm2")
    
    print(f"\n2. Push your code:")
    if os.name == 'nt':
        print(f"   💻 Windows: Double-click setup_git.bat")
    else:
        print(f"   🐧 Linux/Mac: Run ./setup_git.sh")
    print(f"   📤 Or manually: git push -u origin main")
    
    print(f"\n3. Create your first release:")
    print(f"   🚀 Go to: https://github.com/{username}/{repo_name}/releases/new")
    print(f"   🏷️  Tag: v1.0.0")
    print(f"   📝 Copy content from RELEASE_NOTES.md")
    
    print(f"\n4. Follow the checklist:")
    print(f"   📋 Check: release_checklist.md")
    
    print(f"\n🌟 Your multilingual AI chat interface is ready to serve users worldwide!")
    print(f"   Thank you for contributing to the open source AI community! 🤖❤️")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

