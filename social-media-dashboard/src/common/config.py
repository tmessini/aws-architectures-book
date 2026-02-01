"""Configuration settings for the social media dashboard."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # AWS Configuration
    aws_region: str = Field(default="eu-central-2", alias="AWS_REGION")

    # Kinesis Firehose Configuration
    firehose_stream_name: str = Field(
        default="social-media-firehose",
        alias="FIREHOSE_STREAM_NAME",
    )

    # S3 Configuration
    raw_bucket: str = Field(default="", alias="RAW_BUCKET")
    processed_bucket: str = Field(default="", alias="PROCESSED_BUCKET")

    # Athena Configuration
    athena_database: str = Field(
        default="social_media_db",
        alias="ATHENA_DATABASE",
    )
    athena_results_bucket: str = Field(default="", alias="ATHENA_RESULTS_BUCKET")

    # Translate Configuration
    source_language: str = Field(default="auto", alias="SOURCE_LANGUAGE")
    target_language: str = Field(default="en", alias="TARGET_LANGUAGE")

    # Comprehend Configuration
    comprehend_language: str = Field(default="en", alias="COMPREHEND_LANGUAGE")

    # Processing Configuration
    batch_size: int = Field(default=25, alias="BATCH_SIZE")

    # Social Media Connector Configuration
    social_media_secrets_arn: str = Field(default="", alias="SOCIAL_MEDIA_SECRETS_ARN")
    connector_max_results: int = Field(default=100, alias="CONNECTOR_MAX_RESULTS")
    connector_timeout: int = Field(default=60, alias="CONNECTOR_TIMEOUT")
    search_keywords: list[str] = Field(default_factory=list, alias="SEARCH_KEYWORDS")

    # Logging
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = Field(
        default="INFO",
        alias="LOG_LEVEL",
    )

    # Environment
    environment: Literal["dev", "staging", "prod"] = Field(
        default="dev",
        alias="ENVIRONMENT",
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
