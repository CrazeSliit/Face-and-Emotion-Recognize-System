@echo off
echo =======================================================
echo       Face Recognition and Emotion Detection System
echo =======================================================
echo.

REM Change to the script's directory
cd /d "%~dp0"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo.
    echo 💡 Please install Python from: https://www.python.org/downloads/
    echo    Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo ✅ Python found
python --version

REM Check if required packages are installed
echo.
echo 🔍 Checking dependencies...

python -c "import cv2; print('✅ OpenCV installed')" 2>nul
if errorlevel 1 (
    echo ❌ OpenCV not found, installing...
    echo.
    pip install opencv-contrib-python
    if errorlevel 1 (
        echo ❌ Failed to install OpenCV
        echo 💡 Try: pip install --user opencv-contrib-python
        pause
        exit /b 1
    )
)

python -c "import numpy; print('✅ NumPy installed')" 2>nul
if errorlevel 1 (
    echo ❌ NumPy not found, installing...
    echo.
    pip install numpy
    if errorlevel 1 (
        echo ❌ Failed to install NumPy
        echo 💡 Try: pip install --user numpy
        pause
        exit /b 1
    )
)

REM Check camera access
echo.
echo 🎥 Testing camera access...
python -c "import cv2; cap = cv2.VideoCapture(0); print('✅ Camera accessible' if cap.isOpened() else '❌ Camera not accessible'); cap.release()"

echo.
echo 🚀 Starting Face Recognition System...
echo.
echo 📋 Instructions:
echo    - Press 'q' to quit
echo    - Press 'a' to add a new face
echo    - Press 's' to save current frame
echo    - Make sure your face is well-lit
echo.

REM Check if virtual environment exists and use it
if exist ".venv\Scripts\python.exe" (
    echo Using virtual environment...
    ".venv\Scripts\python.exe" simple_app.py
) else (
    echo Using system Python...
    python simple_app.py
)

echo.
echo 👋 Face Recognition System closed
echo.
pause
