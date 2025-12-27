@echo off
REM YouTube Uploader - Setup Script for Windows
REM This script installs dependencies for the desktop application

echo.
echo ====================================================
echo  YouTube Uploader - Desktop App Setup
echo ====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/4] Python found. Upgrading pip...
python -m pip install --upgrade pip

echo.
echo [2/4] Installing required packages for desktop app...
pip install -r requirements_desktop.txt

if errorlevel 1 (
    echo ERROR: Failed to install packages
    pause
    exit /b 1
)

echo.
echo [3/4] Verifying installation...
python -m py_compile uploader_app.py
if errorlevel 1 (
    echo ERROR: Syntax check failed
    pause
    exit /b 1
)

echo.
echo [4/4] Setup complete!
echo.
echo ====================================================
echo  Next Steps:
echo ====================================================
echo.
echo 1. Create YouTube API credentials:
echo    - Go to https://console.cloud.google.com
echo    - Create a new project
echo    - Enable YouTube Data API v3
echo    - Create OAuth 2.0 Client ID (Desktop app)
echo    - Download as JSON and rename to credentials.json
echo    - Place credentials.json in this folder
echo.
echo 2. Run the desktop app:
echo    python uploader_app.py
echo.
echo For detailed setup instructions, see DESKTOP_APP_GUIDE.md
echo.
pause
