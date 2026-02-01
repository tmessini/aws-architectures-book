"""Unit tests for SecretsService."""

import json
import os
from unittest.mock import MagicMock, patch

import pytest

from src.common.exceptions import ConfigurationError
from src.services.secrets_service import SecretsService


@pytest.fixture(autouse=True)
def clear_lru_cache():
    """Clear lru_cache between tests."""
    yield
    SecretsService.get_all_credentials.fget.fget.cache_clear() if hasattr(SecretsService.get_all_credentials, 'fget') else None


@pytest.fixture
def secrets_arn():
    arn = "arn:aws:secretsmanager:eu-central-2:123456789012:secret:social-media-creds"
    os.environ["SOCIAL_MEDIA_SECRETS_ARN"] = arn
    yield arn
    os.environ.pop("SOCIAL_MEDIA_SECRETS_ARN", None)


@pytest.fixture
def mock_sm_client():
    client = MagicMock()
    client.exceptions.ResourceNotFoundException = type("ResourceNotFoundException", (Exception,), {})
    return client


@pytest.fixture
def sample_credentials():
    return {
        "twitter": {"bearer_token": "tw_token"},
        "facebook": {"access_token": "fb_token", "page_id": "123"},
    }


class TestSecretsService:
    def test_get_all_credentials(self, mock_sm_client, secrets_arn, sample_credentials):
        mock_sm_client.get_secret_value.return_value = {
            "SecretString": json.dumps(sample_credentials),
        }
        service = SecretsService(client=mock_sm_client)
        creds = service.get_all_credentials()

        assert creds == sample_credentials
        mock_sm_client.get_secret_value.assert_called_once_with(SecretId=secrets_arn)

    def test_get_platform_credentials(self, mock_sm_client, secrets_arn, sample_credentials):
        mock_sm_client.get_secret_value.return_value = {
            "SecretString": json.dumps(sample_credentials),
        }
        service = SecretsService(client=mock_sm_client)

        assert service.get_platform_credentials("twitter") == {"bearer_token": "tw_token"}
        assert service.get_platform_credentials("youtube") is None

    def test_missing_arn_raises(self, mock_sm_client):
        os.environ.pop("SOCIAL_MEDIA_SECRETS_ARN", None)
        service = SecretsService(client=mock_sm_client)
        with pytest.raises(ConfigurationError):
            service.get_all_credentials()

    def test_secret_not_found(self, mock_sm_client, secrets_arn):
        mock_sm_client.get_secret_value.side_effect = (
            mock_sm_client.exceptions.ResourceNotFoundException("not found")
        )
        service = SecretsService(client=mock_sm_client)
        with pytest.raises(ConfigurationError, match="Secret not found"):
            service.get_all_credentials()
