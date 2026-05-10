@echo off
title WTS AI AGENT - SETUP
color 0A

echo ==========================================
echo        WTS AI AGENT - SETUP
echo ==========================================
echo.

:: Check Python
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo ❌ Python not found!
    echo Install from https://www.python.org/downloads/
    pause
    exit
)

echo ✅ Python detected
echo.

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing dependencies...
pip install selenium pandas webdriver-manager flask requests

IF %ERRORLEVEL% NEQ 0 (
    echo ❌ Installation failed. Try running as admin.
    pause
    exit
)

echo.
echo ✅ Setup Completed Successfully!
echo.

echo 👉 Next step:
echo Just double-click run.bat to start the bot
echo.

pause