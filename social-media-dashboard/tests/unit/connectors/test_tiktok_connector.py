"""Unit tests for TikTok connector."""

import json
from unittest.mock import patch, MagicMock

import pytest

from src.common.exceptions import AuthenticationError
from src.common.models import SourcePlatform
from src.connectors.tiktok_connector import TikTokConnector


@pytest.fixture
def tt_credentials():
    return {"access_token": "test_token"}


@pytest.fixture
def tt_connector(tt_credentials):
    return TikTokConnector(credentials=tt_credentials, search_keywords=["WidgetPro"])


class TestTikTokConnector:
    def test_platform(self, tt_connector):
        assert tt_connector.platform == SourcePlatform.TIKTOK

    def test_validate_missing_token(self):
        with pytest.raises(AuthenticationError):
            TikTokConnector(credentials={}, search_keywords=["test"])

    def test_fetch_no_keywords(self, tt_credentials):
        connector = TikTokConnector(credentials=tt_credentials, search_keywords=[])
        posts = connector.fetch_recent_posts()
        assert posts == []

    @patch("src.connectors.base_connector.urlopen")
    def test_fetch_recent_posts(self, mock_urlopen, tt_connector):
        response_data = {
            "data": {
                "videos": [
                    {
                        "id": "7123456789",
                        "video_description": "Check out #WidgetPro amazing features!",
                        "create_time": 1718444400,
                        "username": "techreviewer",
                        "share_url": "https://www.tiktok.com/@techreviewer/video/7123456789",
                        "like_count": 500,
                        "comment_count": 50,
                        "share_count": 25,
                        "view_count": 10000,
                    },
                ],
            },
        }
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(response_data).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = tt_connector.fetch_recent_posts()

        assert len(posts) == 1
        assert posts[0].platform == SourcePlatform.TIKTOK
        assert posts[0].post_id == "TT-7123456789"
        assert posts[0].author == "@techreviewer"
        assert posts[0].engagement_count == 575  # 500 + 50 + 25
        assert "#WidgetPro" in posts[0].hashtags

    @patch("src.connectors.base_connector.urlopen")
    def test_skips_videos_without_description(self, mock_urlopen, tt_connector):
        response_data = {
            "data": {
                "videos": [
                    {"id": "999", "video_description": "", "create_time": 0, "username": "u"},
                ],
            },
        }
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(response_data).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = tt_connector.fetch_recent_posts()
        assert posts == []
