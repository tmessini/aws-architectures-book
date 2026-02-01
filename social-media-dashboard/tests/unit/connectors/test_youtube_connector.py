"""Unit tests for YouTube connector."""

import json
from unittest.mock import patch, MagicMock, call

import pytest

from src.common.exceptions import AuthenticationError
from src.common.models import SourcePlatform
from src.connectors.youtube_connector import YouTubeConnector


@pytest.fixture
def yt_credentials():
    return {"api_key": "test_api_key"}


@pytest.fixture
def yt_connector(yt_credentials):
    return YouTubeConnector(credentials=yt_credentials, search_keywords=["WidgetPro"])


class TestYouTubeConnector:
    def test_platform(self, yt_connector):
        assert yt_connector.platform == SourcePlatform.YOUTUBE

    def test_validate_missing_key(self):
        with pytest.raises(AuthenticationError):
            YouTubeConnector(credentials={}, search_keywords=["test"])

    def test_fetch_no_keywords(self, yt_credentials):
        connector = YouTubeConnector(credentials=yt_credentials, search_keywords=[])
        posts = connector.fetch_recent_posts()
        assert posts == []

    @patch("src.connectors.base_connector.urlopen")
    def test_fetch_recent_posts(self, mock_urlopen, yt_connector):
        search_response = {
            "items": [
                {
                    "id": {"videoId": "abc123"},
                    "snippet": {
                        "title": "WidgetPro Review - Best Product!",
                        "description": "Full review of #WidgetPro",
                        "channelTitle": "TechReviewer",
                        "publishedAt": "2024-06-15T10:30:00Z",
                    },
                },
            ],
        }
        stats_response = {
            "items": [
                {
                    "id": "abc123",
                    "statistics": {
                        "viewCount": "1000",
                        "likeCount": "50",
                        "commentCount": "10",
                    },
                },
            ],
        }

        responses = [search_response, stats_response]
        call_idx = {"idx": 0}

        def side_effect(*args, **kwargs):
            mock_response = MagicMock()
            mock_response.read.return_value = json.dumps(responses[call_idx["idx"]]).encode()
            mock_response.__enter__ = MagicMock(return_value=mock_response)
            mock_response.__exit__ = MagicMock(return_value=False)
            call_idx["idx"] += 1
            return mock_response

        mock_urlopen.side_effect = side_effect

        posts = yt_connector.fetch_recent_posts()

        assert len(posts) == 1
        assert posts[0].platform == SourcePlatform.YOUTUBE
        assert posts[0].post_id == "YT-abc123"
        assert posts[0].author == "TechReviewer"
        assert posts[0].engagement_count == 1060
        assert "WidgetPro Review" in posts[0].content
