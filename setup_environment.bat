@echo off
color 0B
title Face Recognition System - Environment Setup

echo.
echo ═══════════════════════════════════════════════════════════════
echo              🔧 Setting Up Face Recognition System 🔧
echo ═══════════════════════════════════════════════════════════════
echo.

REM Change to the script's directory
cd /d "%~dp0"

echo 🔍 Step 1: Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo.
    echo 💡 Please install Python from: https://www.python.org/downloads/
    echo    Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
) else (
    echo ✅ Python found:
    python --version
)

echo.
echo 🌍 Step 2: Creating virtual environment...
if exist ".venv" (
    echo ⚠️  Virtual environment already exists, skipping creation
) else (
    python -m venv .venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        echo 💡 Using system Python instead
        goto :install_packages_system
    ) else (
        echo ✅ Virtual environment created successfully
    )
)

echo.
echo 📦 Step 3: Installing packages in virtual environment...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install opencv-contrib-python numpy

if errorlevel 1 (
    echo ⚠️  Installation in virtual environment failed, trying system-wide...
    goto :install_packages_system
) else (
    echo ✅ Packages installed successfully in virtual environment
    goto :test_installation
)

:install_packages_system
echo.
echo 📦 Installing packages system-wide...
pip install opencv-contrib-python numpy
if errorlevel 1 (
    echo ❌ Failed to install packages
    echo 💡 Try running as administrator
    pause
    exit /b 1
) else (
    echo ✅ Packages installed successfully system-wide
)

:test_installation
echo.
echo 🧪 Step 4: Testing installation...

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import cv2; import numpy; print('✅ All packages working!'); print('OpenCV version:', cv2.__version__)"
) else (
    python -c "import cv2; import numpy; print('✅ All packages working!'); print('OpenCV version:', cv2.__version__)"
)

if errorlevel 1 (
    echo ❌ Package test failed
    pause
    exit /b 1
)

echo.
echo 🎥 Step 5: Testing camera access...
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import cv2; cap = cv2.VideoCapture(0); print('✅ Camera accessible' if cap.isOpened() else '❌ Camera not accessible'); cap.release()"
) else (
    python -c "import cv2; cap = cv2.VideoCapture(0); print('✅ Camera accessible' if cap.isOpened() else '❌ Camera not accessible'); cap.release()"
)

echo.
echo ✅ Setup completed successfully!
echo.
echo 🚀 Next steps:
echo    1. Double-click "🎥_START_HERE.bat" to run the system
echo    2. Press 'a' in the camera window to add your face
echo    3. Press 'q' to quit when done
echo.
echo 💡 Tips:
echo    - Ensure good lighting for better face detection
echo    - Keep your face centered and at reasonable distance
echo    - Close other applications using the camera
echo.
pause
