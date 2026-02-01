"""Unit tests for Reddit connector."""

import json
from unittest.mock import patch, MagicMock

import pytest

from src.common.exceptions import AuthenticationError
from src.common.models import SourcePlatform
from src.connectors.reddit_connector import RedditConnector


@pytest.fixture
def reddit_credentials():
    return {
        "client_id": "test_client_id",
        "client_secret": "test_secret",
        "username": "test_bot",
        "password": "test_pass",
    }


@pytest.fixture
def reddit_connector(reddit_credentials):
    return RedditConnector(credentials=reddit_credentials, search_keywords=["WidgetPro"])


class TestRedditConnector:
    def test_platform(self, reddit_connector):
        assert reddit_connector.platform == SourcePlatform.REDDIT

    def test_validate_missing_client_id(self):
        with pytest.raises(AuthenticationError):
            RedditConnector(credentials={"client_secret": "s", "username": "u", "password": "p"})

    def test_fetch_no_keywords(self, reddit_credentials):
        connector = RedditConnector(credentials=reddit_credentials, search_keywords=[])
        posts = connector.fetch_recent_posts()
        assert posts == []

    @patch("src.connectors.base_connector.urlopen")
    @patch("src.connectors.reddit_connector.urlopen")
    def test_fetch_recent_posts(self, mock_auth_urlopen, mock_base_urlopen, reddit_connector):
        # Mock auth response
        auth_response = MagicMock()
        auth_response.read.return_value = json.dumps({"access_token": "test_token"}).encode()
        auth_response.__enter__ = MagicMock(return_value=auth_response)
        auth_response.__exit__ = MagicMock(return_value=False)
        mock_auth_urlopen.return_value = auth_response

        # Mock search response
        search_response = {
            "data": {
                "children": [
                    {
                        "data": {
                            "name": "t3_abc123",
                            "id": "abc123",
                            "title": "WidgetPro is amazing!",
                            "selftext": "Just got my #WidgetPro and it's fantastic.",
                            "author": "techfan",
                            "created_utc": 1718444400,
                            "score": 150,
                            "num_comments": 30,
                            "permalink": "/r/gadgets/comments/abc123/",
                        },
                    },
                ],
            },
        }
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(search_response).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_base_urlopen.return_value = mock_response

        posts = reddit_connector.fetch_recent_posts()

        assert len(posts) == 1
        assert posts[0].platform == SourcePlatform.REDDIT
        assert posts[0].post_id == "RD-t3_abc123"
        assert posts[0].author == "u/techfan"
        assert posts[0].engagement_count == 180
