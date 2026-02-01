"""Unit tests for LinkedIn connector."""

import json
from unittest.mock import patch, MagicMock

import pytest

from src.common.exceptions import AuthenticationError
from src.common.models import SourcePlatform
from src.connectors.linkedin_connector import LinkedInConnector


@pytest.fixture
def li_credentials():
    return {"access_token": "test_token", "organization_id": "12345678"}


@pytest.fixture
def li_connector(li_credentials):
    return LinkedInConnector(credentials=li_credentials, search_keywords=["WidgetPro"])


@pytest.fixture
def mock_li_response():
    return {
        "elements": [
            {
                "id": "urn:li:ugcPost:123456789",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": "Excited to announce #WidgetPro v2! New features and improved performance."
                        }
                    }
                },
                "created": {"time": 1718444400000},  # 2024-06-15T10:20:00Z
                "socialDetail": {
                    "totalShareStatistics": {
                        "likeCount": 150,
                        "commentCount": 20,
                        "shareCount": 5,
                    }
                },
            },
        ],
    }


class TestLinkedInConnector:
    def test_platform(self, li_connector):
        assert li_connector.platform == SourcePlatform.LINKEDIN

    def test_validate_missing_token(self):
        with pytest.raises(AuthenticationError):
            LinkedInConnector(credentials={"organization_id": "123"})

    def test_validate_missing_org_id(self):
        with pytest.raises(AuthenticationError):
            LinkedInConnector(credentials={"access_token": "tok"})

    @patch("src.connectors.base_connector.urlopen")
    def test_fetch_recent_posts(self, mock_urlopen, li_connector, mock_li_response):
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(mock_li_response).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        posts = li_connector.fetch_recent_posts()

        assert len(posts) == 1
        assert posts[0].platform == SourcePlatform.LINKEDIN
        assert posts[0].post_id == "LI-123456789"
        assert posts[0].engagement_count == 175
        assert "#WidgetPro" in posts[0].hashtags
