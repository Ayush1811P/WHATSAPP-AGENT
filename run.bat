@echo off
title WTS AI AGENT - RUNNER
color 0B

cd /d "%~dp0"

echo ==========================================
echo        STARTING WHATSAPP BOT
echo ==========================================
echo.

:: =========================
:: CONNECTING SYSTEM
:: =========================
echo [1/4] Connecting to Python...
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo ❌ Python not found! Run setup.bat first.
    pause
    exit
)

echo [2/4] Connecting required modules...
python -c "import selenium, pandas, webdriver_manager" >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo ❌ Missing dependencies! Run setup.bat first.
    pause
    exit
)

echo [3/4] Connecting bot configuration...
IF NOT EXIST "templates.json" (
    echo ❌ templates.json not found!
    pause
    exit
)

echo [4/4] Connecting WhatsApp services...
echo.

echo 🚀 Launching bot...
echo (You will be asked to select your data file inside the app)
echo.

:: =========================
:: RUN MAIN SCRIPT
:: =========================
python -u main.py

echo.
echo ==========================================
echo        BOT STOPPED
echo ==========================================
pause