"""
Create Desktop Shortcut for Face Recognition System
Run this script to create a desktop shortcut
"""

import os
import sys
from pathlib import Path

def create_desktop_shortcut():
    """Create a desktop shortcut for the Face Recognition System"""
    try:
        # Get the current directory (where the batch file is located)
        current_dir = Path(__file__).parent.absolute()
        batch_file = current_dir / "START_FACE_RECOGNITION.bat"
        
        # Get desktop path
        desktop = Path.home() / "Desktop"
        
        # Shortcut path
        shortcut_path = desktop / "Face Recognition System.lnk"
        
        # Try to create shortcut using Windows COM
        try:
            import win32com.client
            
            shell = win32com.client.Dispatch("WScript.Shell")
            shortcut = shell.CreateShortCut(str(shortcut_path))
            shortcut.Targetpath = str(batch_file)
            shortcut.WorkingDirectory = str(current_dir)
            shortcut.IconLocation = str(batch_file)
            shortcut.Description = "Face Recognition and Emotion Detection System"
            shortcut.save()
            
            print("✅ Desktop shortcut created successfully!")
            print(f"📍 Location: {shortcut_path}")
            return True
            
        except ImportError:
            # Fallback: Create a batch file on desktop
            desktop_batch = desktop / "Face Recognition System.bat"
            
            batch_content = f'''@echo off
cd /d "{current_dir}"
call "START_FACE_RECOGNITION.bat"
'''
            
            with open(desktop_batch, 'w') as f:
                f.write(batch_content)
            
            print("✅ Desktop launcher created successfully!")
            print(f"📍 Location: {desktop_batch}")
            print("💡 Note: Created as batch file (pywin32 not available for .lnk shortcut)")
            return True
            
    except Exception as e:
        print(f"❌ Failed to create desktop shortcut: {e}")
        return False

def main():
    print("=" * 60)
    print("    Face Recognition System - Desktop Shortcut Creator")
    print("=" * 60)
    print()
    
    if create_desktop_shortcut():
        print("\n🎉 Success!")
        print("\n📋 What you can do now:")
        print("   1. Double-click the shortcut on your desktop")
        print("   2. Or double-click 'START_FACE_RECOGNITION.bat' in this folder")
        print("   3. The system will automatically install dependencies if needed")
        print("\n💡 Tips:")
        print("   - Make sure your camera is not being used by other apps")
        print("   - Ensure good lighting for better face detection")
        print("   - Press 'a' in the camera window to add new faces")
    else:
        print("\n❌ Failed to create shortcut")
        print("💡 You can still double-click 'START_FACE_RECOGNITION.bat' to run the system")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
