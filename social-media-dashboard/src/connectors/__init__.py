"""Social media platform connectors for data ingestion."""

from .base_connector import BaseConnector
from .twitter_connector import TwitterConnector
from .facebook_connector import FacebookConnector
from .instagram_connector import InstagramConnector
from .linkedin_connector import LinkedInConnector
from .youtube_connector import YouTubeConnector
from .reddit_connector import RedditConnector
from .tiktok_connector import TikTokConnector

CONNECTOR_REGISTRY: dict[str, type[BaseConnector]] = {
    "twitter": TwitterConnector,
    "facebook": FacebookConnector,
    "instagram": InstagramConnector,
    "linkedin": LinkedInConnector,
    "youtube": YouTubeConnector,
    "reddit": RedditConnector,
    "tiktok": TikTokConnector,
}

__all__ = [
    "BaseConnector",
    "TwitterConnector",
    "FacebookConnector",
    "InstagramConnector",
    "LinkedInConnector",
    "YouTubeConnector",
    "RedditConnector",
    "TikTokConnector",
    "CONNECTOR_REGISTRY",
]
