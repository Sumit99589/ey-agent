"""
Setup verification script
Run this to verify your environment is correctly configured
"""
import sys
import os


def check_python_version():
    """Check if Python version is 3.8+"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version: {}.{}.{} (OK)".format(version.major, version.minor, version.micro))
        return True
    else:
        print("❌ Python version: {}.{}.{} (Need 3.8+)".format(version.major, version.minor, version.micro))
        return False


def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'langchain',
        'langchain_openai',
        'openai',
        'dotenv',
        'pandas',
        'reportlab',
        'openpyxl'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'dotenv':
                __import__('dotenv')
            elif package == 'langchain_openai':
                __import__('langchain_openai')
            else:
                __import__(package)
            print(f"✅ Package '{package}' installed")
        except ImportError:
            print(f"❌ Package '{package}' NOT installed")
            missing_packages.append(package)
    
    return len(missing_packages) == 0, missing_packages


def check_env_file():
    """Check if .env file exists and has API key"""
    if not os.path.exists('.env'):
        print("❌ .env file NOT found")
        print("   → Copy .env.example to .env and add your OpenAI API key")
        return False
    
    print("✅ .env file exists")
    
    # Check if API key is set
    with open('.env', 'r') as f:
        content = f.read()
        if 'OPENAI_API_KEY=' in content and 'your_openai_api_key_here' not in content:
            # Check if it's not just the placeholder
            for line in content.split('\n'):
                if line.startswith('OPENAI_API_KEY=') and len(line.split('=')[1].strip()) > 10:
                    print("✅ OpenAI API key is configured")
                    return True
    
    print("⚠️  OpenAI API key not configured in .env")
    print("   → Edit .env and add: OPENAI_API_KEY=sk-your-actual-key")
    return False


def check_directories():
    """Check if required directories exist"""
    dirs = ['agents', 'mock_data', 'reports']
    all_exist = True
    
    for dir_name in dirs:
        if os.path.exists(dir_name):
            print(f"✅ Directory '{dir_name}' exists")
        else:
            print(f"❌ Directory '{dir_name}' NOT found")
            all_exist = False
    
    return all_exist


def main():
    print("\n" + "="*80)
    print("🔍 PHARMACEUTICAL AI AGENT SYSTEM - SETUP VERIFICATION")
    print("="*80 + "\n")
    
    checks_passed = 0
    total_checks = 4
    
    # Check 1: Python version
    print("📌 Check 1: Python Version")
    if check_python_version():
        checks_passed += 1
    print()
    
    # Check 2: Dependencies
    print("📌 Check 2: Python Dependencies")
    deps_ok, missing = check_dependencies()
    if deps_ok:
        checks_passed += 1
    else:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("   → Run: pip install -r requirements.txt")
    print()
    
    # Check 3: Environment file
    print("📌 Check 3: Environment Configuration")
    if check_env_file():
        checks_passed += 1
    print()
    
    # Check 4: Directory structure
    print("📌 Check 4: Project Structure")
    if check_directories():
        checks_passed += 1
    print()
    
    # Summary
    print("="*80)
    print(f"📊 VERIFICATION SUMMARY: {checks_passed}/{total_checks} checks passed")
    print("="*80 + "\n")
    
    if checks_passed == total_checks:
        print("✅ ALL CHECKS PASSED! Your environment is ready.")
        print("\n🚀 Next steps:")
        print("   1. Run interactive mode: python main.py")
        print("   2. Or run demo: python demo.py")
        print("   3. See QUICKSTART.md for more options\n")
    else:
        print("⚠️  SOME CHECKS FAILED. Please fix the issues above.\n")
        print("📖 Need help? Check README.md or QUICKSTART.md\n")
    
    return checks_passed == total_checks


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
