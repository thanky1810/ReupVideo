from sqlalchemy import Column, String, Integer, DateTime, Boolean, Text, Float, ForeignKey
from datetime import datetime
from .database import Base


class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    video_url = Column(String, unique=True, index=True)
    original_title = Column(String)
    local_path = Column(String, nullable=True)
    
    # Extracted content
    audio_path = Column(String, nullable=True)
    transcript = Column(Text, nullable=True)
    transcript_vi = Column(Text, nullable=True)
    rewritten_text = Column(Text, nullable=True)
    
    # Generated content
    title_vi = Column(String, nullable=True)
    caption_vi = Column(Text, nullable=True)
    hashtags = Column(String, nullable=True)
    voice_over_path = Column(String, nullable=True)
    subtitle_path = Column(String, nullable=True)
    
    # Final output
    final_video_path = Column(String, nullable=True)
    duration = Column(Float, nullable=True)
    
    # Status tracking
    status = Column(String, default="pending")  # pending, downloading, processing, completed, failed
    progress = Column(Integer, default=0)  # 0-100
    error_message = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    published_at = Column(DateTime, nullable=True)
