# 🚀 Quick Start Guide

## First Time Setup (5 minutes)

### Step 1: Install Prerequisites

**Windows:**

```bash
# Install FFmpeg (required)
choco install ffmpeg
# or
winget install FFmpeg
```

**Linux:**

```bash
sudo apt-get install ffmpeg
```

**Mac:**

```bash
brew install ffmpeg
```

### Step 2: Install Python Dependencies

**Windows:**

```bash
# Double-click run.bat
# or from command prompt:
python run.py
```

**Linux/Mac:**

```bash
bash run.sh
```

This will:

- Create a virtual environment
- Install all dependencies
- Download the Whisper AI model
- Start the application

## First Run Checklist

- [ ] FFmpeg installed and working
- [ ] Python 3.8+ installed
- [ ] Dependencies installed
- [ ] Browser opens to http://localhost:8000
- [ ] Can see the dashboard

## 5-Minute Workflow

1. **Add Account** (1 min)
   - Paste Douyin profile URL in the "Account Management" section
   - Click "Add Account"

2. **Check Videos** (30 sec)
   - Click the "Check" button
   - New videos appear in the list

3. **Process Video** (2 min)
   - Click "Process" on a video
   - Watch the progress bar
   - Status changes to "completed"

4. **Publish** (1 min)
   - Select video in the list
   - Go to "Publishing" tab
   - Choose platforms
   - Click "Publish Now"

## Common Issues

**"FFmpeg not found"**

```bash
# Install FFmpeg:
# Windows: choco install ffmpeg
# Linux: sudo apt-get install ffmpeg
# Mac: brew install ffmpeg
```

**"Port 8000 already in use"**

```bash
# Use different port:
python -m uvicorn app.main:app --port 8001
```

**"Database locked"**

```bash
# Close all instances and restart
# Or delete app.db and restart (data will reset)
del app.db
```

**"Whisper model download fails"**

```bash
python -c "import whisper; whisper.load_model('base')"
```

## System Requirements

- **Minimum**: 4GB RAM, 5GB free disk space
- **Recommended**: 8GB+ RAM, 20GB free disk space
- **Processor**: Intel i5 or equivalent
- **Windows 10+, macOS 10.14+, or Ubuntu 18.04+**

## File Locations

- **Videos**: `downloads/` (original videos)
- **Processing**: `processing/` (temporary files)
- **Output**: `output/` (final videos)
- **Database**: `app.db` (SQLite database)

## Next Steps

1. Read the full [README.md](README.md)
2. Configure social media credentials
3. Set up scheduling
4. Enable auto-publishing
5. Monitor dashboard

## Support

- Check console for error messages
- Review [README.md](README.md) troubleshooting section
- Ensure all dependencies are installed
- Check internet connection

## Security Notes

⚠️ **Important:**

- Never commit credentials to version control
- Use environment variables for sensitive data
- Keep social media API keys secure
- Review terms of service for all platforms

## Legal Notice

✅ Respect copyright and terms of service  
✅ Only re-publish content you have rights to  
✅ Follow platform community guidelines  
✅ Don't abuse automation features

---

**Happy video processing! 🎬✨**
