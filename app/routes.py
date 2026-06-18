from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.models import get_db, Account, Video, Publication, Task
from app.services import AccountService, VideoService, PublicationService
from datetime import datetime, timedelta

router = APIRouter()


# Account endpoints
@router.post("/accounts")
def create_account(url: str, platform: str = "douyin", db: Session = Depends(get_db)):
    """Add a new account to monitor"""
    existing = db.query(Account).filter(Account.url == url).first()
    if existing:
        raise HTTPException(status_code=400, detail="Account already exists")

    account = Account(
        url=url,
        platform=platform,
        username=url.split("/")[-1][:50]
    )
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


@router.get("/accounts")
def list_accounts(db: Session = Depends(get_db)):
    """Get all monitored accounts"""
    return db.query(Account).all()


@router.delete("/accounts/{account_id}")
def delete_account(account_id: int, db: Session = Depends(get_db)):
    """Delete an account"""
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    db.delete(account)
    db.commit()
    return {"message": "Account deleted"}


@router.post("/accounts/{account_id}/check")
async def check_account(account_id: int, db: Session = Depends(get_db)):
    """Check account for new videos"""
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    new_videos = await AccountService.check_new_videos(db, account_id)
    return {
        "account_id": account_id,
        "new_videos_count": len(new_videos),
        "videos": new_videos
    }


# Video endpoints
@router.get("/videos")
def list_videos(status: Optional[str] = None, account_id: Optional[int] = None, db: Session = Depends(get_db)):
    """Get all videos with optional filtering"""
    query = db.query(Video)

    if account_id:
        query = query.filter(Video.account_id == account_id)

    if status:
        query = query.filter(Video.status == status)

    return query.all()


@router.get("/videos/{video_id}")
def get_video(video_id: int, db: Session = Depends(get_db)):
    """Get video details"""
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    return video


@router.post("/videos/{video_id}/process")
def process_video(video_id: int, db: Session = Depends(get_db)):
    """Start processing a video"""
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    if video.status not in ["pending", "failed"]:
        raise HTTPException(status_code=400, detail="Video already processing or completed")

    service = VideoService()
    success = service.download_and_process(db, video_id)

    return {
        "success": success,
        "video_id": video_id,
        "status": video.status
    }


@router.get("/videos/{video_id}/status")
def get_video_status(video_id: int, db: Session = Depends(get_db)):
    """Get video processing status"""
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    return {
        "id": video.id,
        "status": video.status,
        "progress": video.progress,
        "error": video.error_message,
        "has_final_video": bool(video.final_video_path),
        "transcript": video.transcript_vi,
        "title": video.title_vi,
        "hashtags": video.hashtags
    }


@router.delete("/videos/{video_id}")
def delete_video(video_id: int, db: Session = Depends(get_db)):
    """Delete a video"""
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    db.delete(video)
    db.commit()
    return {"message": "Video deleted"}


# Publication endpoints
@router.post("/videos/{video_id}/publish")
def publish_video(video_id: int, platforms: List[str], db: Session = Depends(get_db)):
    """Publish video to specified platforms"""
    result = PublicationService.publish_video(db, video_id, platforms)
    return result


@router.get("/publications")
def list_publications(video_id: Optional[int] = None, db: Session = Depends(get_db)):
    """Get all publications"""
    query = db.query(Publication)

    if video_id:
        query = query.filter(Publication.video_id == video_id)

    return query.all()


@router.post("/videos/{video_id}/schedule-publish")
def schedule_publish(video_id: int, platforms: List[str], publish_at: str, db: Session = Depends(get_db)):
    """Schedule video for publishing"""
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    try:
        scheduled_time = datetime.fromisoformat(publish_at)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid datetime format. Use ISO format: 2024-01-01T12:00:00")

    # Create scheduled task
    for platform in platforms:
        task = Task(
            video_id=video_id,
            task_type="scheduled_publish",
            scheduled_time=scheduled_time,
            result=f"Scheduled for {platform}"
        )
        db.add(task)

    db.commit()
    return {"message": "Publication scheduled", "platforms": platforms, "scheduled_time": scheduled_time}


# Statistics endpoints
@router.get("/stats")
def get_statistics(db: Session = Depends(get_db)):
    """Get application statistics"""
    total_videos = db.query(Video).count()
    completed_videos = db.query(Video).filter(Video.status == "completed").count()
    failed_videos = db.query(Video).filter(Video.status == "failed").count()
    processing_videos = db.query(Video).filter(Video.status.in_(["downloading", "processing"])).count()
    pending_videos = db.query(Video).filter(Video.status == "pending").count()

    published_count = db.query(Publication).filter(Publication.status == "published").count()
    total_accounts = db.query(Account).count()

    return {
        "total_videos": total_videos,
        "completed_videos": completed_videos,
        "failed_videos": failed_videos,
        "processing_videos": processing_videos,
        "pending_videos": pending_videos,
        "published_count": published_count,
        "total_accounts": total_accounts
    }
