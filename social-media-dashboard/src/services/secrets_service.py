"""AWS Secrets Manager service for retrieving API credentials."""

import json
from functools import lru_cache

from aws_lambda_powertools import Logger

from src.common.clients import get_secrets_manager_client
from src.common.config import get_settings
from src.common.exceptions import ConfigurationError

logger = Logger()


class SecretsService:
    """Service for retrieving social media API credentials from Secrets Manager."""

    def __init__(self, client=None):
        self.client = client or get_secrets_manager_client()
        self.settings = get_settings()

    @lru_cache
    def get_all_credentials(self) -> dict[str, dict]:
        """Retrieve all platform credentials from Secrets Manager.

        The secret is a JSON object with platform names as keys:
        {
            "twitter": {"bearer_token": "..."},
            "facebook": {"access_token": "...", "page_id": "..."},
            ...
        }

        Returns:
            Dict mapping platform name to credentials dict.

        Raises:
            ConfigurationError: If the secret cannot be retrieved.
        """
        secret_arn = self.settings.social_media_secrets_arn
        if not secret_arn:
            raise ConfigurationError(
                "SOCIAL_MEDIA_SECRETS_ARN environment variable not set",
                details={"setting": "social_media_secrets_arn"},
            )

        try:
            response = self.client.get_secret_value(SecretId=secret_arn)
            secret_string = response["SecretString"]
            credentials = json.loads(secret_string)
            logger.info(
                "Retrieved credentials",
                extra={"platforms": list(credentials.keys())},
            )
            return credentials
        except self.client.exceptions.ResourceNotFoundException as e:
            raise ConfigurationError(
                f"Secret not found: {secret_arn}",
                details={"secret_arn": secret_arn},
            ) from e
        except Exception as e:
            raise ConfigurationError(
                f"Failed to retrieve secret: {e}",
                details={"secret_arn": secret_arn, "error": str(e)},
            ) from e

    def get_platform_credentials(self, platform: str) -> dict | None:
        """Get credentials for a specific platform.

        Args:
            platform: Platform name (e.g. 'twitter', 'facebook').

        Returns:
            Credentials dict or None if not configured.
        """
        all_creds = self.get_all_credentials()
        return all_creds.get(platform)
