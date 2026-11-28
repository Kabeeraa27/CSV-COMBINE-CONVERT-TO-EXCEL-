@echo off
REM CSV Converter Pro - Windows Launcher
REM No installation needed on subsequent runs - runs completely offline

cls
echo.
echo ====================================
echo   CSV Converter Pro - Launcher
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [OK] Python found!
echo.

REM First run: Install packages
if not exist "packages_installed.txt" (
    echo [*] First time setup - installing required packages...
    echo [*] This may take 30 seconds...
    pip install -q -r requirements.txt
    
    if errorlevel 1 (
        echo ERROR: Failed to install packages
        pause
        exit /b 1
    )
    
    echo [OK] Installation complete!
    echo. > packages_installed.txt
    echo.
)

echo [*] Launching CSV Converter Pro...
echo.

REM Run the app
python app.py

pause
