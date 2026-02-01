"""Unit tests for Facebook connector."""

import json
from unittest.mock import patch, MagicMock

import pytest

from src.common.exceptions import AuthenticationError
from src.common.models import SourcePlatform
from src.connectors.facebook_connector import FacebookConnector


@pytest.fixture
def fb_credentials():
    return {"access_token": "test_token", "page_id": "123456789"}


@pytest.fixture
def fb_connector(fb_credentials):
    return FacebookConnector(credentials=fb_credentials, search_keywords=["WidgetPro"])


@pytest.fixture
def mock_fb_response():
    return {
        "data": [
            {
                "id": "123_456",
                "message": "Check out our new #WidgetPro launch! Amazing features.",
                "created_time": "2024-06-15T10:30:00+0000",
                "from": {"name": "Widget Company", "id": "123456789"},
                "permalink_url": "https://facebook.com/123/posts/456",
                "reactions": {"summary": {"total_count": 100}},
                "comments": {"summary": {"total_count": 25}},
                "shares": {"count": 10},
            },
        ],
    }


class TestFacebookConnector:
    def test_platform(self, fb_connector):
        assert fb_connector.platform == SourcePlatform.FACEBOOK

    def test_validate_missing_token(self):
        with pytest.raises(AuthenticationError):
            FacebookConnector(credentials={"page_id": "123"})

    def test_validate_missing_page_id(self):
        with pytest.raises(AuthenticationError):
            FacebookConnector(credentials={"access_token": "tok"})

    @patch("src.connectors.base_connector.urlopen")
    def test_fetch_recent_posts(self, mock_urlopen, fb_connector, mock_fb_response):
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(mock_fb_response).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = fb_connector.fetch_recent_posts()

        assert len(posts) == 1
        assert posts[0].platform == SourcePlatform.FACEBOOK
        assert posts[0].post_id == "FB-123_456"
        assert posts[0].author == "Widget Company"
        assert posts[0].engagement_count == 135  # 100 + 25 + 10
        assert "#WidgetPro" in posts[0].hashtags

    @patch("src.connectors.base_connector.urlopen")
    def test_skips_posts_without_message(self, mock_urlopen, fb_connector):
        response = {"data": [{"id": "123_789", "created_time": "2024-06-15T10:30:00+0000"}]}
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(response).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = fb_connector.fetch_recent_posts()
        assert posts == []
