@echo off
REM CSV Converter Pro - Setup Verification Script
REM Checks if everything is installed and ready to go

cls
echo.
echo ========================================
echo  CSV Converter Pro - System Check
echo ========================================
echo.

REM Check Python
echo [1/3] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo     ❌ Python NOT found!
    echo     Install Python from: https://www.python.org
    echo     Make sure to check "Add Python to PATH"
    pause
    exit /b 1
) else (
    for /f "tokens=*" %%i in ('python --version') do set PYTHONVER=%%i
    echo     ✅ %PYTHONVER% found
)

echo.

REM Check pandas
echo [2/3] Checking pandas package...
python -c "import pandas" >nul 2>&1
if errorlevel 1 (
    echo     ⚠️  pandas not installed (will install on first run)
) else (
    python -c "import pandas; print('    ✅ pandas ' + pandas.__version__)"
)

echo.

REM Check openpyxl
echo [3/3] Checking openpyxl package...
python -c "import openpyxl" >nul 2>&1
if errorlevel 1 (
    echo     ⚠️  openpyxl not installed (will install on first run)
) else (
    python -c "import openpyxl; print('    ✅ openpyxl ' + openpyxl.__version__)"
)

echo.
echo ========================================
echo  Status: Ready to Launch!
echo ========================================
echo.
echo Launching app...
echo.

python app.py

pause
