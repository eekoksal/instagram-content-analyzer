"""Instagram Graph API Integration"""
import requests
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from config import (
    INSTAGRAM_ACCESS_TOKEN,
    INSTAGRAM_BUSINESS_ACCOUNT_ID,
    INSTAGRAM_GRAPH_API_URL,
    API_RATE_LIMIT,
    API_RATE_WINDOW,
)

logger = logging.getLogger(__name__)


class InstagramAPI:
    """Instagram Graph API client"""

    def __init__(self, access_token: str = None, business_account_id: str = None):
        self.access_token = access_token or INSTAGRAM_ACCESS_TOKEN
        self.business_account_id = business_account_id or INSTAGRAM_BUSINESS_ACCOUNT_ID
        self.base_url = INSTAGRAM_GRAPH_API_URL
        self.headers = {"Authorization": f"Bearer {self.access_token}"}
        self.rate_limit_remaining = API_RATE_LIMIT
        self.rate_limit_reset = datetime.now()

    def _make_request(self, endpoint: str, params: Dict = None) -> Optional[Dict]:
        """Make API request with error handling"""
        try:
            url = f"{self.base_url}{endpoint}"
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API Request Error: {e}")
            return None

    def get_user_info(self) -> Optional[Dict]:
        """Get current user information"""
        endpoint = f"/{self.business_account_id}"
        params = {
            "fields": "id,username,name,biography,website,profile_picture_url,followers_count,follows_count"
        }
        return self._make_request(endpoint, params)

    def get_media_list(self, limit: int = 25) -> Optional[List[Dict]]:
        """Get user's media list"""
        endpoint = f"/{self.business_account_id}/media"
        params = {
            "fields": "id,caption,media_type,media_url,permalink,timestamp,like_count,comments_count,ig_id",
            "limit": limit,
        }
        result = self._make_request(endpoint, params)
        return result.get("data") if result else None

    def get_media_insights(self, media_id: str) -> Optional[Dict]:
        """Get insights for a specific media"""
        endpoint = f"/{media_id}/insights"
        params = {
            "metric": "engagement,impressions,reach,saved,shares,video_views,video_play_actions"
        }
        result = self._make_request(endpoint, params)
        return result.get("data") if result else None

    def get_comments(self, media_id: str, limit: int = 100) -> Optional[List[Dict]]:
        """Get comments for a specific media"""
        endpoint = f"/{media_id}/comments"
        params = {
            "fields": "id,text,timestamp,like_count,from,hidden",
            "limit": limit,
        }
        result = self._make_request(endpoint, params)
        return result.get("data") if result else None

    def get_all_content_data(self) -> Optional[Dict[str, Any]]:
        """Get comprehensive content data"""
        try:
            user_info = self.get_user_info()
            if not user_info:
                logger.error("Could not fetch user info")
                return None

            media_list = self.get_media_list(limit=100)
            if not media_list:
                logger.error("Could not fetch media list")
                return None

            # Fetch detailed insights and comments for each media
            enriched_media = []
            for media in media_list:
                media_id = media.get("id")
                insights = self.get_media_insights(media_id)
                comments = self.get_comments(media_id)

                enriched_media.append(
                    {
                        "media": media,
                        "insights": insights,
                        "comments": comments,
                    }
                )

            return {
                "user_info": user_info,
                "media_list": enriched_media,
                "fetch_timestamp": datetime.now().isoformat(),
            }

        except Exception as e:
            logger.error(f"Error fetching content data: {e}")
            return None
