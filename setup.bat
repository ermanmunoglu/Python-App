@echo off
REM Setup script for Web Search Engine App

echo.
echo ======================================
echo   Web Search Engine - Setup
echo ======================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python found!
echo.

REM Install requirements
echo Installing required packages...
echo.
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to install packages
    pause
    exit /b 1
)

echo.
echo ======================================
echo   Setup Complete!
echo ======================================
echo.
echo You can now run the app by typing:
echo   python search_app.py
echo.
pause
