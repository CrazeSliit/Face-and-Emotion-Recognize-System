@echo off
color 0A
title Face Recognition System - Easy Launcher

echo.
echo ═══════════════════════════════════════════════════════════════
echo           🎥 Face Recognition & Emotion Detection 🎥
echo ═══════════════════════════════════════════════════════════════
echo.

REM Change to the script's directory
cd /d "%~dp0"

REM Check if virtual environment exists
if exist ".venv\Scripts\python.exe" (
    echo ✅ Using project virtual environment
    echo.
    ".venv\Scripts\python.exe" simple_app.py
) else (
    echo ⚠️  Virtual environment not found, using system Python
    echo.
    
    REM Check if system Python is available
    python --version >nul 2>&1
    if errorlevel 1 (
        echo ❌ Python is not installed or not in PATH
        echo.
        echo 💡 Please install Python from: https://www.python.org/downloads/
        echo    Make sure to check "Add Python to PATH" during installation
        echo.
        echo 🔧 Alternative: Run 'setup_environment.bat' first
        echo.
        pause
        exit /b 1
    )
    
    REM Try to install packages if not available
    python -c "import cv2" >nul 2>&1
    if errorlevel 1 (
        echo 📦 Installing required packages...
        pip install opencv-contrib-python numpy
    )
    
    echo ✅ Using system Python
    echo.
    python simple_app.py
)

echo.
echo 👋 Face Recognition System closed
echo.
pause
