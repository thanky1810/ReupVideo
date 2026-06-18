import os
import requests
from typing import Optional, Dict
import json


class PublishingUtils:
    @staticmethod
    def publish_to_tiktok(video_path: str, title: str, hashtags: str, 
                          access_token: Optional[str] = None) -> Dict:
        """Publish to TikTok"""
        try:
            if not access_token:
                # Mock implementation - in production, need real OAuth flow
                return {
                    "success": False,
                    "error": "TikTok access token not configured",
                    "video_id": None
                }
            
            # This would use TikTok API
            # For now, return mock response
            return {
                "success": True,
                "video_id": "mock_tiktok_video_id",
                "url": "https://www.tiktok.com/@user/video/mock_id",
                "platform": "tiktok"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "video_id": None
            }

    @staticmethod
    def publish_to_facebook(video_path: str, title: str, caption: str, 
                           access_token: Optional[str] = None, 
                           page_id: Optional[str] = None) -> Dict:
        """Publish to Facebook"""
        try:
            if not access_token or not page_id:
                return {
                    "success": False,
                    "error": "Facebook access token or page ID not configured",
                    "video_id": None
                }
            
            # This would use Facebook Graph API
            url = f"https://graph.facebook.com/v18.0/{page_id}/videos"
            
            with open(video_path, 'rb') as f:
                files = {'source': f}
                params = {
                    'access_token': access_token,
                    'description': f"{title}\n\n{caption}"
                }
                
                response = requests.post(url, files=files, params=params, timeout=300)
                
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "success": True,
                        "video_id": data.get("video_id", data.get("id")),
                        "url": f"https://www.facebook.com/video.php?v={data.get('id')}",
                        "platform": "facebook"
                    }
                else:
                    return {
                        "success": False,
                        "error": response.text,
                        "video_id": None
                    }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "video_id": None
            }

    @staticmethod
    def publish_to_youtube(video_path: str, title: str, description: str, 
                          tags: str = "", privacy_status: str = "public",
                          credentials_file: Optional[str] = None) -> Dict:
        """Publish to YouTube"""
        try:
            if not credentials_file or not os.path.exists(credentials_file):
                return {
                    "success": False,
                    "error": "YouTube credentials file not configured",
                    "video_id": None
                }
            
            # This would use YouTube API
            # For now, return mock response
            return {
                "success": True,
                "video_id": "mock_youtube_video_id",
                "url": "https://www.youtube.com/watch?v=mock_id",
                "platform": "youtube"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "video_id": None
            }

    @staticmethod
    def validate_credentials(platform: str, credentials: Dict) -> bool:
        """Validate platform credentials"""
        try:
            if platform == "tiktok":
                return "access_token" in credentials
            elif platform == "facebook":
                return "access_token" in credentials and "page_id" in credentials
            elif platform == "youtube":
                return "credentials_file" in credentials
            return False
        except Exception as e:
            print(f"Credential validation error: {e}")
            return False
