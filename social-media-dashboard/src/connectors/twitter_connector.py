"""Twitter (X) API v2 connector for fetching recent tweets."""

from urllib.parse import urlencode

from aws_lambda_powertools import Logger

from src.common.models import SocialMediaPost, SourcePlatform

from .base_connector import BaseConnector

logger = Logger()

BASE_URL = "https://api.twitter.com/2"


class TwitterConnector(BaseConnector):
    """Connector for Twitter/X API v2.

    Uses the Recent Search endpoint to fetch tweets matching search keywords.
    Requires a Bearer Token (OAuth 2.0 App-Only).

    API docs: https://developer.twitter.com/en/docs/twitter-api/tweets/search/api-reference/get-tweets-search-recent
    """

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.TWITTER

    def _validate_credentials(self) -> None:
        self._require_credential("bearer_token")

    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        query = self._build_search_query()
        if not query:
            logger.info("No search keywords configured for Twitter, skipping")
            return []

        # Twitter API max_results must be 10-100
        max_results = min(max(max_results, 10), 100)

        params = {
            "query": query,
            "max_results": max_results,
            "tweet.fields": "created_at,lang,public_metrics,author_id",
            "user.fields": "username",
            "expansions": "author_id",
        }

        url = f"{BASE_URL}/tweets/search/recent?{urlencode(params)}"
        headers = {
            "Authorization": f"Bearer {self.credentials['bearer_token']}",
        }

        response = self._make_request(url, headers=headers)

        # Build author lookup from includes
        authors = {}
        for user in response.get("includes", {}).get("users", []):
            authors[user["id"]] = user.get("username", "")

        posts = []
        for tweet in response.get("data", []):
            try:
                content = tweet.get("text", "")
                hashtags = self._extract_hashtags(content)
                metrics = tweet.get("public_metrics", {})

                post = SocialMediaPost(
                    post_id=f"TW-{tweet['id']}",
                    platform=SourcePlatform.TWITTER,
                    content=content,
                    author=f"@{authors.get(tweet.get('author_id', ''), 'unknown')}",
                    language=tweet.get("lang", "unknown"),
                    timestamp=self._parse_iso_timestamp(tweet.get("created_at", "")),
                    product_line=self._detect_product_line(content, hashtags),
                    hashtags=hashtags,
                    engagement_count=(
                        metrics.get("like_count", 0)
                        + metrics.get("retweet_count", 0)
                        + metrics.get("reply_count", 0)
                    ),
                    url=f"https://twitter.com/i/status/{tweet['id']}",
                )
                posts.append(post)
            except Exception as e:
                logger.warning("Failed to parse tweet", extra={"tweet_id": tweet.get("id"), "error": str(e)})
                continue

        logger.info("Fetched tweets", extra={"count": len(posts)})
        return posts
