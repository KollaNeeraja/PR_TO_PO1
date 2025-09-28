@echo off
echo =====================================================
echo  AI-Powered Procurement Automation System
echo  Web Dashboard Launcher (Windows)
echo =====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ and add it to your PATH
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Install requirements if needed
echo 📦 Installing/checking requirements...
pip install -r requirements_frontend.txt --quiet

REM Launch the frontend
echo 🚀 Starting the web dashboard...
echo 📱 Your browser will open automatically
echo 🛑 Press Ctrl+C to stop the server
echo.
python launch_frontend.py

pause
