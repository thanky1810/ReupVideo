@echo off
REM Douyin Video Reup Tool - Windows Startup Script

echo.
echo ======================================================
echo.  Douyin Video Reup Tool
echo ======================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

REM Check if venv exists, if not create it
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

REM Download Whisper model
echo.
echo Downloading Whisper model (first time only)...
python -c "import whisper; whisper.load_model('base')"

REM Check FFmpeg
echo.
echo Checking FFmpeg installation...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo Warning: FFmpeg not found
    echo Please install FFmpeg from https://ffmpeg.org/download.html
    echo You can use: choco install ffmpeg
    echo Or use: winget install FFmpeg
    pause
)

REM Start the application
echo.
echo ======================================================
echo.  Starting Application...
echo ======================================================
echo.
echo Open your browser and navigate to:
echo   http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
