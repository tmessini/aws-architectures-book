"""Instagram connector using Meta Graph API."""

from urllib.parse import urlencode

from aws_lambda_powertools import Logger

from src.common.models import SocialMediaPost, SourcePlatform

from .base_connector import BaseConnector

logger = Logger()

GRAPH_API_VERSION = "v18.0"
BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"


class InstagramConnector(BaseConnector):
    """Connector for Instagram via Meta Graph API.

    Fetches media from an Instagram Business Account.

    API docs: https://developers.facebook.com/docs/instagram-api/reference/ig-user/media
    """

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.INSTAGRAM

    def _validate_credentials(self) -> None:
        self._require_credential("access_token")
        self._require_credential("user_id")

    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        user_id = self.credentials["user_id"]
        max_results = min(max_results, 100)

        params = {
            "fields": "id,caption,timestamp,username,permalink,like_count,comments_count",
            "limit": max_results,
            "access_token": self.credentials["access_token"],
        }

        url = f"{BASE_URL}/{user_id}/media?{urlencode(params)}"
        response = self._make_request(url)

        posts = []
        for item in response.get("data", []):
            try:
                content = item.get("caption", "")
                if not content:
                    continue

                hashtags = self._extract_hashtags(content)

                post = SocialMediaPost(
                    post_id=f"IG-{item['id']}",
                    platform=SourcePlatform.INSTAGRAM,
                    content=content,
                    author=f"@{item.get('username', '')}",
                    language="unknown",
                    timestamp=self._parse_iso_timestamp(item.get("timestamp", "")),
                    product_line=self._detect_product_line(content, hashtags),
                    hashtags=hashtags,
                    engagement_count=item.get("like_count", 0) + item.get("comments_count", 0),
                    url=item.get("permalink", ""),
                )
                posts.append(post)
            except Exception as e:
                logger.warning("Failed to parse Instagram post", extra={"post_id": item.get("id"), "error": str(e)})
                continue

        logger.info("Fetched Instagram posts", extra={"count": len(posts)})
        return posts
