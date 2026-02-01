"""Unit tests for BaseConnector."""

import json
from datetime import datetime
from unittest.mock import patch, MagicMock
from urllib.error import HTTPError, URLError

import pytest

from src.common.exceptions import AuthenticationError, ConnectorError, RateLimitError
from src.common.models import SocialMediaPost, SourcePlatform
from src.connectors.base_connector import BaseConnector


class ConcreteConnector(BaseConnector):
    """Minimal concrete implementation for testing base class."""

    @property
    def platform(self) -> SourcePlatform:
        return SourcePlatform.TWITTER

    def _validate_credentials(self) -> None:
        self._require_credential("api_key")

    def fetch_recent_posts(self, max_results: int = 100) -> list[SocialMediaPost]:
        return []


class TestBaseConnectorHelpers:
    def test_extract_hashtags(self):
        connector = ConcreteConnector(credentials={"api_key": "k"})
        tags = connector._extract_hashtags("Love #WidgetPro and #Tech!")
        assert tags == ["#WidgetPro", "#Tech"]

    def test_extract_hashtags_none(self):
        connector = ConcreteConnector(credentials={"api_key": "k"})
        assert connector._extract_hashtags("No tags here") == []

    def test_detect_product_line(self):
        connector = ConcreteConnector(credentials={"api_key": "k"}, search_keywords=["WidgetPro"])
        assert connector._detect_product_line("I love WidgetPro", []) == "widgetpro"

    def test_detect_product_line_from_hashtag(self):
        connector = ConcreteConnector(credentials={"api_key": "k"}, search_keywords=["WidgetPro"])
        assert connector._detect_product_line("Great product", ["#WidgetPro"]) == "widgetpro"

    def test_detect_product_line_none(self):
        connector = ConcreteConnector(credentials={"api_key": "k"}, search_keywords=["WidgetPro"])
        assert connector._detect_product_line("Unrelated post", []) == ""

    def test_build_search_query(self):
        connector = ConcreteConnector(credentials={"api_key": "k"}, search_keywords=["A", "B"])
        assert connector._build_search_query() == "A OR B"

    def test_build_search_query_empty(self):
        connector = ConcreteConnector(credentials={"api_key": "k"}, search_keywords=[])
        assert connector._build_search_query() == ""

    def test_parse_iso_timestamp(self):
        connector = ConcreteConnector(credentials={"api_key": "k"})
        dt = connector._parse_iso_timestamp("2024-06-15T10:30:00Z")
        assert dt == datetime(2024, 6, 15, 10, 30, 0)

    def test_parse_iso_timestamp_invalid(self):
        connector = ConcreteConnector(credentials={"api_key": "k"})
        dt = connector._parse_iso_timestamp("not-a-date")
        assert isinstance(dt, datetime)

    def test_require_credential_missing(self):
        with pytest.raises(AuthenticationError):
            ConcreteConnector(credentials={})


class TestMakeRequest:
    @patch("src.connectors.base_connector.urlopen")
    def test_success(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps({"ok": True}).encode()
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        connector = ConcreteConnector(credentials={"api_key": "k"})
        result = connector._make_request("https://api.example.com/data")
        assert result == {"ok": True}

    @patch("src.connectors.base_connector.urlopen")
    def test_rate_limit(self, mock_urlopen):
        mock_urlopen.side_effect = HTTPError(
            "https://api.example.com", 429, "Too Many Requests", {}, None
        )
        connector = ConcreteConnector(credentials={"api_key": "k"})
        with pytest.raises(RateLimitError):
            connector._make_request("https://api.example.com/data")

    @patch("src.connectors.base_connector.urlopen")
    def test_auth_error(self, mock_urlopen):
        mock_urlopen.side_effect = HTTPError(
            "https://api.example.com", 401, "Unauthorized", {}, None
        )
        connector = ConcreteConnector(credentials={"api_key": "k"})
        with pytest.raises(AuthenticationError):
            connector._make_request("https://api.example.com/data")

    @patch("src.connectors.base_connector.time.sleep")
    @patch("src.connectors.base_connector.urlopen")
    def test_server_error_retries(self, mock_urlopen, mock_sleep):
        mock_urlopen.side_effect = HTTPError(
            "https://api.example.com", 500, "Server Error", {}, None
        )
        connector = ConcreteConnector(credentials={"api_key": "k"})
        with pytest.raises(ConnectorError):
            connector._make_request("https://api.example.com/data")
        assert mock_urlopen.call_count == 3

    @patch("src.connectors.base_connector.time.sleep")
    @patch("src.connectors.base_connector.urlopen")
    def test_network_error_retries(self, mock_urlopen, mock_sleep):
        mock_urlopen.side_effect = URLError("Connection refused")
        connector = ConcreteConnector(credentials={"api_key": "k"})
        with pytest.raises(ConnectorError):
            connector._make_request("https://api.example.com/data")
        assert mock_urlopen.call_count == 3
