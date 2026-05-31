"""Data processing and analysis module"""
import logging
from typing import Dict, List, Any
from datetime import datetime
from collections import Counter
import re
import pandas as pd
from instagram_api import InstagramAPI

logger = logging.getLogger(__name__)


class DataProcessor:
    """Process and analyze Instagram content data"""

    def __init__(self, api_client: InstagramAPI = None):
        self.api = api_client or InstagramAPI()
        self.raw_data = None
        self.processed_data = None

    def fetch_and_process(self) -> Dict[str, Any]:
        """Fetch data from API and process it"""
        logger.info("Fetching data from Instagram API...")
        self.raw_data = self.api.get_all_content_data()

        if not self.raw_data:
            logger.error("Failed to fetch data")
            return None

        logger.info("Processing data...")
        self.processed_data = self._process_raw_data(self.raw_data)
        return self.processed_data

    def _process_raw_data(self, raw_data: Dict) -> Dict[str, Any]:
        """Process raw API data"""
        media_list = raw_data.get("media_list", [])

        analysis = {
            "user_profile": self._analyze_user_profile(raw_data.get("user_info")),
            "content_overview": self._analyze_content_overview(media_list),
            "engagement_metrics": self._analyze_engagement(media_list),
            "content_types": self._analyze_content_types(media_list),
            "hashtag_analysis": self._analyze_hashtags(media_list),
            "caption_analysis": self._analyze_captions(media_list),
            "posting_timing": self._analyze_posting_timing(media_list),
            "top_performing_content": self._get_top_performing_content(media_list),
            "content_hooks": self._analyze_content_hooks(media_list),
            "trend_analysis": self._analyze_trends(media_list),
        }

        return analysis

    def _analyze_user_profile(self, user_info: Dict) -> Dict:
        """Analyze user profile information"""
        return {
            "username": user_info.get("username"),
            "name": user_info.get("name"),
            "biography": user_info.get("biography"),
            "website": user_info.get("website"),
            "followers": user_info.get("followers_count", 0),
            "follows": user_info.get("follows_count", 0),
            "follower_ratio": user_info.get("followers_count", 0) / max(user_info.get("follows_count", 1), 1),
        }

    def _analyze_content_overview(self, media_list: List[Dict]) -> Dict:
        """Analyze overall content overview"""
        total_posts = len(media_list)
        total_likes = sum(m.get("media", {}).get("like_count", 0) for m in media_list)
        total_comments = sum(m.get("media", {}).get("comments_count", 0) for m in media_list)

        return {
            "total_posts": total_posts,
            "total_likes": total_likes,
            "total_comments": total_comments,
            "avg_likes_per_post": total_likes / max(total_posts, 1),
            "avg_comments_per_post": total_comments / max(total_posts, 1),
            "total_engagement": total_likes + total_comments,
        }

    def _analyze_engagement(self, media_list: List[Dict]) -> Dict:
        """Analyze engagement metrics"""
        engagement_rates = []

        for media_data in media_list:
            media = media_data.get("media", {})
            likes = media.get("like_count", 0)
            comments = media.get("comments_count", 0)
            engagement = likes + comments
            engagement_rates.append(engagement)

        if not engagement_rates:
            return {"avg_engagement": 0, "max_engagement": 0, "min_engagement": 0}

        return {
            "avg_engagement": sum(engagement_rates) / len(engagement_rates),
            "max_engagement": max(engagement_rates),
            "min_engagement": min(engagement_rates),
            "engagement_std_dev": self._calculate_std_dev(engagement_rates),
        }

    def _analyze_content_types(self, media_list: List[Dict]) -> Dict:
        """Analyze content type distribution"""
        content_types = Counter(
            m.get("media", {}).get("media_type") for m in media_list
        )

        total = len(media_list)
        type_analysis = {}

        for content_type, count in content_types.items():
            type_media = [
                m for m in media_list
                if m.get("media", {}).get("media_type") == content_type
            ]
            avg_engagement = sum(
                m.get("media", {}).get("like_count", 0) +
                m.get("media", {}).get("comments_count", 0)
                for m in type_media
            ) / max(len(type_media), 1)

            type_analysis[content_type] = {
                "count": count,
                "percentage": (count / total) * 100,
                "avg_engagement": avg_engagement,
            }

        return type_analysis

    def _analyze_hashtags(self, media_list: List[Dict]) -> Dict:
        """Analyze hashtag usage"""
        hashtags = []

        for media_data in media_list:
            caption = media_data.get("media", {}).get("caption", "")
            found_hashtags = re.findall(r"#(\w+)", caption)
            hashtags.extend(found_hashtags)

        hashtag_counter = Counter(hashtags)

        return {
            "total_unique_hashtags": len(hashtag_counter),
            "total_hashtag_uses": len(hashtags),
            "avg_hashtags_per_post": len(hashtags) / max(len(media_list), 1),
            "top_hashtags": dict(hashtag_counter.most_common(10)),
            "hashtag_frequency": dict(hashtag_counter),
        }

    def _analyze_captions(self, media_list: List[Dict]) -> Dict:
        """Analyze caption patterns"""
        captions = [
            m.get("media", {}).get("caption", "")
            for m in media_list
            if m.get("media", {}).get("caption")
        ]

        avg_caption_length = sum(len(c) for c in captions) / max(len(captions), 1)
        avg_words = sum(len(c.split()) for c in captions) / max(len(captions), 1)

        # Detect common words (excluding common stop words)
        stop_words = {
            "ve", "bir", "için", "bu", "var", "ile", "da", "de", "mi",
            "the", "a", "and", "or", "is", "to", "in", "of", "for", "with"
        }
        all_words = []
        for caption in captions:
            words = caption.lower().split()
            all_words.extend([w for w in words if w not in stop_words and len(w) > 3])

        word_freq = Counter(all_words)

        return {
            "total_captions": len(captions),
            "avg_caption_length": avg_caption_length,
            "avg_words_per_caption": avg_words,
            "captions_with_emojis": sum(1 for c in captions if any(ord(ch) > 127 for ch in c)),
            "common_words": dict(word_freq.most_common(10)),
        }

    def _analyze_posting_timing(self, media_list: List[Dict]) -> Dict:
        """Analyze posting times and frequency"""
        timestamps = [
            datetime.fromisoformat(m.get("media", {}).get("timestamp", "").replace("Z", "+00:00"))
            for m in media_list
            if m.get("media", {}).get("timestamp")
        ]

        if not timestamps:
            return {}

        hours = [t.hour for t in timestamps]
        days = [t.strftime("%A") for t in timestamps]
        month_days = [t.day for t in timestamps]

        return {
            "most_active_hours": dict(Counter(hours).most_common(5)),
            "most_active_days": dict(Counter(days).most_common(3)),
            "total_days_span": (max(timestamps) - min(timestamps)).days,
            "avg_posts_per_day": len(timestamps) / max((max(timestamps) - min(timestamps)).days, 1),
        }

    def _get_top_performing_content(self, media_list: List[Dict], top_n: int = 5) -> List[Dict]:
        """Get top performing content"""
        ranked_media = sorted(
            media_list,
            key=lambda m: m.get("media", {}).get("like_count", 0)
            + m.get("media", {}).get("comments_count", 0),
            reverse=True,
        )

        top_content = []
        for media_data in ranked_media[:top_n]:
            media = media_data.get("media", {})
            top_content.append(
                {
                    "id": media.get("id"),
                    "type": media.get("media_type"),
                    "caption": media.get("caption", "No caption")[:100],
                    "likes": media.get("like_count", 0),
                    "comments": media.get("comments_count", 0),
                    "total_engagement": media.get("like_count", 0)
                    + media.get("comments_count", 0),
                    "timestamp": media.get("timestamp"),
                    "permalink": media.get("permalink"),
                }
            )

        return top_content

    def _analyze_content_hooks(self, media_list: List[Dict]) -> Dict:
        """Analyze content hooks (first lines/opening statements)"""
        hooks = []

        for media_data in media_list:
            caption = media_data.get("media", {}).get("caption", "")
            if caption:
                # Get first line as hook
                first_line = caption.split("\n")[0][:100]
                engagement = (
                    media_data.get("media", {}).get("like_count", 0)
                    + media_data.get("media", {}).get("comments_count", 0)
                )
                hooks.append({"hook": first_line, "engagement": engagement})

        # Sort by engagement
        hooks.sort(key=lambda x: x["engagement"], reverse=True)

        return {
            "total_hooks_analyzed": len(hooks),
            "top_engaging_hooks": hooks[:5],
            "avg_hook_engagement": sum(h["engagement"] for h in hooks) / max(len(hooks), 1),
        }

    def _analyze_trends(self, media_list: List[Dict]) -> Dict:
        """Analyze content trends over time"""
        if not media_list:
            return {}

        # Group by week and analyze trends
        engagement_by_date = {}

        for media_data in media_list:
            timestamp = media_data.get("media", {}).get("timestamp")
            if timestamp:
                date = datetime.fromisoformat(timestamp.replace("Z", "+00:00")).date()
                engagement = (
                    media_data.get("media", {}).get("like_count", 0)
                    + media_data.get("media", {}).get("comments_count", 0)
                )
                if date not in engagement_by_date:
                    engagement_by_date[date] = []
                engagement_by_date[date].append(engagement)

        # Calculate average engagement per date
        avg_engagement_by_date = {
            str(date): sum(engagements) / len(engagements)
            for date, engagements in engagement_by_date.items()
        }

        return {
            "engagement_trend": avg_engagement_by_date,
            "trend_direction": "increasing"
            if list(avg_engagement_by_date.values())[-1]
            > list(avg_engagement_by_date.values())[0]
            else "decreasing",
        }

    @staticmethod
    def _calculate_std_dev(values: List[float]) -> float:
        """Calculate standard deviation"""
        if len(values) < 2:
            return 0
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / len(values)
        return variance ** 0.5
