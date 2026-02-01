"""LinkedIn connector using LinkedIn API v2."""

from datetime import datetime
from urllib.parse import urlencode

from aws_lambda_powertools import Logger

from src.common.models import SocialMediaPost, SourcePlatform

from .base_connector import BaseConnector

logger = Logger()

BASE_URL = "https://api.linkedin.com/v2"


class LinkedInConnector(BaseConnector):
    """Connector for LinkedIn API v2.

    Fetches UGC posts from a LinkedIn organization page.

    API docs: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/ugc-post-api
    """

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.LINKEDIN

    def _validate_credentials(self) -> None:
        self._require_credential("access_token")
        self._require_credential("organization_id")

    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        org_id = self.credentials["organization_id"]
        max_results = min(max_results, 100)

        params = {
            "q": "authors",
            "authors": f"List(urn%3Ali%3Aorganization%3A{org_id})",
            "count": max_results,
            "sortBy": "LAST_MODIFIED",
        }

        url = f"{BASE_URL}/ugcPosts?{urlencode(params, safe='%')}"
        headers = {
            "Authorization": f"Bearer {self.credentials['access_token']}",
            "X-Restli-Protocol-Version": "2.0.0",
        }

        response = self._make_request(url, headers=headers)

        posts = []
        for item in response.get("elements", []):
            try:
                # Extract text from UGC share content
                specific_content = item.get("specificContent", {})
                share_content = specific_content.get("com.linkedin.ugc.ShareContent", {})
                commentary = share_content.get("shareCommentary", {})
                content = commentary.get("text", "")

                if not content:
                    continue

                hashtags = self._extract_hashtags(content)

                # Parse creation timestamp (milliseconds since epoch)
                created = item.get("created", {})
                created_ms = created.get("time", 0)
                timestamp = datetime.utcfromtimestamp(created_ms / 1000) if created_ms else datetime.utcnow()

                # Extract social stats
                social_detail = item.get("socialDetail", {})
                total_social = social_detail.get("totalShareStatistics", {})
                likes = total_social.get("likeCount", 0)
                comments = total_social.get("commentCount", 0)
                shares = total_social.get("shareCount", 0)

                post_id = item.get("id", "").split(":")[-1]

                post = SocialMediaPost(
                    post_id=f"LI-{post_id}",
                    platform=SourcePlatform.LINKEDIN,
                    content=content,
                    author=f"org:{org_id}",
                    language="unknown",
                    timestamp=timestamp,
                    product_line=self._detect_product_line(content, hashtags),
                    hashtags=hashtags,
                    engagement_count=likes + comments + shares,
                    url=f"https://www.linkedin.com/feed/update/{item.get('id', '')}",
                )
                posts.append(post)
            except Exception as e:
                logger.warning("Failed to parse LinkedIn post", extra={"error": str(e)})
                continue

        logger.info("Fetched LinkedIn posts", extra={"count": len(posts)})
        return posts
