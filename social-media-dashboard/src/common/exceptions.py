"""Custom exceptions for the social media dashboard."""


class SocialMediaDashboardError(Exception):
    """Base exception for social media dashboard errors."""

    def __init__(self, message: str, details: dict | None = None):
        super().__init__(message)
        self.message = message
        self.details = details or {}


class TranslationError(SocialMediaDashboardError):
    """Exception for Amazon Translate errors."""

    pass


class SentimentAnalysisError(SocialMediaDashboardError):
    """Exception for Amazon Comprehend errors."""

    pass


class IngestionError(SocialMediaDashboardError):
    """Exception for data ingestion errors."""

    pass


class ValidationError(SocialMediaDashboardError):
    """Exception for data validation errors."""

    pass


class ConfigurationError(SocialMediaDashboardError):
    """Exception for configuration errors."""

    pass


class ConnectorError(SocialMediaDashboardError):
    """Base exception for social media connector errors."""

    pass


class RateLimitError(ConnectorError):
    """Exception for API rate limit errors."""

    pass


class AuthenticationError(ConnectorError):
    """Exception for API authentication errors."""

    pass
