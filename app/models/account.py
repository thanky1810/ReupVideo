from sqlalchemy import Column, String, Integer, DateTime, Boolean
from datetime import datetime
from .database import Base


class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True)
    platform = Column(String, default="douyin")  # douyin, tiktok, facebook, youtube
    username = Column(String)
    enabled = Column(Boolean, default=True)
    last_checked = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
