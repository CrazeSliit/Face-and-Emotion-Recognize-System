@echo off
title Face Recognition System

REM Set console colors (white text on blue background)
color 1F

cls
echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║            Face Recognition and Emotion Detection            ║
echo ║                        System Launcher                       ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

REM Change to the script's directory
cd /d "%~dp0"

REM Run the Python launcher
python launcher.py

REM Keep the window open if there was an error
if errorlevel 1 (
    echo.
    echo Press any key to exit...
    pause >nul
)
