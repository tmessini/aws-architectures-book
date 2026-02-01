"""Facebook connector using Meta Graph API."""

from urllib.parse import urlencode

from aws_lambda_powertools import Logger

from src.common.models import SocialMediaPost, SourcePlatform

from .base_connector import BaseConnector

logger = Logger()

GRAPH_API_VERSION = "v18.0"
BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"


class FacebookConnector(BaseConnector):
    """Connector for Facebook via Meta Graph API.

    Fetches posts from a Facebook Page using a Page Access Token.

    API docs: https://developers.facebook.com/docs/graph-api/reference/page/feed
    """

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.FACEBOOK

    def _validate_credentials(self) -> None:
        self._require_credential("access_token")
        self._require_credential("page_id")

    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        page_id = self.credentials["page_id"]
        max_results = min(max_results, 100)

        params = {
            "fields": "id,message,created_time,from,permalink_url,reactions.summary(true),comments.summary(true),shares",
            "limit": max_results,
            "access_token": self.credentials["access_token"],
        }

        url = f"{BASE_URL}/{page_id}/posts?{urlencode(params)}"
        response = self._make_request(url)

        posts = []
        for item in response.get("data", []):
            try:
                content = item.get("message", "")
                if not content:
                    continue

                hashtags = self._extract_hashtags(content)
                reactions = item.get("reactions", {}).get("summary", {}).get("total_count", 0)
                comments = item.get("comments", {}).get("summary", {}).get("total_count", 0)
                shares = item.get("shares", {}).get("count", 0)

                post = SocialMediaPost(
                    post_id=f"FB-{item['id']}",
                    platform=SourcePlatform.FACEBOOK,
                    content=content,
                    author=item.get("from", {}).get("name", ""),
                    language="unknown",
                    timestamp=self._parse_iso_timestamp(item.get("created_time", "")),
                    product_line=self._detect_product_line(content, hashtags),
                    hashtags=hashtags,
                    engagement_count=reactions + comments + shares,
                    url=item.get("permalink_url", ""),
                )
                posts.append(post)
            except Exception as e:
                logger.warning("Failed to parse Facebook post", extra={"post_id": item.get("id"), "error": str(e)})
                continue

        logger.info("Fetched Facebook posts", extra={"count": len(posts)})
        return posts
