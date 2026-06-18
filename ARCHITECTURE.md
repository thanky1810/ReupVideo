# Architecture & Technical Documentation

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Web Browser (UI)                         │
│          http://localhost:8000/index.html                   │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                      FastAPI Server                         │
│  (app/main.py on port 8000)                                 │
│  ├── /api/accounts       - Account management              │
│  ├── /api/videos         - Video operations                │
│  ├── /api/publications   - Publishing                      │
│  └── /api/stats          - Statistics                      │
└────────┬──────────────────────┬──────────────────┬──────────┘
         │                      │                  │
         ▼                      ▼                  ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐
│  Services Layer  │  │  Utils Layer     │  │  Models      │
│                  │  │                  │  │              │
│ VideoService     │  │ VideoUtils       │  │ Account      │
│ AccountService   │  │ SpeechUtils      │  │ Video        │
│ PublicationServ. │  │ VoiceUtils       │  │ Task         │
│                  │  │ ScraperUtils     │  │ Publication  │
│                  │  │ PublishingUtils  │  │              │
└──────────────────┘  └──────────────────┘  └──────┬───────┘
         │                      │                   │
         └──────────────────────┴───────────────────┘
                         │
                         ▼
            ┌─────────────────────────┐
            │   SQLite Database       │
            │   (app.db)              │
            └─────────────────────────┘
```

## Data Flow

### Video Processing Pipeline

```
1. Account Monitoring
   └─→ Douyin Profile → Playwright Scraper
       └─→ Get New Videos → Store in Database

2. Video Download
   └─→ Video URL → yt-dlp → MP4 File

3. Audio Extraction
   └─→ MP4 File → FFmpeg → WAV Audio

4. Transcription
   └─→ WAV Audio → Whisper AI → English Text

5. Translation
   └─→ English Text → Google Translate → Vietnamese Text

6. Content Generation
   └─→ Vietnamese Text → NLP → Title, Caption, Hashtags

7. Voice Generation
   └─→ Vietnamese Text → pyttsx3 → MP3 Voice-over

8. Subtitle Generation
   └─→ Vietnamese Text → SRT File

9. Video Composition
   └─→ MP4 + Subtitles → FFmpeg → MP4 with Subs
       └─→ + Voice-over → FFmpeg → Final MP4

10. Publishing
    └─→ Final MP4 → Platform APIs → Published
```

## Database Schema

### Accounts Table

```sql
accounts (
    id INTEGER PRIMARY KEY,
    url TEXT UNIQUE,
    platform TEXT,
    username TEXT,
    enabled BOOLEAN,
    last_checked DATETIME,
    created_at DATETIME,
    updated_at DATETIME
)
```

### Videos Table

```sql
videos (
    id INTEGER PRIMARY KEY,
    account_id INTEGER FK,
    video_url TEXT UNIQUE,
    original_title TEXT,
    local_path TEXT,
    audio_path TEXT,
    transcript TEXT,
    transcript_vi TEXT,
    rewritten_text TEXT,
    title_vi TEXT,
    caption_vi TEXT,
    hashtags TEXT,
    voice_over_path TEXT,
    subtitle_path TEXT,
    final_video_path TEXT,
    duration FLOAT,
    status TEXT,
    progress INTEGER,
    error_message TEXT,
    created_at DATETIME,
    updated_at DATETIME,
    published_at DATETIME
)
```

### Tasks Table

```sql
tasks (
    id INTEGER PRIMARY KEY,
    video_id INTEGER FK,
    task_type TEXT,
    scheduled_time DATETIME,
    completed BOOLEAN,
    completed_at DATETIME,
    result TEXT,
    error TEXT,
    created_at DATETIME,
    updated_at DATETIME
)
```

### Publications Table

```sql
publications (
    id INTEGER PRIMARY KEY,
    video_id INTEGER FK,
    platform TEXT,
    platform_video_id TEXT,
    status TEXT,
    url TEXT,
    error_message TEXT,
    created_at DATETIME,
    updated_at DATETIME,
    published_at DATETIME
)
```

## Module Description

### Models (`app/models/`)

- **database.py** - Database initialization and session management
- **account.py** - Account data model
- **video.py** - Video data model with all metadata
- **task.py** - Task scheduling model
- **publication.py** - Publication tracking model

### Services (`app/services/`)

- **video_service.py** - Orchestrates video processing pipeline
  - `download_and_process()` - Main processing flow
  - `_download_video()` - Video download
  - `_extract_audio()` - Audio extraction
  - `_transcribe_audio()` - Speech recognition
  - `_translate_transcript()` - Translation
  - `_generate_content()` - Content generation
  - `_generate_voice_over()` - Voice synthesis
  - `_generate_subtitles()` - Subtitle creation
  - `_render_final_video()` - Video composition
- **AccountService** - Account monitoring
- **PublicationService** - Social media publishing

### Utils (`app/utils/`)

- **video_utils.py** - FFmpeg operations
  - Video download, audio extraction, composition
  - Duration calculation, subtitle handling
- **speech_utils.py** - NLP operations
  - Transcription (Whisper)
  - Translation (Google API)
  - Content generation (title, caption, hashtags)
- **voice_utils.py** - Text-to-speech
  - Voice generation with pyttsx3
  - Audio manipulation (speed, volume)
  - Audio mixing
- **scraper_utils.py** - Web scraping
  - Douyin profile scraping with Playwright
  - Video detection
- **publishing_utils.py** - Social media APIs
  - TikTok, Facebook, YouTube integration

### Routes (`app/routes.py`)

RESTful API endpoints organized by resource:

- Account management
- Video operations
- Publishing
- Statistics

### Main App (`app/main.py`)

- FastAPI application setup
- Database initialization
- Route registration
- Static file serving

### Frontend (`static/index.html`)

- Responsive web interface
- Real-time status updates
- Account management UI
- Video control panel
- Publishing interface

## Processing Status Flow

```
pending
  ├─→ downloading → processing → completed
  └─→ downloading → failed → error
```

## Publication Status Flow

```
pending
  ├─→ publishing → published
  └─→ publishing → failed → error
```

## Key Technologies

### Backend

- **FastAPI 0.104** - Web framework
- **SQLAlchemy 2.0** - ORM
- **SQLite** - Database

### Video Processing

- **FFmpeg** - Video/audio manipulation
- **yt-dlp** - Video downloading
- **moviepy** - Video composition
- **pydub** - Audio processing

### AI/ML

- **Whisper** - Speech-to-text
- **OpenAI models** - Speech recognition

### Web Scraping

- **Playwright** - Browser automation

### Social Media

- **Google API** - YouTube integration
- **Facebook SDK** - Facebook integration
- **TikTok API** - TikTok integration (manual setup)

### Frontend

- **Vanilla JavaScript** - No framework
- **CSS Grid/Flexbox** - Responsive layout
- **Fetch API** - HTTP requests

## Performance Considerations

### Bottlenecks

1. **Video Processing** - Most time-consuming
   - Download: 1-5 minutes per video
   - Transcription: 1-10 minutes per hour of audio
   - Video rendering: 5-30 minutes per video

2. **Network**
   - Scraping can be slow with network delays
   - Publishing depends on platform APIs

3. **CPU**
   - Transcription is CPU-intensive
   - Voice generation uses CPU

### Optimization Tips

1. Process videos sequentially
2. Use SSD for faster I/O
3. Close unnecessary applications
4. Monitor disk space
5. Clear processing directory periodically

## Error Handling

### Graceful Failures

- Video download fails → mark as failed, allow retry
- Transcription timeout → partial transcript saved
- Translation failure → use original text
- Publishing error → retry available

### Logging

- Console output for debugging
- Status stored in database
- Error messages captured in video records

## Security Considerations

### Credentials

- Never hardcode API keys
- Use environment variables
- Store in .env file (git ignored)

### File Access

- Validate file paths
- Prevent directory traversal
- Clean up temporary files

### Database

- SQLite is file-based
- No network exposure
- Local-only access

### API

- No authentication (local only)
- CORS not needed (local frontend)
- Rate limiting not needed (single user)

## Extensibility

### Adding New Features

1. **New Processing Stage**

   ```python
   # Add to VideoService._render_final_video()
   def _new_feature(self, db: Session, video: Video) -> bool:
       # Implementation
       video.new_field = result
       db.commit()
       return True
   ```

2. **New Platform Publishing**

   ```python
   # Add to PublishingUtils
   @staticmethod
   def publish_to_new_platform(...) -> Dict:
       # Implementation
       return {"success": True, ...}
   ```

3. **New Utility Function**
   ```python
   # Add to app/utils/
   # Import in service and use
   from app.utils import NewUtils
   ```

## Testing

### Unit Tests

```bash
pytest tests/
```

### Integration Tests

```bash
# Manually test each endpoint
curl http://localhost:8000/api/stats
```

### Load Testing

```bash
# Use locust or ab tool
ab -n 100 -c 10 http://localhost:8000/health
```

## Deployment Notes

⚠️ **Not recommended for production**

This app is designed as a local desktop tool. For production:

- Add proper authentication
- Use PostgreSQL instead of SQLite
- Add Redis caching
- Deploy with Docker
- Add reverse proxy (Nginx)
- Implement rate limiting
- Add monitoring/logging service

## Future Improvements

- [ ] Multi-threaded processing
- [ ] WebSocket for real-time updates
- [ ] Video quality presets
- [ ] Batch operations
- [ ] Analytics dashboard
- [ ] Mobile app
- [ ] Cloud storage integration
- [ ] Advanced scheduling
- [ ] AI-powered recommendations
- [ ] Performance metrics

---

For more details, see individual module docstrings and comments in the code.
