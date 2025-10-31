@echo off
echo Setting up Security Lab Environment...

REM Check Python installation
python --version > nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed!
    exit /b 1
)

REM Create virtual environment
python -m venv venv
call venv\Scripts\activate

REM Upgrade pip
python -m pip install --upgrade pip

REM Install requirements
pip install -r requirements.txt

REM Create necessary directories
mkdir templates 2>nul
mkdir static 2>nul
mkdir database 2>nul
mkdir backups 2>nul
mkdir logs 2>nul

REM Initialize database
python init_db.py

echo Setup completed successfully!
echo To start the lab, run: python run.py
pause