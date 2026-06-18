import whisper
import requests
from typing import Optional, List, Tuple
import os


class SpeechUtils:
    model = None

    @classmethod
    def load_whisper_model(cls):
        """Load Whisper model"""
        if cls.model is None:
            cls.model = whisper.load_model("base")
        return cls.model

    @staticmethod
    def transcribe_audio(audio_path: str) -> Optional[str]:
        """Transcribe audio using Whisper"""
        try:
            model = SpeechUtils.load_whisper_model()
            result = model.transcribe(audio_path, language="en", verbose=False)
            return result.get("text", "")
        except Exception as e:
            print(f"Transcription error: {e}")
            return None

    @staticmethod
    def translate_to_vietnamese(text: str) -> str:
        """Translate text to Vietnamese using free translation API"""
        try:
            # Using Google Translate (free tier)
            url = "https://translate.googleapis.com/translate_a/single"
            params = {
                'client': 'gtx',
                'sl': 'en',
                'tl': 'vi',
                'dt': 't',
                'q': text
            }
            
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                return response.json()[0][0][0]
            return text
        except Exception as e:
            print(f"Translation error: {e}")
            return text

    @staticmethod
    def rewrite_naturally(text: str) -> str:
        """Rewrite text naturally (simple rule-based approach)"""
        try:
            # Simple rewriting rules for Vietnamese
            replacements = {
                "  ": " ",  # Remove extra spaces
                "Điều này là": "Đây là",
                "Nó là": "Là",
            }
            
            result = text
            for old, new in replacements.items():
                result = result.replace(old, new)
            
            return result.strip()
        except Exception as e:
            print(f"Rewrite error: {e}")
            return text

    @staticmethod
    def generate_title(text: str, platform: str = "general") -> str:
        """Generate title from transcript"""
        try:
            # Extract first meaningful sentence or create from key words
            sentences = text.split(". ")
            if sentences:
                title = sentences[0][:80]  # First 80 chars
                if len(title) < 10:
                    words = text.split()[:5]
                    title = " ".join(words)
                return title.strip()
            return "New Video"
        except Exception as e:
            print(f"Title generation error: {e}")
            return "New Video"

    @staticmethod
    def generate_caption(text: str) -> str:
        """Generate caption from transcript"""
        try:
            # Take first 300 characters of translated text
            caption = text[:300]
            if len(text) > 300:
                caption += "..."
            return caption
        except Exception as e:
            print(f"Caption generation error: {e}")
            return ""

    @staticmethod
    def generate_hashtags(text: str, count: int = 10) -> str:
        """Generate hashtags from text"""
        try:
            # Extract nouns and create hashtags (simple rule-based)
            common_vi_stop_words = {
                "là", "và", "của", "trong", "được", "có", "để", "từ",
                "với", "một", "các", "cái", "những", "về", "lại", "này"
            }
            
            words = text.lower().split()
            hashtags = []
            
            for word in words:
                # Clean word
                word = "".join(c for c in word if c.isalnum())
                
                if word and len(word) > 3 and word not in common_vi_stop_words:
                    hashtags.append(f"#{word}")
                    if len(hashtags) >= count:
                        break
            
            return " ".join(hashtags)
        except Exception as e:
            print(f"Hashtag generation error: {e}")
            return "#video #content"
