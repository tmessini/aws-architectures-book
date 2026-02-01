"""Unit tests for Twitter connector."""

import json
from unittest.mock import patch, MagicMock

import pytest

from src.common.exceptions import AuthenticationError, RateLimitError
from src.common.models import SourcePlatform
from src.connectors.twitter_connector import TwitterConnector


@pytest.fixture
def twitter_credentials():
    return {"bearer_token": "test_bearer_token"}


@pytest.fixture
def twitter_connector(twitter_credentials):
    return TwitterConnector(credentials=twitter_credentials, search_keywords=["#WidgetPro", "WidgetPro"])


@pytest.fixture
def mock_twitter_response():
    return {
        "data": [
            {
                "id": "1234567890",
                "text": "I love #WidgetPro! Best product ever. #quality",
                "author_id": "user_1",
                "lang": "en",
                "created_at": "2024-06-15T10:30:00Z",
                "public_metrics": {
                    "like_count": 50,
                    "retweet_count": 10,
                    "reply_count": 5,
                    "quote_count": 2,
                },
            },
            {
                "id": "1234567891",
                "text": "Das #WidgetPro ist fantastisch!",
                "author_id": "user_2",
                "lang": "de",
                "created_at": "2024-06-15T11:00:00Z",
                "public_metrics": {
                    "like_count": 20,
                    "retweet_count": 3,
                    "reply_count": 1,
                    "quote_count": 0,
                },
            },
        ],
        "includes": {
            "users": [
                {"id": "user_1", "username": "john_doe"},
                {"id": "user_2", "username": "hans_de"},
            ]
        },
    }


class TestTwitterConnector:
    def test_platform(self, twitter_connector):
        assert twitter_connector.platform == SourcePlatform.TWITTER

    def test_validate_credentials_missing_token(self):
        with pytest.raises(AuthenticationError):
            TwitterConnector(credentials={}, search_keywords=["test"])

    def test_fetch_no_keywords(self, twitter_credentials):
        connector = TwitterConnector(credentials=twitter_credentials, search_keywords=[])
        posts = connector.fetch_recent_posts()
        assert posts == []

    @patch("src.connectors.base_connector.urlopen")
    def test_fetch_recent_posts(self, mock_urlopen, twitter_connector, mock_twitter_response):
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(mock_twitter_response).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = twitter_connector.fetch_recent_posts(max_results=10)

        assert len(posts) == 2
        assert posts[0].platform == SourcePlatform.TWITTER
        assert posts[0].post_id == "TW-1234567890"
        assert posts[0].author == "@john_doe"
        assert posts[0].language == "en"
        assert posts[0].engagement_count == 65  # 50 + 10 + 5
        assert "#WidgetPro" in posts[0].hashtags
        assert "#quality" in posts[0].hashtags
        assert posts[0].product_line == "widgetpro"

    @patch("src.connectors.base_connector.urlopen")
    def test_fetch_handles_empty_response(self, mock_urlopen, twitter_connector):
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps({"data": []}).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = twitter_connector.fetch_recent_posts()
        assert posts == []
