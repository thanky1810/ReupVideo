#!/bin/bash

# Douyin Video Reup Tool - Linux/Mac Startup Script

echo ""
echo "======================================================"
echo "  Douyin Video Reup Tool"
echo "======================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3 from https://www.python.org/"
    exit 1
fi

# Check if venv exists, if not create it
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install/upgrade dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

# Download Whisper model
echo ""
echo "Downloading Whisper model (first time only)..."
python -c "import whisper; whisper.load_model('base')"

# Check FFmpeg
echo ""
echo "Checking FFmpeg installation..."
if ! command -v ffmpeg &> /dev/null; then
    echo "Warning: FFmpeg not found"
    echo "Please install FFmpeg:"
    echo "  Linux: sudo apt-get install ffmpeg"
    echo "  Mac: brew install ffmpeg"
fi

# Start the application
echo ""
echo "======================================================"
echo "  Starting Application..."
echo "======================================================"
echo ""
echo "Open your browser and navigate to:"
echo "  http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
