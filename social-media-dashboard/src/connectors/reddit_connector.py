"""Reddit connector using Reddit API with OAuth 2.0."""

import base64
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from aws_lambda_powertools import Logger

from src.common.exceptions import AuthenticationError
from src.common.models import SocialMediaPost, SourcePlatform

from .base_connector import BaseConnector

logger = Logger()

AUTH_URL = "https://www.reddit.com/api/v1/access_token"
BASE_URL = "https://oauth.reddit.com"
USER_AGENT = "social-media-dashboard:v1.0 (by /u/social-media-bot)"


class RedditConnector(BaseConnector):
    """Connector for Reddit API.

    Uses OAuth 2.0 Client Credentials flow to search for posts.

    API docs: https://www.reddit.com/dev/api
    """

    def __init__(self, credentials: dict, search_keywords: list[str] | None = None):
        self._access_token: str | None = None
        super().__init__(credentials, search_keywords)

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.REDDIT

    def _validate_credentials(self) -> None:
        self._require_credential("client_id")
        self._require_credential("client_secret")
        self._require_credential("username")
        self._require_credential("password")

    def _authenticate(self) -> str:
        """Obtain OAuth 2.0 access token using password grant.

        Returns:
            Access token string.
        """
        if self._access_token:
            return self._access_token

        client_id = self.credentials["client_id"]
        client_secret = self.credentials["client_secret"]
        auth_bytes = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()

        data = urlencode({
            "grant_type": "password",
            "username": self.credentials["username"],
            "password": self.credentials["password"],
        }).encode()

        request = Request(
            AUTH_URL,
            data=data,
            headers={
                "Authorization": f"Basic {auth_bytes}",
                "User-Agent": USER_AGENT,
                "Content-Type": "application/x-www-form-urlencoded",
            },
            method="POST",
        )

        try:
            with urlopen(request, timeout=30) as response:
                body = json.loads(response.read().decode())
                self._access_token = body["access_token"]
                return self._access_token
        except Exception as e:
            raise AuthenticationError(
                "Reddit OAuth authentication failed",
                details={"error": str(e)},
            ) from e

    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        query = self._build_search_query()
        if not query:
            logger.info("No search keywords configured for Reddit, skipping")
            return []

        token = self._authenticate()
        max_results = min(max_results, 100)

        params = {
            "q": query,
            "sort": "new",
            "limit": max_results,
            "restrict_sr": "false",
            "type": "link",
        }

        url = f"{BASE_URL}/search?{urlencode(params)}"
        headers = {
            "Authorization": f"Bearer {token}",
            "User-Agent": USER_AGENT,
        }

        response = self._make_request(url, headers=headers)

        posts = []
        for child in response.get("data", {}).get("children", []):
            try:
                item = child.get("data", {})
                title = item.get("title", "")
                selftext = item.get("selftext", "")
                content = f"{title}. {selftext}".strip(". ") if selftext else title

                if not content:
                    continue

                hashtags = self._extract_hashtags(content)
                created_utc = item.get("created_utc", 0)

                from datetime import datetime

                post = SocialMediaPost(
                    post_id=f"RD-{item.get('name', item.get('id', ''))}",
                    platform=SourcePlatform.REDDIT,
                    content=content[:5000],
                    author=f"u/{item.get('author', '[deleted]')}",
                    language="unknown",
                    timestamp=datetime.utcfromtimestamp(created_utc) if created_utc else datetime.utcnow(),
                    product_line=self._detect_product_line(content, hashtags),
                    hashtags=hashtags,
                    engagement_count=item.get("score", 0) + item.get("num_comments", 0),
                    url=f"https://reddit.com{item.get('permalink', '')}",
                )
                posts.append(post)
            except Exception as e:
                logger.warning("Failed to parse Reddit post", extra={"error": str(e)})
                continue

        logger.info("Fetched Reddit posts", extra={"count": len(posts)})
        return posts
