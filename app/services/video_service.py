import os
from pathlib import Path
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional, List

from app.models import Video, Account, Publication
from app.utils import VideoUtils, SpeechUtils, VoiceUtils, ScraperUtils, PublishingUtils


class VideoService:
    DOWNLOAD_DIR = "downloads"
    PROCESSING_DIR = "processing"
    OUTPUT_DIR = "output"

    def __init__(self):
        # Create directories
        for dir_path in [self.DOWNLOAD_DIR, self.PROCESSING_DIR, self.OUTPUT_DIR]:
            Path(dir_path).mkdir(exist_ok=True)

    def download_and_process(self, db: Session, video_id: int) -> bool:
        """Download and process a video through all stages"""
        try:
            video = db.query(Video).filter(Video.id == video_id).first()
            if not video:
                return False

            # Download
            if not self._download_video(db, video):
                return False

            # Extract audio
            if not self._extract_audio(db, video):
                return False

            # Transcribe
            if not self._transcribe_audio(db, video):
                return False

            # Translate
            if not self._translate_transcript(db, video):
                return False

            # Generate content
            if not self._generate_content(db, video):
                return False

            # Generate voice-over
            if not self._generate_voice_over(db, video):
                return False

            # Generate subtitles
            if not self._generate_subtitles(db, video):
                return False

            # Render final video
            if not self._render_final_video(db, video):
                return False

            video.status = "completed"
            video.progress = 100
            db.commit()
            return True

        except Exception as e:
            print(f"Processing error: {e}")
            video.status = "failed"
            video.error_message = str(e)
            db.commit()
            return False

    def _download_video(self, db: Session, video: Video) -> bool:
        """Download video"""
        try:
            filename = f"{video.id}.mp4"
            filepath = os.path.join(self.DOWNLOAD_DIR, filename)

            if VideoUtils.download_video(video.video_url, filepath):
                video.local_path = filepath
                video.status = "downloading"
                video.progress = 20
                duration = VideoUtils.get_video_duration(filepath)
                video.duration = duration
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Download error: {e}")
            return False

    def _extract_audio(self, db: Session, video: Video) -> bool:
        """Extract audio from video"""
        try:
            filename = f"{video.id}_audio.wav"
            filepath = os.path.join(self.PROCESSING_DIR, filename)

            if VideoUtils.extract_audio(video.local_path, filepath):
                video.audio_path = filepath
                video.progress = 30
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Audio extraction error: {e}")
            return False

    def _transcribe_audio(self, db: Session, video: Video) -> bool:
        """Transcribe audio to text"""
        try:
            transcript = SpeechUtils.transcribe_audio(video.audio_path)
            if transcript:
                video.transcript = transcript
                video.progress = 40
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Transcription error: {e}")
            return False

    def _translate_transcript(self, db: Session, video: Video) -> bool:
        """Translate transcript to Vietnamese"""
        try:
            if video.transcript:
                translated = SpeechUtils.translate_to_vietnamese(video.transcript)
                video.transcript_vi = translated
                video.rewritten_text = SpeechUtils.rewrite_naturally(translated)
                video.progress = 50
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Translation error: {e}")
            return False

    def _generate_content(self, db: Session, video: Video) -> bool:
        """Generate title, caption, and hashtags"""
        try:
            if video.transcript_vi:
                video.title_vi = SpeechUtils.generate_title(video.transcript_vi)
                video.caption_vi = SpeechUtils.generate_caption(video.transcript_vi)
                video.hashtags = SpeechUtils.generate_hashtags(video.transcript_vi)
                video.progress = 60
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Content generation error: {e}")
            return False

    def _generate_voice_over(self, db: Session, video: Video) -> bool:
        """Generate Vietnamese voice-over"""
        try:
            if video.rewritten_text:
                filename = f"{video.id}_voiceover.mp3"
                filepath = os.path.join(self.PROCESSING_DIR, filename)

                if VoiceUtils.generate_voice_over(video.rewritten_text, filepath, "vi"):
                    video.voice_over_path = filepath
                    video.progress = 70
                    db.commit()
                    return True
            return False
        except Exception as e:
            print(f"Voice-over generation error: {e}")
            return False

    def _generate_subtitles(self, db: Session, video: Video) -> bool:
        """Generate subtitle file"""
        try:
            if video.transcript_vi:
                filename = f"{video.id}_subtitles.srt"
                filepath = os.path.join(self.PROCESSING_DIR, filename)

                # Create simple timestamps (assuming text is divided equally)
                text = video.transcript_vi
                words = text.split()
                chunks = [" ".join(words[i:i+10]) for i in range(0, len(words), 10)]

                timestamps = []
                for i, chunk in enumerate(chunks):
                    start = i * 5  # 5 seconds per chunk
                    end = (i + 1) * 5
                    timestamps.append((start, end, chunk))

                if VideoUtils.create_srt_from_timestamps(timestamps, filepath):
                    video.subtitle_path = filepath
                    video.progress = 75
                    db.commit()
                    return True
            return False
        except Exception as e:
            print(f"Subtitle generation error: {e}")
            return False

    def _render_final_video(self, db: Session, video: Video) -> bool:
        """Render final video with subtitles and voice-over"""
        try:
            if video.local_path and video.subtitle_path:
                # Add subtitles first
                temp_video = os.path.join(self.PROCESSING_DIR, f"{video.id}_with_subs.mp4")
                if VideoUtils.add_subtitles(video.local_path, video.subtitle_path, temp_video):
                    # Replace audio with voice-over
                    output_video = os.path.join(self.OUTPUT_DIR, f"{video.id}_final.mp4")
                    if video.voice_over_path and VideoUtils.add_audio(temp_video, video.voice_over_path, output_video):
                        video.final_video_path = output_video
                        video.progress = 90
                        db.commit()
                        return True
            return False
        except Exception as e:
            print(f"Video rendering error: {e}")
            return False


class AccountService:
    @staticmethod
    async def check_new_videos(db: Session, account_id: int) -> List[dict]:
        """Check account for new videos"""
        try:
            account = db.query(Account).filter(Account.id == account_id).first()
            if not account:
                return []

            new_videos = await ScraperUtils.check_for_new_videos(account.url)
            
            # Add to database
            added_videos = []
            for video_data in new_videos:
                existing = db.query(Video).filter(Video.video_url == video_data["url"]).first()
                if not existing:
                    video = Video(
                        account_id=account_id,
                        video_url=video_data["url"],
                        original_title=video_data.get("title", "Unknown"),
                        status="pending"
                    )
                    db.add(video)
                    added_videos.append(video_data)

            account.last_checked = datetime.utcnow()
            db.commit()
            return added_videos

        except Exception as e:
            print(f"Account check error: {e}")
            return []


class PublicationService:
    @staticmethod
    def publish_video(db: Session, video_id: int, platforms: List[str]) -> dict:
        """Publish video to specified platforms"""
        try:
            video = db.query(Video).filter(Video.id == video_id).first()
            if not video or not video.final_video_path:
                return {"success": False, "error": "Video not ready for publication"}

            results = {}
            for platform in platforms:
                publication = Publication(
                    video_id=video_id,
                    platform=platform,
                    status="publishing"
                )
                db.add(publication)

                if platform == "tiktok":
                    result = PublishingUtils.publish_to_tiktok(
                        video.final_video_path,
                        video.title_vi or "New Video",
                        video.hashtags or ""
                    )
                elif platform == "facebook":
                    result = PublishingUtils.publish_to_facebook(
                        video.final_video_path,
                        video.title_vi or "New Video",
                        video.caption_vi or ""
                    )
                elif platform == "youtube":
                    result = PublishingUtils.publish_to_youtube(
                        video.final_video_path,
                        video.title_vi or "New Video",
                        video.caption_vi or ""
                    )
                else:
                    result = {"success": False, "error": f"Unknown platform: {platform}"}

                if result["success"]:
                    publication.status = "published"
                    publication.platform_video_id = result.get("video_id")
                    publication.url = result.get("url")
                    publication.published_at = datetime.utcnow()
                else:
                    publication.status = "failed"
                    publication.error_message = result.get("error")

                results[platform] = result

            video.published_at = datetime.utcnow()
            db.commit()
            return {"success": True, "results": results}

        except Exception as e:
            print(f"Publication error: {e}")
            return {"success": False, "error": str(e)}
