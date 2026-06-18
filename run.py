#!/usr/bin/env python3
"""
Douyin Video Reup Tool - Startup Script
"""

import os
import sys
import subprocess
from pathlib import Path

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed")
    except Exception as e:
        print(f"❌ Failed to install dependencies: {e}")
        sys.exit(1)

def check_ffmpeg():
    """Check if FFmpeg is installed"""
    print("🎬 Checking FFmpeg installation...")
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        print("✅ FFmpeg found")
    except:
        print("⚠️  FFmpeg not found. Please install FFmpeg:")
        print("   Windows: Download from https://ffmpeg.org/download.html")
        print("   Or: choco install ffmpeg")
        print("   Or: winget install FFmpeg")

def start_app():
    """Start the FastAPI application"""
    print("\n🚀 Starting application...")
    print("📍 Open your browser at: http://localhost:8000")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        os.chdir(Path(__file__).parent)
        subprocess.run([sys.executable, "-m", "uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"])
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")
    except Exception as e:
        print(f"❌ Error starting app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("=" * 60)
    print("🎬 Douyin Video Reup Tool")
    print("=" * 60)
    
    # Check if requirements.txt exists
    if not Path("requirements.txt").exists():
        print("❌ requirements.txt not found")
        sys.exit(1)
    
    install_dependencies()
    check_ffmpeg()
    start_app()
