@echo off
title AI-Powered Procurement System Launcher
color 0A

echo =====================================================
echo   AI-Powered Procurement Automation System
echo   Multi-Application Launcher
echo =====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ and add it to your PATH
    echo.
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Install/check requirements
echo 📦 Installing/checking requirements...
pip install streamlit pandas plotly numpy requests --quiet >nul 2>&1
if errorlevel 1 (
    echo ⚠️ Some packages may have failed to install
    echo Continuing with launch...
)

echo ✅ Requirements checked
echo.

echo 🚀 Starting AI-Powered Procurement System...
echo.
echo This will launch:
echo   🌐 Index Page (Port 8500) - System overview and navigation
echo   📊 Main Dashboard (Port 8501) - Full procurement interface
echo.
echo ⚠️ Important: 
echo   - Both browser windows will open automatically
echo   - Use the Index Page as your main entry point
echo   - Keep this window open to maintain the services
echo.

pause

echo.
echo 🔄 Launching system components...
echo.

REM Launch the system
python launch_system.py

echo.
echo 👋 System has been shut down
echo Thank you for using AI-Powered Procurement Automation!
echo.
pause
