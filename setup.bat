@echo off
REM Quick setup script for Windows
REM Pharmaceutical Innovation AI Agent System

echo ========================================
echo Pharmaceutical Innovation AI Setup
echo ========================================
echo.

REM Check Python
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)
echo.

REM Install dependencies
echo Installing dependencies...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

REM Create .env file
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
    echo.
    echo IMPORTANT: Edit .env and add your OpenAI API key!
    echo.
) else (
    echo .env file already exists
)

REM Create directories
if not exist reports mkdir reports
if not exist mock_data mkdir mock_data
if not exist agents mkdir agents

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo 1. Edit .env file and add your OpenAI API key
echo 2. Run: python verify_setup.py
echo 3. Start using: python main.py
echo.
echo Press any key to verify setup...
pause > nul

python verify_setup.py

echo.
echo Press any key to exit...
pause > nul
