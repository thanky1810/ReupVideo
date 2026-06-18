from playwright.async_api import async_playwright
from typing import List, Optional, Dict
import asyncio
import time


class ScraperUtils:
    @staticmethod
    async def get_douyin_videos(profile_url: str, max_videos: int = 10) -> List[Dict]:
        """Scrape recent videos from Douyin profile"""
        videos = []
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch()
                context = await browser.new_context(
                    user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                )
                page = await context.new_page()
                
                await page.goto(profile_url, wait_until="networkidle", timeout=30000)
                await asyncio.sleep(3)  # Wait for content to load
                
                # Scroll to load more videos
                for _ in range(3):
                    await page.evaluate("window.scrollBy(0, window.innerHeight)")
                    await asyncio.sleep(2)
                
                # Get video elements
                video_elements = await page.query_selector_all("a[href*='/video/']")
                
                for element in video_elements[:max_videos]:
                    try:
                        href = await element.get_attribute("href")
                        if href:
                            video_id = href.split("/")[-1]
                            videos.append({
                                "url": f"https://www.douyin.com{href}",
                                "video_id": video_id,
                                "platform": "douyin"
                            })
                    except:
                        continue
                
                await browser.close()
        except Exception as e:
            print(f"Douyin scraping error: {e}")
        
        return videos

    @staticmethod
    def get_video_urls_from_account(account_url: str) -> List[str]:
        """Get video URLs from account (wrapper for async call)"""
        try:
            videos = asyncio.run(ScraperUtils.get_douyin_videos(account_url))
            return [v["url"] for v in videos]
        except Exception as e:
            print(f"Error getting video URLs: {e}")
            return []

    @staticmethod
    async def check_for_new_videos(account_url: str, last_known_video_id: Optional[str] = None) -> List[Dict]:
        """Check for new videos since last check"""
        try:
            videos = await ScraperUtils.get_douyin_videos(account_url, max_videos=20)
            
            # If we have a last known ID, only return videos after it
            if last_known_video_id:
                new_videos = []
                for video in videos:
                    if video["video_id"] == last_known_video_id:
                        break
                    new_videos.append(video)
                return new_videos
            
            return videos
        except Exception as e:
            print(f"Error checking for new videos: {e}")
            return []
