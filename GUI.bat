@echo off
title Google Profile Manager - GUI
color 0B

echo.
echo  ========================================
echo   🚀 Google Profile Manager - GUI
echo  ========================================
echo.
echo  🖥️ Launching GUI Interface...
echo  📱 Window will appear shortly...
echo.

REM Change to script directory
cd /d "%~dp0"

REM Run GUI
python run_gui.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo ❌ An error occurred!
    echo 💡 Make sure Python and requirements are installed
    echo.
    pause
)

echo.
echo 👋 Thank you for using Google Profile Manager!
timeout /t 3 /nobreak >nul
