import os
import subprocess
from pathlib import Path


class VideoUtils:
    @staticmethod
    def download_video(url: str, output_path: str) -> bool:
        """Download video from URL using yt-dlp"""
        try:
            cmd = [
                "yt-dlp",
                "-f", "best",
                "-o", output_path,
                url
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Download error: {e}")
            return False

    @staticmethod
    def extract_audio(video_path: str, audio_path: str) -> bool:
        """Extract audio from video using FFmpeg"""
        try:
            cmd = [
                "ffmpeg",
                "-i", video_path,
                "-q:a", "9",
                "-n",
                audio_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Audio extraction error: {e}")
            return False

    @staticmethod
    def get_video_duration(video_path: str) -> float:
        """Get video duration in seconds"""
        try:
            cmd = [
                "ffprobe",
                "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1:nokey=1",
                video_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True)
            return float(result.stdout.strip())
        except Exception as e:
            print(f"Duration error: {e}")
            return 0.0

    @staticmethod
    def add_subtitles(video_path: str, subtitle_path: str, output_path: str) -> bool:
        """Add subtitles to video"""
        try:
            cmd = [
                "ffmpeg",
                "-i", video_path,
                "-vf", f"subtitles={subtitle_path}",
                "-c:a", "aac",
                "-y",
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Subtitle error: {e}")
            return False

    @staticmethod
    def add_audio(video_path: str, audio_path: str, output_path: str) -> bool:
        """Replace audio in video with new audio"""
        try:
            cmd = [
                "ffmpeg",
                "-i", video_path,
                "-i", audio_path,
                "-c:v", "copy",
                "-c:a", "aac",
                "-map", "0:v:0",
                "-map", "1:a:0",
                "-y",
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Audio addition error: {e}")
            return False

    @staticmethod
    def create_srt_from_timestamps(timestamps: list, output_path: str) -> bool:
        """Create SRT subtitle file from timestamps"""
        try:
            srt_content = ""
            for i, (start, end, text) in enumerate(timestamps, 1):
                srt_content += f"{i}\n"
                srt_content += f"{VideoUtils._format_timestamp(start)} --> {VideoUtils._format_timestamp(end)}\n"
                srt_content += f"{text}\n\n"
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(srt_content)
            return True
        except Exception as e:
            print(f"SRT creation error: {e}")
            return False

    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """Format seconds to SRT timestamp HH:MM:SS,mmm"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
