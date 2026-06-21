@echo off
REM Beyond Transportation - Application Launcher
REM Owner: Hatem
REM Company: Beyond Transportation

title Beyond Transportation - Management System

echo.
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                                                                      ║
echo ║        BEYOND TRANSPORTATION - MANAGEMENT SYSTEM                    ║
echo ║        Owner: Hatem                                                 ║
echo ║        Company: Beyond Transportation                               ║
echo ║                                                                      ║
echo ║        Launching application...                                     ║
echo ║                                                                      ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8+ from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo ✅ Python detected
echo.
echo Installing required libraries...
pip install PyQt5 pandas sqlite3 -q >nul 2>&1

echo.
echo ✅ All dependencies ready
echo.
echo 🚀 Starting Beyond Transportation Application...
echo.

REM Launch the application
python run_app.py

if errorlevel 1 (
    echo.
    echo ❌ Application encountered an error
    pause
    exit /b 1
)
