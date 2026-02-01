"""Unit tests for Instagram connector."""

import json
from unittest.mock import patch, MagicMock

import pytest

from src.common.exceptions import AuthenticationError
from src.common.models import SourcePlatform
from src.connectors.instagram_connector import InstagramConnector


@pytest.fixture
def ig_credentials():
    return {"access_token": "test_token", "user_id": "17841400000"}


@pytest.fixture
def ig_connector(ig_credentials):
    return InstagramConnector(credentials=ig_credentials, search_keywords=["WidgetPro"])


@pytest.fixture
def mock_ig_response():
    return {
        "data": [
            {
                "id": "17890000001",
                "caption": "Loving our new #WidgetPro! #tech #innovation",
                "timestamp": "2024-06-15T10:30:00+0000",
                "username": "widget_official",
                "permalink": "https://www.instagram.com/p/ABC123/",
                "like_count": 200,
                "comments_count": 30,
            },
        ],
    }


class TestInstagramConnector:
    def test_platform(self, ig_connector):
        assert ig_connector.platform == SourcePlatform.INSTAGRAM

    def test_validate_missing_token(self):
        with pytest.raises(AuthenticationError):
            InstagramConnector(credentials={"user_id": "123"})

    def test_validate_missing_user_id(self):
        with pytest.raises(AuthenticationError):
            InstagramConnector(credentials={"access_token": "tok"})

    @patch("src.connectors.base_connector.urlopen")
    def test_fetch_recent_posts(self, mock_urlopen, ig_connector, mock_ig_response):
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(mock_ig_response).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = ig_connector.fetch_recent_posts()

        assert len(posts) == 1
        assert posts[0].platform == SourcePlatform.INSTAGRAM
        assert posts[0].post_id == "IG-17890000001"
        assert posts[0].author == "@widget_official"
        assert posts[0].engagement_count == 230
        assert "#WidgetPro" in posts[0].hashtags
        assert "#tech" in posts[0].hashtags
