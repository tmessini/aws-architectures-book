"""Unit tests for connector_handler."""

import json
import os
from unittest.mock import patch, MagicMock

import pytest

from src.common.models import SourcePlatform


@pytest.fixture(autouse=True)
def handler_env():
    os.environ["SOCIAL_MEDIA_SECRETS_ARN"] = "arn:aws:secretsmanager:eu-central-2:123456789012:secret:creds"
    os.environ["SEARCH_KEYWORDS"] = '["WidgetPro"]'
    os.environ["CONNECTOR_MAX_RESULTS"] = "50"
    os.environ["POWERTOOLS_SERVICE_NAME"] = "test"
    os.environ["POWERTOOLS_METRICS_NAMESPACE"] = "SocialMediaDashboard"
    yield
    for k in ["SOCIAL_MEDIA_SECRETS_ARN", "SEARCH_KEYWORDS", "CONNECTOR_MAX_RESULTS"]:
        os.environ.pop(k, None)


class TestConnectorHandler:
    @patch("src.handlers.connector_handler.FirehoseService")
    @patch("src.handlers.connector_handler.SecretsService")
    @patch("src.handlers.connector_handler.CONNECTOR_REGISTRY")
    def test_handler_success(self, mock_registry, mock_secrets_cls, mock_firehose_cls, lambda_context):
        # Set up secrets
        mock_secrets = MagicMock()
        mock_secrets.get_all_credentials.return_value = {"twitter": {"bearer_token": "tok"}}
        mock_secrets_cls.return_value = mock_secrets

        # Set up connector
        mock_post = MagicMock()
        mock_post.model_dump.return_value = {"post_id": "TW-1", "platform": "twitter"}
        mock_connector = MagicMock()
        mock_connector.fetch_recent_posts.return_value = [mock_post]
        mock_connector_cls = MagicMock(return_value=mock_connector)
        mock_registry.items.return_value = [("twitter", mock_connector_cls)]

        # Set up firehose
        mock_firehose = MagicMock()
        mock_firehose.send_posts.return_value = {"success_count": 1, "failure_count": 0}
        mock_firehose_cls.return_value = mock_firehose

        from src.handlers.connector_handler import handler

        result = handler({"source": "aws.events"}, lambda_context)

        assert result["statusCode"] == 200
        assert result["body"]["total_fetched"] == 1
        assert result["body"]["ingested"] == 1

    @patch("src.handlers.connector_handler.FirehoseService")
    @patch("src.handlers.connector_handler.SecretsService")
    @patch("src.handlers.connector_handler.CONNECTOR_REGISTRY")
    def test_handler_skips_unconfigured_platforms(self, mock_registry, mock_secrets_cls, mock_firehose_cls, lambda_context):
        mock_secrets = MagicMock()
        mock_secrets.get_all_credentials.return_value = {}  # No creds
        mock_secrets_cls.return_value = mock_secrets
        mock_registry.items.return_value = [("twitter", MagicMock())]

        mock_firehose_cls.return_value = MagicMock()

        from src.handlers.connector_handler import handler

        result = handler({"source": "aws.events"}, lambda_context)

        assert result["statusCode"] == 200
        assert result["body"]["total_fetched"] == 0

    @patch("src.handlers.connector_handler.FirehoseService")
    @patch("src.handlers.connector_handler.SecretsService")
    @patch("src.handlers.connector_handler.CONNECTOR_REGISTRY")
    def test_handler_graceful_connector_failure(self, mock_registry, mock_secrets_cls, mock_firehose_cls, lambda_context):
        mock_secrets = MagicMock()
        mock_secrets.get_all_credentials.return_value = {"twitter": {"bearer_token": "tok"}}
        mock_secrets_cls.return_value = mock_secrets

        mock_connector_cls = MagicMock()
        mock_connector_cls.return_value.fetch_recent_posts.side_effect = Exception("API down")
        mock_registry.items.return_value = [("twitter", mock_connector_cls)]

        mock_firehose_cls.return_value = MagicMock()

        from src.handlers.connector_handler import handler

        result = handler({"source": "aws.events"}, lambda_context)

        assert result["statusCode"] == 200
        assert result["body"]["platforms"]["twitter"]["error"] is not None
