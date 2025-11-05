#!/usr/bin/env python3
"""
Automated setup script for Pharmaceutical Innovation AI Agent System
"""
import os
import sys
import subprocess


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80 + "\n")


def check_python_version():
    """Verify Python version"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} detected")
        print("   This project requires Python 3.8 or higher")
        return False


def install_dependencies():
    """Install required Python packages"""
    print("📦 Installing dependencies from requirements.txt...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False


def setup_env_file():
    """Set up environment file"""
    if os.path.exists('.env'):
        print("⚠️  .env file already exists")
        response = input("   Overwrite? (y/N): ").strip().lower()
        if response != 'y':
            print("   Keeping existing .env file")
            return True
    
    if os.path.exists('.env.example'):
        try:
            with open('.env.example', 'r') as f:
                content = f.read()
            with open('.env', 'w') as f:
                f.write(content)
            print("✅ .env file created from template")
            print("   ⚠️  IMPORTANT: Edit .env and add your OpenAI API key!")
            return True
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False
    else:
        print("❌ .env.example not found")
        return False


def create_directories():
    """Create required directories"""
    dirs = ['reports', 'agents', 'mock_data']
    for dir_name in dirs:
        os.makedirs(dir_name, exist_ok=True)
    print("✅ Required directories created")
    return True


def print_next_steps():
    """Print next steps for user"""
    print_header("🎉 Setup Complete!")
    
    print("📝 NEXT STEPS:\n")
    print("1. Configure your OpenAI API key:")
    print("   • Edit the .env file")
    print("   • Replace 'your_openai_api_key_here' with your actual API key")
    print("   • Get a key from: https://platform.openai.com/api-keys\n")
    
    print("2. Verify your setup:")
    print("   python verify_setup.py\n")
    
    print("3. Start using the system:")
    print("   • Interactive mode: python main.py")
    print("   • Quick demo: python demo.py")
    print("   • See examples: python demo.py list\n")
    
    print("📖 Documentation:")
    print("   • README.md - Comprehensive documentation")
    print("   • QUICKSTART.md - Quick start guide")
    print("   • VIDEO_DEMO_SCRIPT.md - Demo presentation guide\n")
    
    print("🆘 Need help?")
    print("   • Run: python verify_setup.py")
    print("   • Check: README.md\n")


def main():
    """Main setup function"""
    print_header("🚀 Pharmaceutical Innovation AI Agent System - Setup")
    
    print("This script will:")
    print("  1. Check Python version")
    print("  2. Install required dependencies")
    print("  3. Set up environment configuration")
    print("  4. Create necessary directories\n")
    
    response = input("Continue? (Y/n): ").strip().lower()
    if response == 'n':
        print("Setup cancelled.")
        return
    
    # Step 1: Check Python version
    print_header("Step 1: Checking Python Version")
    if not check_python_version():
        print("\n❌ Setup failed: Incompatible Python version")
        return
    
    # Step 2: Install dependencies
    print_header("Step 2: Installing Dependencies")
    if not install_dependencies():
        print("\n❌ Setup failed: Could not install dependencies")
        return
    
    # Step 3: Set up environment file
    print_header("Step 3: Setting Up Environment")
    if not setup_env_file():
        print("\n❌ Setup failed: Could not create .env file")
        return
    
    # Step 4: Create directories
    print_header("Step 4: Creating Directories")
    if not create_directories():
        print("\n❌ Setup failed: Could not create directories")
        return
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()
