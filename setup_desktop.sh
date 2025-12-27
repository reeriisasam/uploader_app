#!/bin/bash
# YouTube Uploader - Setup Script for Linux/Mac
# This script installs dependencies for the desktop application

echo ""
echo "===================================================="
echo "  YouTube Uploader - Desktop App Setup"
echo "===================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3 from https://www.python.org/"
    exit 1
fi

echo "[1/4] Python found: $(python3 --version)"
echo ""

echo "[2/4] Upgrading pip..."
python3 -m pip install --upgrade pip

echo ""
echo "[3/4] Installing required packages for desktop app..."
pip3 install -r requirements_desktop.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install packages"
    exit 1
fi

echo ""
echo "[4/4] Verifying installation..."
python3 -m py_compile uploader_app.py

if [ $? -ne 0 ]; then
    echo "ERROR: Syntax check failed"
    exit 1
fi

echo ""
echo "===================================================="
echo "  Setup Complete! ✓"
echo "===================================================="
echo ""
echo "Next Steps:"
echo ""
echo "1. Create YouTube API credentials:"
echo "   - Go to https://console.cloud.google.com"
echo "   - Create a new project"
echo "   - Enable YouTube Data API v3"
echo "   - Create OAuth 2.0 Client ID (Desktop app)"
echo "   - Download as JSON and rename to credentials.json"
echo "   - Place credentials.json in this folder"
echo ""
echo "2. Run the desktop app:"
echo "   python3 uploader_app.py"
echo ""
echo "For detailed setup instructions, see DESKTOP_APP_GUIDE.md"
echo ""
