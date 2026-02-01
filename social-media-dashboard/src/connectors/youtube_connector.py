"""YouTube connector using YouTube Data API v3."""

from urllib.parse import urlencode

from aws_lambda_powertools import Logger

from src.common.models import SocialMediaPost, SourcePlatform

from .base_connector import BaseConnector

logger = Logger()

BASE_URL = "https://www.googleapis.com/youtube/v3"


class YouTubeConnector(BaseConnector):
    """Connector for YouTube Data API v3.

    Searches for videos matching keywords and fetches their statistics.

    API docs: https://developers.google.com/youtube/v3/docs
    """

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.YOUTUBE

    def _validate_credentials(self) -> None:
        self._require_credential("api_key")

    def fetch_recent_posts(self, max_results: int = 50) -> list[SocialMediaPost]:
        query = self._build_search_query()
        if not query:
            logger.info("No search keywords configured for YouTube, skipping")
            return []

        # YouTube API max_results capped at 50
        max_results = min(max_results, 50)
        api_key = self.credentials["api_key"]

        # Step 1: Search for videos
        search_params = {
            "part": "snippet",
            "q": query,
            "type": "video",
            "maxResults": max_results,
            "order": "date",
            "key": api_key,
        }

        url = f"{BASE_URL}/search?{urlencode(search_params)}"
        search_response = self._make_request(url)

        video_ids = []
        snippets = {}
        for item in search_response.get("items", []):
            vid = item.get("id", {}).get("videoId", "")
            if vid:
                video_ids.append(vid)
                snippets[vid] = item.get("snippet", {})

        if not video_ids:
            return []

        # Step 2: Get video statistics
        stats_params = {
            "part": "statistics",
            "id": ",".join(video_ids),
            "key": api_key,
        }

        stats_url = f"{BASE_URL}/videos?{urlencode(stats_params)}"
        stats_response = self._make_request(stats_url)

        stats_map = {}
        for item in stats_response.get("items", []):
            stats_map[item["id"]] = item.get("statistics", {})

        # Step 3: Build posts
        posts = []
        for vid in video_ids:
            try:
                snippet = snippets.get(vid, {})
                stats = stats_map.get(vid, {})

                title = snippet.get("title", "")
                description = snippet.get("description", "")
                content = f"{title}. {description}"[:2000]

                hashtags = self._extract_hashtags(content)

                post = SocialMediaPost(
                    post_id=f"YT-{vid}",
                    platform=SourcePlatform.YOUTUBE,
                    content=content,
                    author=snippet.get("channelTitle", ""),
                    language="unknown",
                    timestamp=self._parse_iso_timestamp(snippet.get("publishedAt", "")),
                    product_line=self._detect_product_line(content, hashtags),
                    hashtags=hashtags,
                    engagement_count=(
                        int(stats.get("viewCount", 0))
                        + int(stats.get("likeCount", 0))
                        + int(stats.get("commentCount", 0))
                    ),
                    url=f"https://www.youtube.com/watch?v={vid}",
                )
                posts.append(post)
            except Exception as e:
                logger.warning("Failed to parse YouTube video", extra={"video_id": vid, "error": str(e)})
                continue

        logger.info("Fetched YouTube videos", extra={"count": len(posts)})
        return posts
