"""Abstract base class for social media platform connectors."""

import json
import re
import time
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from aws_lambda_powertools import Logger

from src.common.exceptions import ConnectorError, RateLimitError, AuthenticationError
from src.common.models import SocialMediaPost, SourcePlatform

logger = Logger()

# Regex for extracting hashtags from text
HASHTAG_PATTERN = re.compile(r"#(\w+)")

# Default request timeout in seconds
DEFAULT_TIMEOUT = 30

# Max retries for transient errors
MAX_RETRIES = 3


class BaseConnector(ABC):
    """Abstract base class for social media platform connectors.

    Each connector implements platform-specific API integration to fetch
    recent posts and transform them into SocialMediaPost models.
    """

    def __init__(self, credentials: dict, search_keywords: list[str] | None = None):
        """Initialize connector with API credentials.

        Args:
            credentials: Platform-specific API credentials dict.
            search_keywords: Keywords/hashtags to search for.
        """
        self.credentials = credentials
        self.search_keywords = search_keywords or []
        self._validate_credentials()

    @property
    @abstractmethod
    def platform(self) -> SourcePlatform:
        """Return the platform this connector handles."""

    @abstractmethod
    def _validate_credentials(self) -> None:
        """Validate that required credentials are present.

        Raises:
            AuthenticationError: If required credentials are missing.
        """

    @abstractmethod
    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        """Fetch recent posts from the platform.

        Args:
            max_results: Maximum number of posts to return.

        Returns:
            List of SocialMediaPost models.

        Raises:
            ConnectorError: If the fetch fails.
            RateLimitError: If the API rate limit is hit.
            AuthenticationError: If authentication fails.
        """

    def _make_request(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        method: str = "GET",
        data: bytes | None = None,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> dict[str, Any]:
        """Make an HTTP request with retry logic.

        Args:
            url: The URL to request.
            headers: HTTP headers.
            method: HTTP method (GET, POST).
            data: Request body for POST requests.
            timeout: Request timeout in seconds.

        Returns:
            Parsed JSON response.

        Raises:
            RateLimitError: On HTTP 429.
            AuthenticationError: On HTTP 401/403.
            ConnectorError: On other HTTP errors.
        """
        headers = headers or {}
        headers.setdefault("Accept", "application/json")

        last_error = None
        for attempt in range(MAX_RETRIES):
            try:
                request = Request(url, headers=headers, method=method, data=data)
                with urlopen(request, timeout=timeout) as response:
                    body = response.read().decode("utf-8")
                    return json.loads(body) if body else {}

            except HTTPError as e:
                status = e.code
                if status == 429:
                    raise RateLimitError(
                        f"{self.platform.value} API rate limit exceeded",
                        details={"url": url, "status": status},
                    ) from e
                if status in (401, 403):
                    raise AuthenticationError(
                        f"{self.platform.value} API authentication failed",
                        details={"url": url, "status": status},
                    ) from e
                if status >= 500 and attempt < MAX_RETRIES - 1:
                    wait = 2**attempt
                    logger.warning(
                        "Server error, retrying",
                        extra={"platform": self.platform.value, "status": status, "attempt": attempt, "wait": wait},
                    )
                    time.sleep(wait)
                    last_error = e
                    continue
                raise ConnectorError(
                    f"{self.platform.value} API error: HTTP {status}",
                    details={"url": url, "status": status},
                ) from e

            except URLError as e:
                if attempt < MAX_RETRIES - 1:
                    wait = 2**attempt
                    logger.warning(
                        "Network error, retrying",
                        extra={"platform": self.platform.value, "error": str(e), "attempt": attempt},
                    )
                    time.sleep(wait)
                    last_error = e
                    continue
                raise ConnectorError(
                    f"{self.platform.value} network error: {e}",
                    details={"url": url},
                ) from e

        raise ConnectorError(
            f"{self.platform.value} request failed after {MAX_RETRIES} retries",
            details={"url": url, "last_error": str(last_error)},
        )

    def _extract_hashtags(self, text: str) -> list[str]:
        """Extract hashtags from text content.

        Args:
            text: Raw text content.

        Returns:
            List of hashtags including the # prefix.
        """
        return [f"#{tag}" for tag in HASHTAG_PATTERN.findall(text)]

    def _detect_product_line(self, text: str, hashtags: list[str]) -> str:
        """Detect product line from text and hashtags using search keywords.

        Args:
            text: Post content.
            hashtags: Extracted hashtags.

        Returns:
            Matched product line keyword or empty string.
        """
        text_lower = text.lower()
        tags_lower = [t.lower() for t in hashtags]

        for keyword in self.search_keywords:
            kw_lower = keyword.lower().lstrip("#")
            if kw_lower in text_lower:
                return kw_lower
            if any(kw_lower in tag for tag in tags_lower):
                return kw_lower

        return ""

    def _build_search_query(self) -> str:
        """Build a search query string from keywords.

        Returns:
            Space-separated keyword string, or empty string.
        """
        return " OR ".join(self.search_keywords) if self.search_keywords else ""

    def _parse_iso_timestamp(self, ts: str) -> datetime:
        """Parse an ISO 8601 timestamp string.

        Args:
            ts: ISO timestamp (e.g. '2024-06-15T10:30:00Z').

        Returns:
            datetime object.
        """
        ts = ts.rstrip("Z").replace("+00:00", "")
        try:
            return datetime.fromisoformat(ts)
        except ValueError:
            return datetime.utcnow()

    def _require_credential(self, key: str) -> str:
        """Get a required credential value.

        Args:
            key: Credential key name.

        Returns:
            Credential value.

        Raises:
            AuthenticationError: If the key is missing.
        """
        value = self.credentials.get(key)
        if not value:
            raise AuthenticationError(
                f"{self.platform.value} missing required credential: {key}",
                details={"platform": self.platform.value, "key": key},
            )
        return value
