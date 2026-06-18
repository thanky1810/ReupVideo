# 🎬 Douyin Video Reup Tool

A lightweight desktop application for automatically downloading, processing, and publishing Douyin videos to TikTok, Facebook, and YouTube.

## Features

✅ **Account Monitoring** - Add Douyin profile URLs to monitor  
✅ **Video Detection** - Automatically detect new videos  
✅ **Video Download** - Download videos from Douyin  
✅ **Speech Extraction** - Extract audio from videos  
✅ **Transcription** - Convert speech to text using Whisper  
✅ **Translation** - Translate transcripts to Vietnamese  
✅ **Content Rewriting** - Naturally rewrite Vietnamese text  
✅ **Voice-Over Generation** - Generate Vietnamese voice-over  
✅ **Subtitle Generation** - Create subtitle files  
✅ **Video Rendering** - Render final video with subtitles and voice-over  
✅ **Content Generation** - Generate titles, captions, and hashtags  
✅ **Schedule Publishing** - Schedule video publications  
✅ **Multi-Platform Publishing** - Publish to TikTok, Facebook, YouTube  
✅ **Status Tracking** - Track all processing progress

## Prerequisites

### System Requirements

- Windows (or Linux/Mac with minor modifications)
- Python 3.8+
- FFmpeg (required for video processing)
- At least 4GB RAM
- Internet connection

### Installing FFmpeg

**Windows:**

```bash
# Using Chocolatey
choco install ffmpeg

# Or using Windows Package Manager
winget install FFmpeg

# Or download from: https://ffmpeg.org/download.html
```

**Linux:**

```bash
sudo apt-get install ffmpeg
```

**Mac:**

```bash
brew install ffmpeg
```

## Installation

1. **Clone or download the project:**

```bash
cd d:\Work\ReupVideo2
```

2. **Create a virtual environment (recommended):**

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Download Whisper model (first run only):**

```bash
python -c "import whisper; whisper.load_model('base')"
```

## Quick Start

### Method 1: Using the startup script (Recommended)

```bash
python run.py
```

### Method 2: Direct startup

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open your browser to: **http://localhost:8000**

## Usage

### 1. Add a Douyin Account

- Go to the "Account Management" section
- Paste your Douyin profile URL (e.g., https://www.douyin.com/@username)
- Click "Add Account"

### 2. Check for New Videos

- Click the "Check" button next to an account
- Or click "Check All Accounts" to check all at once
- New videos will appear in the Videos section

### 3. Process a Video

- Select a video from the list
- Click the "Process" button
- The application will:
  - Download the video
  - Extract audio
  - Transcribe to English
  - Translate to Vietnamese
  - Generate titles, captions, hashtags
  - Create Vietnamese voice-over
  - Generate subtitles
  - Render the final video

### 4. Publish Videos

- Select a video that's marked as "completed"
- Go to the "Publishing" tab
- Choose platforms (TikTok, Facebook, YouTube)
- Optionally schedule publishing
- Click "Publish Now"

## Project Structure

```
ReupVideo2/
├── app/
│   ├── models/              # Database models
│   │   ├── database.py      # Database setup
│   │   ├── account.py       # Account model
│   │   ├── video.py         # Video model
│   │   ├── task.py          # Task model
│   │   └── publication.py   # Publication model
│   ├── services/            # Business logic
│   │   └── video_service.py # Video processing service
│   ├── utils/               # Utility functions
│   │   ├── video_utils.py   # FFmpeg operations
│   │   ├── speech_utils.py  # Transcription & translation
│   │   ├── voice_utils.py   # Text-to-speech
│   │   ├── scraper_utils.py # Web scraping
│   │   └── publishing_utils.py # Social media publishing
│   ├── routes.py            # API endpoints
│   └── main.py              # FastAPI application
├── static/
│   └── index.html           # Web interface
├── downloads/               # Downloaded videos
├── processing/              # Temporary processing files
├── output/                  # Final rendered videos
├── app.db                   # SQLite database
├── requirements.txt         # Python dependencies
└── run.py                   # Startup script
```

## API Endpoints

### Accounts

- `POST /api/accounts` - Add account
- `GET /api/accounts` - List accounts
- `DELETE /api/accounts/{id}` - Delete account
- `POST /api/accounts/{id}/check` - Check for new videos

### Videos

- `GET /api/videos` - List videos
- `GET /api/videos/{id}` - Get video details
- `GET /api/videos/{id}/status` - Get processing status
- `POST /api/videos/{id}/process` - Start processing
- `DELETE /api/videos/{id}` - Delete video

### Publishing

- `POST /api/videos/{id}/publish` - Publish video
- `GET /api/publications` - List publications
- `POST /api/videos/{id}/schedule-publish` - Schedule publication

### Statistics

- `GET /api/stats` - Get app statistics

## Configuration

### API Credentials

To enable publishing to social media platforms, configure credentials in the Settings tab:

**For TikTok:**

```json
{
  "tiktok": {
    "access_token": "your_access_token"
  }
}
```

**For Facebook:**

```json
{
  "facebook": {
    "access_token": "your_access_token",
    "page_id": "your_page_id"
  }
}
```

**For YouTube:**

```json
{
  "youtube": {
    "credentials_file": "path/to/credentials.json"
  }
}
```

## File Organization

### Directories Created Automatically

- **downloads/** - Downloaded original videos
- **processing/** - Temporary files during processing
- **output/** - Final rendered videos
- **app.db** - SQLite database file

## Troubleshooting

### FFmpeg not found

- Install FFmpeg (see prerequisites)
- Add FFmpeg to system PATH

### Whisper model fails to download

```bash
python -c "import whisper; whisper.load_model('base')"
```

### Database locked error

- Close any other instances of the application
- Delete `app.db` and restart (will reset all data)

### Playwright browser issues

```bash
playwright install
```

### Port 8000 already in use

```bash
# Use a different port
python -m uvicorn app.main:app --host 0.0.0.0 --port 8001
```

## Performance Tips

1. **Process videos sequentially** - Don't start too many at once
2. **Close other applications** - Free up system resources
3. **Use SSD** - Faster file I/O for video processing
4. **Check available disk space** - Videos require significant space
5. **Disable browser extensions** - For faster scraping

## Limitations

- **Free tier restrictions** - Social media APIs require authentication
- **Douyin protection** - Some profiles may be protected
- **Translation accuracy** - Free translation API may vary
- **Voice-over quality** - Depends on available TTS engines
- **Rate limiting** - Social media platforms have upload limits

## Development Notes

### Adding New Features

1. Add database model in `app/models/`
2. Create service logic in `app/services/`
3. Add utility functions in `app/utils/`
4. Add API endpoints in `app/routes.py`
5. Update UI in `static/index.html`

### Running Tests

```bash
pytest
```

### Code Style

```bash
black app/
```

## Legal Notice

This tool is for personal use only. Respect copyright laws and terms of service of all platforms.

- Ensure you have the right to download and re-publish content
- Respect Douyin, TikTok, Facebook, and YouTube terms of service
- Don't use for commercial purposes without proper licensing

## License

This project is provided as-is for personal, educational use.

## Support

For issues or questions:

1. Check the troubleshooting section
2. Review logs in the console
3. Check the GitHub issues (if applicable)

## Future Enhancements

- [ ] Multi-threaded video processing
- [ ] Batch scheduling
- [ ] Advanced content recommendations
- [ ] Analytics dashboard
- [ ] Mobile app integration
- [ ] Direct authentication with social platforms
- [ ] AI-powered content optimization
- [ ] Video quality presets
- [ ] Automatic retry on failure
- [ ] Email notifications

## Credits

Built with:

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **Whisper** - Speech recognition
- **FFmpeg** - Video processing
- **Playwright** - Web scraping
- **OpenAI** - Speech-to-text models

---

**Happy video re-uploading! 🎬✨**
# ReupVideo
