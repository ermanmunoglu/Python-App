@echo off
cd /d "%~dp0"
python search_app.py
if errorlevel 1 (
    echo.
    echo ERROR: Failed to run the app!
    echo Make sure you have installed: pip install duckduckgo-search
    echo.
    pause
)
