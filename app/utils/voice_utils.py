import subprocess
import os
from typing import Optional


class VoiceUtils:
    @staticmethod
    def generate_voice_over(text: str, output_path: str, language: str = "vi") -> bool:
        """Generate voice-over using text-to-speech (using pyttsx3 or free TTS)"""
        try:
            # Try using pyttsx3 first
            import pyttsx3
            
            engine = pyttsx3.init()
            engine.setProperty('rate', 150)
            
            # Try to set Vietnamese voice if available
            voices = engine.getProperty('voices')
            for voice in voices:
                if language in voice.languages or language.upper() in str(voice.id):
                    engine.setProperty('voice', voice.id)
                    break
            
            engine.save_to_file(text, output_path)
            engine.runAndWait()
            
            return os.path.exists(output_path)
        except ImportError:
            # Fallback to simple silence if pyttsx3 not available
            print("pyttsx3 not available, generating placeholder audio")
            return VoiceUtils._create_silent_audio(output_path, duration=10)
        except Exception as e:
            print(f"Voice generation error: {e}")
            return False

    @staticmethod
    def _create_silent_audio(output_path: str, duration: int = 10) -> bool:
        """Create a silent audio file as fallback"""
        try:
            cmd = [
                "ffmpeg",
                "-f", "lavfi",
                "-i", f"anullsrc=r=44100:cl=mono",
                "-t", str(duration),
                "-q:a", "9",
                "-acodec", "libmp3lame",
                "-y",
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Silent audio generation error: {e}")
            return False

    @staticmethod
    def adjust_audio_speed(audio_path: str, speed: float, output_path: str) -> bool:
        """Adjust audio playback speed"""
        try:
            # Speed is a multiplier (1.0 = normal, 1.5 = 50% faster)
            tempo = speed
            
            cmd = [
                "ffmpeg",
                "-i", audio_path,
                "-filter:a", f"atempo={tempo}",
                "-y",
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Audio speed adjustment error: {e}")
            return False

    @staticmethod
    def adjust_audio_volume(audio_path: str, volume: float, output_path: str) -> bool:
        """Adjust audio volume"""
        try:
            # Volume is a multiplier (1.0 = normal, 0.5 = 50%, 2.0 = 200%)
            cmd = [
                "ffmpeg",
                "-i", audio_path,
                "-filter:a", f"volume={volume}",
                "-y",
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Audio volume adjustment error: {e}")
            return False

    @staticmethod
    def mix_audio_tracks(original_audio: str, voice_over: str, output_path: str, 
                        original_volume: float = 0.3, voiceover_volume: float = 1.0) -> bool:
        """Mix original audio with voice-over"""
        try:
            cmd = [
                "ffmpeg",
                "-i", original_audio,
                "-i", voice_over,
                "-filter_complex", 
                f"[0:a]volume={original_volume}[a0];[1:a]volume={voiceover_volume}[a1];[a0][a1]amix=inputs=2:duration=first",
                "-c:a", "aac",
                "-y",
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except Exception as e:
            print(f"Audio mixing error: {e}")
            return False
