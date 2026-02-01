"""TikTok connector using TikTok Research API."""

import json
from datetime import datetime, timedelta

from aws_lambda_powertools import Logger

from src.common.models import SocialMediaPost, SourcePlatform

from .base_connector import BaseConnector

logger = Logger()

BASE_URL = "https://open.tiktokapis.com/v2"


class TikTokConnector(BaseConnector):
    """Connector for TikTok Research API.

    Uses the Video Query endpoint to search for videos by keyword.

    API docs: https://developers.tiktok.com/doc/research-api-specs-query-videos
    """

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.TIKTOK

    def _validate_credentials(self) -> None:
        self._require_credential("access_token")

    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        query = self._build_search_query()
        if not query:
            logger.info("No search keywords configured for TikTok, skipping")
            return []

        max_results = min(max_results, 100)
        now = datetime.utcnow()
        start_date = (now - timedelta(days=1)).strftime("%Y%m%d")
        end_date = now.strftime("%Y%m%d")

        # Build keyword conditions from search keywords
        keyword_conditions = [{"keyword": kw, "field_name": "keyword"} for kw in self.search_keywords]

        request_body = json.dumps({
            "query": {
                "or": keyword_conditions,
            },
            "max_count": max_results,
            "start_date": start_date,
            "end_date": end_date,
        }).encode()

        url = f"{BASE_URL}/research/video/query/?fields=id,video_description,create_time,username,share_url,like_count,comment_count,share_count,view_count"
        headers = {
            "Authorization": f"Bearer {self.credentials['access_token']}",
            "Content-Type": "application/json",
        }

        response = self._make_request(url, headers=headers, method="POST", data=request_body)

        posts = []
        for video in response.get("data", {}).get("videos", []):
            try:
                content = video.get("video_description", "")
                if not content:
                    continue

                hashtags = self._extract_hashtags(content)
                create_time = video.get("create_time", 0)

                post = SocialMediaPost(
                    post_id=f"TT-{video.get('id', '')}",
                    platform=SourcePlatform.TIKTOK,
                    content=content[:5000],
                    author=f"@{video.get('username', '')}",
                    language="unknown",
                    timestamp=datetime.utcfromtimestamp(create_time) if create_time else datetime.utcnow(),
                    product_line=self._detect_product_line(content, hashtags),
                    hashtags=hashtags,
                    engagement_count=(
                        video.get("like_count", 0)
                        + video.get("comment_count", 0)
                        + video.get("share_count", 0)
                    ),
                    url=video.get("share_url", ""),
                )
                posts.append(post)
            except Exception as e:
                logger.warning("Failed to parse TikTok video", extra={"error": str(e)})
                continue

        logger.info("Fetched TikTok videos", extra={"count": len(posts)})
        return posts
