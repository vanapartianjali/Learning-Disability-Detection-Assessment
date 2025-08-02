#!/usr/bin/env python3
"""
Deployment Script for Learning Disability Detection App
Checks all requirements and provides deployment instructions
"""

import os
import sys
import subprocess
import importlib

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.8+")
        return False

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("\n🔍 Checking dependencies...")
    
    required_packages = [
        'streamlit',
        'pandas', 
        'numpy',
        'sklearn',
        'plotly',
        'typing_extensions',
        'speech_recognition',
        'pydub',
        'fpdf'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - Missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️ Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies installed")
        return True

def check_files():
    """Check if all required files exist"""
    print("\n🔍 Checking required files...")
    
    required_files = [
        'app.py',
        'requirements.txt',
        'random_forest.pkl',
        'logistic_regression.pkl',
        'Extended_StudentsPerformance.csv',
        '.streamlit/config.toml',
        'README.md'
    ]
    
    missing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - Missing")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n⚠️ Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("\n✅ All required files present")
        return True

def test_app():
    """Test if the app can be imported"""
    print("\n🔍 Testing app import...")
    try:
        import app
        print("✅ App imports successfully")
        return True
    except Exception as e:
        print(f"❌ App import failed: {e}")
        return False

def run_tests():
    """Run the comprehensive test suite"""
    print("\n🔍 Running comprehensive tests...")
    try:
        result = subprocess.run([sys.executable, 'test_all_functions.py'], 
                              capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            print("✅ All tests passed")
            return True
        else:
            print(f"❌ Tests failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Test execution failed: {e}")
        return False

def deployment_instructions():
    """Print deployment instructions"""
    print("\n" + "="*60)
    print("🚀 DEPLOYMENT INSTRUCTIONS")
    print("="*60)
    
    print("\n📋 Step 1: Create GitHub Repository")
    print("1. Go to https://github.com")
    print("2. Click '+' → 'New repository'")
    print("3. Name: learning-disability-detection")
    print("4. Make it Public")
    print("5. Don't initialize with README")
    print("6. Click 'Create repository'")
    
    print("\n📋 Step 2: Push to GitHub")
    print("Run these commands:")
    print("git remote add origin https://github.com/YOUR_USERNAME/learning-disability-detection.git")
    print("git branch -M main")
    print("git push -u origin main")
    
    print("\n📋 Step 3: Deploy to Streamlit Cloud")
    print("1. Go to https://share.streamlit.io")
    print("2. Sign in with GitHub")
    print("3. Click 'New app'")
    print("4. Repository: yourusername/learning-disability-detection")
    print("5. Branch: main")
    print("6. Main file path: app.py")
    print("7. Click 'Deploy'")
    
    print("\n📋 Step 4: Access Your App")
    print("Your app will be available at:")
    print("https://your-app-name.streamlit.app")
    
    print("\n🎉 Your Learning Disability Detection app will be live!")

def main():
    """Main deployment check function"""
    print("🧠 Learning Disability Detection App - Deployment Check")
    print("="*60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Required Files", check_files),
        ("App Import", test_app),
        ("Comprehensive Tests", run_tests)
    ]
    
    all_passed = True
    
    for check_name, check_func in checks:
        if not check_func():
            all_passed = False
    
    if all_passed:
        print("\n🎉 ALL CHECKS PASSED!")
        print("Your app is ready for deployment!")
        deployment_instructions()
    else:
        print("\n⚠️ SOME CHECKS FAILED!")
        print("Please fix the issues above before deploying.")
        print("\nCommon fixes:")
        print("1. Install missing packages: pip install -r requirements.txt")
        print("2. Ensure all files are present")
        print("3. Run: python test_all_functions.py")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 