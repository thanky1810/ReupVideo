# Testing & Validation Guide

## Pre-Flight Checklist

Before using the application with real videos, verify everything works:

### ✅ Installation

```bash
# Verify Python
python --version  # Should be 3.8+

# Verify virtual environment active
# (venv) prompt should show

# Verify dependencies
pip list | grep fastapi
pip list | grep sqlalchemy
pip list | grep whisper
```

### ✅ FFmpeg

```bash
# Verify FFmpeg installed
ffmpeg -version
ffprobe -version
```

### ✅ Database

```bash
# Start app once to initialize database
python run.py
# Check app.db exists
ls app.db  # Unix
dir app.db  # Windows
# Stop with Ctrl+C
```

### ✅ API Health

```bash
# In separate terminal, with app running
curl http://localhost:8000/health
# Should return: {"status":"ok"}

curl http://localhost:8000/api/stats
# Should return statistics JSON
```

## Manual Testing Workflow

### Test 1: Add Account

```bash
curl -X POST "http://localhost:8000/api/accounts?url=https://www.douyin.com/@test_user&platform=douyin"
# Should return account object with id
```

### Test 2: List Accounts

```bash
curl http://localhost:8000/api/accounts
# Should return array of accounts
```

### Test 3: Check Account (Async)

```bash
curl -X POST "http://localhost:8000/api/accounts/1/check"
# Should return new videos found
```

### Test 4: List Videos

```bash
curl http://localhost:8000/api/videos
# Should return array of videos
```

### Test 5: Get Video Status

```bash
curl http://localhost:8000/api/videos/1/status
# Should return video details and progress
```

### Test 6: Process Video

```bash
curl -X POST "http://localhost:8000/api/videos/1/process"
# Should start processing
# Monitor progress with status endpoint
```

## UI Testing

### Dashboard

- [ ] Load page: http://localhost:8000
- [ ] See all statistics
- [ ] See placeholder data

### Account Management

- [ ] Add valid Douyin URL
- [ ] Add invalid URL (should error)
- [ ] List shows added accounts
- [ ] Check account button works
- [ ] Delete account works

### Video Management

- [ ] Process video starts
- [ ] Progress bar updates
- [ ] Status changes to processing
- [ ] Can see video details
- [ ] Delete video works

### Publishing

- [ ] Select video
- [ ] Choose platforms
- [ ] Can publish (will show mock result)

## Mock Testing (No Real Processing)

To test without downloading/processing real videos:

1. **Add Mock Data**

   ```python
   # Run this in Python shell with app running
   from app.models import SessionLocal, Video, Account
   db = SessionLocal()

   account = Account(url="https://douyin.com/@test", platform="douyin", username="test")
   db.add(account)
   db.commit()

   video = Video(
       account_id=account.id,
       video_url="https://douyin.com/video/123",
       original_title="Test Video",
       status="completed",
       progress=100,
       title_vi="Video Tiếng Việt",
       transcript_vi="Đây là bản dịch tiếng Việt",
       final_video_path="output/test.mp4"
   )
   db.add(video)
   db.commit()
   ```

2. **Observe in UI**
   - Statistics should update
   - Video appears in list
   - Can publish

## Performance Testing

### Load Test (Local)

```bash
# Install locust
pip install locust

# Create locustfile.py with:
from locust import HttpUser, task, between

class ApiUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def get_stats(self):
        self.client.get("/api/stats")

    @task
    def get_videos(self):
        self.client.get("/api/videos")

# Run: locust -f locustfile.py --host=http://localhost:8000
```

### Memory Usage

```bash
# Monitor with system tools
# Windows Task Manager: Processes tab
# Linux: top, htop
# Mac: Activity Monitor

# Check process
tasklist | findstr python  # Windows
ps aux | grep python  # Linux
```

## Database Testing

### Verify Database Integrity

```bash
# Install sqlite3 client
# Windows: Download from https://www.sqlite.org/
# Linux: apt-get install sqlite3
# Mac: brew install sqlite

# Connect to database
sqlite3 app.db

# Check tables
.tables

# Query tables
SELECT COUNT(*) FROM accounts;
SELECT COUNT(*) FROM videos;
SELECT * FROM videos LIMIT 1;

# Exit
.exit
```

### Reset Database

```bash
# Delete database file
rm app.db  # Unix
del app.db  # Windows

# Restart app - will recreate
python run.py
```

## Error Scenario Testing

### Scenario 1: Invalid Account URL

- Add malformed URL
- Click check - should show error
- URL should be in failed state

### Scenario 2: Network Error

- Disconnect internet
- Try to check account
- Should show network error

### Scenario 3: Storage Full

- Fill disk to 99%
- Try to download video
- Should show storage error

### Scenario 4: Port Already In Use

```bash
# Try to start on same port twice
python run.py  # First instance
# In another terminal:
python run.py  # Second instance should fail

# Use different port:
python -m uvicorn app.main:app --port 8001
```

### Scenario 5: Database Corruption

```bash
# Corrupt database file
# Rename app.db to app.db.bak
# Restart - will create new database
```

## Functionality Testing Matrix

| Feature          | Status | Test Date | Notes |
| ---------------- | ------ | --------- | ----- |
| Add Account      | ⬜     |           |       |
| List Accounts    | ⬜     |           |       |
| Delete Account   | ⬜     |           |       |
| Check Account    | ⬜     |           |       |
| Add Video        | ⬜     |           |       |
| List Videos      | ⬜     |           |       |
| Get Video Status | ⬜     |           |       |
| Process Video    | ⬜     |           |       |
| Delete Video     | ⬜     |           |       |
| Publish Video    | ⬜     |           |       |
| Schedule Publish | ⬜     |           |       |
| Get Stats        | ⬜     |           |       |

- ✅ = Passed
- ❌ = Failed
- ⬜ = Not tested

## Browser Compatibility

Test on these browsers:

- [ ] Chrome (Latest)
- [ ] Firefox (Latest)
- [ ] Edge (Latest)
- [ ] Safari (Latest)

## Mobile Testing

Test responsive design:

- [ ] Desktop (1920x1080)
- [ ] Tablet (768x1024)
- [ ] Mobile (375x667)

## Accessibility Testing

- [ ] All buttons have hover states
- [ ] Colors meet contrast requirements
- [ ] Keyboard navigation works
- [ ] Form labels are associated

## Stress Testing

### Single Video Processing

- Time to download: \_\_\_ seconds
- Time to transcribe: \_\_\_ seconds
- Time to translate: \_\_\_ seconds
- Time to generate: \_\_\_ seconds
- Time to render: \_\_\_ seconds
- **Total time**: \_\_\_ seconds

### Batch Operations

- Process 5 videos sequentially
- Monitor memory usage
- Monitor disk usage
- Check for leaks

## Documentation Testing

- [ ] README.md follows actual code
- [ ] API endpoints work as documented
- [ ] Installation steps are accurate
- [ ] Troubleshooting resolves issues
- [ ] Examples are correct

## Regression Testing

After updates, verify:

- [ ] Existing accounts still work
- [ ] Existing videos still process
- [ ] Database migration successful
- [ ] No data loss

## Production Readiness Checklist

- [ ] All unit tests pass
- [ ] All integration tests pass
- [ ] Error handling complete
- [ ] Performance acceptable
- [ ] Documentation complete
- [ ] Security reviewed
- [ ] Code reviewed
- [ ] Database optimized
- [ ] Logging configured
- [ ] Monitoring enabled

## Known Limitations

1. **Sequential Processing** - Only one video at a time
2. **No Resume** - Interrupted processing must restart
3. **Limited Translation** - Free API may have errors
4. **Mock Publishing** - Real APIs need configuration
5. **SQLite Concurrency** - Single connection
6. **Local Only** - No remote access

## Test Results Template

```markdown
## Test Run: [DATE] [VERSION]

### Environment

- OS: Windows 10 / Linux / Mac
- Python: 3.8 / 3.9 / 3.10 / 3.11
- Chrome Version: \_\_\_
- FFmpeg Version: \_\_\_

### Results

- Account Management: ✅/❌
- Video Processing: ✅/❌
- Publishing: ✅/❌
- UI: ✅/❌
- Performance: ✅/❌

### Issues Found

1. [Issue description]
2. [Issue description]

### Notes

- [Any observations]
- [Performance metrics]
- [Suggestions]
```

---

**Always test before production use!**
