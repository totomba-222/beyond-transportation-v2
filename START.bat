@echo off
REM Beyond Transportation - Simple Launcher
REM Owner: Hatem | Company: Beyond Transportation

title Beyond Transportation | Owner: Hatem

echo Starting Beyond Transportation...
python SimpleApp.py

if errorlevel 1 (
    echo Error! Make sure Python is installed.
    pause
)
