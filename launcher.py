#!/usr/bin/env python3
"""
Face Recognition System Launcher
Auto-installer and launcher for the face recognition system
"""

import sys
import os
import subprocess
import importlib.util

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ is required")
        print(f"   Current version: {sys.version}")
        input("Press Enter to exit...")
        sys.exit(1)
    print(f"✅ Python {sys.version.split()[0]} found")

def install_package(package_name, import_name=None):
    """Install a package using pip"""
    if import_name is None:
        import_name = package_name
    
    try:
        importlib.import_module(import_name)
        print(f"✅ {package_name} is already installed")
        return True
    except ImportError:
        print(f"📦 Installing {package_name}...")
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", package_name
            ])
            print(f"✅ {package_name} installed successfully")
            return True
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package_name}")
            try:
                print(f"🔄 Trying with --user flag...")
                subprocess.check_call([
                    sys.executable, "-m", "pip", "install", "--user", package_name
                ])
                print(f"✅ {package_name} installed successfully with --user")
                return True
            except subprocess.CalledProcessError:
                print(f"❌ Failed to install {package_name} with --user")
                return False

def check_camera():
    """Test camera access"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Camera is accessible")
            cap.release()
            return True
        else:
            print("⚠️ Camera might not be accessible")
            cap.release()
            return False
    except Exception as e:
        print(f"⚠️ Camera test failed: {e}")
        return False

def main():
    """Main launcher function"""
    print("=" * 60)
    print("      Face Recognition and Emotion Detection System")
    print("=" * 60)
    print()
    
    # Check Python version
    check_python_version()
    
    # Check and install dependencies
    print("\n🔍 Checking dependencies...")
    
    packages = [
        ("opencv-contrib-python", "cv2"),
        ("numpy", "numpy"),
    ]
    
    all_installed = True
    for package, import_name in packages:
        if not install_package(package, import_name):
            all_installed = False
    
    if not all_installed:
        print("\n❌ Some packages failed to install")
        print("💡 Please install them manually:")
        print("   pip install opencv-contrib-python numpy")
        input("Press Enter to exit...")
        sys.exit(1)
    
    # Test camera
    print("\n🎥 Testing camera...")
    check_camera()
    
    # Import and run the system
    print("\n🚀 Starting Face Recognition System...")
    print("\n📋 Instructions:")
    print("   - Press 'q' to quit")
    print("   - Press 'a' to add a new face")
    print("   - Press 's' to save current frame")
    print("   - Make sure your face is well-lit")
    print()
    
    try:
        # Change to the script's directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Check if virtual environment exists
        venv_python = os.path.join(os.getcwd(), ".venv", "Scripts", "python.exe")
        if os.path.exists(venv_python):
            print("✅ Using virtual environment")
            # Run using virtual environment
            subprocess.run([venv_python, "-c", 
                "from simple_face_emotion import SimpleFaceEmotionSystem; system = SimpleFaceEmotionSystem(); system.start_recognition()"])
        else:
            # Import and run the main system
            from simple_face_emotion import SimpleFaceEmotionSystem
            
            system = SimpleFaceEmotionSystem()
            system.start_recognition()
        
    except KeyboardInterrupt:
        print("\n🛑 System interrupted by user")
    except Exception as e:
        print(f"\n❌ Error running system: {e}")
        print("\n🔧 Troubleshooting:")
        print("   1. Make sure your camera is not being used by another app")
        print("   2. Check camera permissions in Windows settings")
        print("   3. Try running as administrator")
        input("Press Enter to exit...")
    
    print("\n👋 Face Recognition System closed")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
