"""
Setup script to create an executable for the Face Recognition System
Run this script to create a standalone executable
"""

import subprocess
import sys
import os

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("✅ PyInstaller is already installed")
        return True
    except ImportError:
        print("📦 Installing PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install PyInstaller")
            return False

def create_executable():
    """Create executable using PyInstaller"""
    print("🔨 Creating executable...")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Create a single executable file
        "--windowed",                   # Hide console window (remove if you want to see console)
        "--name=FaceRecognition",       # Name of the executable
        "--icon=NONE",                  # You can add an icon file here if you have one
        "--add-data=simple_face_emotion.py;.",  # Include the main module
        "--hidden-import=cv2",          # Ensure OpenCV is included
        "--hidden-import=numpy",        # Ensure NumPy is included
        "launcher.py"                   # Main script to convert
    ]
    
    try:
        subprocess.check_call(cmd)
        print("✅ Executable created successfully!")
        print("📁 Check the 'dist' folder for the executable file")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create executable: {e}")
        return False

def main():
    print("=" * 60)
    print("    Face Recognition System - Executable Builder")
    print("=" * 60)
    print()
    
    # Install PyInstaller
    if not install_pyinstaller():
        print("Cannot proceed without PyInstaller")
        input("Press Enter to exit...")
        return
    
    # Create executable
    if create_executable():
        print("\n🎉 Success! Your executable is ready!")
        print("📂 Location: dist/FaceRecognition.exe")
        print("\n📋 Next steps:")
        print("   1. Copy the executable to any location")
        print("   2. Double-click to run the Face Recognition System")
        print("   3. The first run may take longer as it extracts files")
        print("\n⚠️  Note: The executable includes all dependencies")
        print("    but still requires a working camera to function.")
    else:
        print("\n❌ Failed to create executable")
        print("💡 Alternative: Use the batch file 'run_face_recognition.bat'")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
