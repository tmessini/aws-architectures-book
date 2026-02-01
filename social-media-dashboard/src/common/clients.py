"""AWS client initialization and management."""

from functools import lru_cache

import boto3
from botocore.config import Config

from .config import get_settings


def _get_boto_config() -> Config:
    """Get boto3 client configuration."""
    settings = get_settings()
    return Config(
        region_name=settings.aws_region,
        retries={
            "max_attempts": 3,
            "mode": "adaptive",
        },
    )


@lru_cache
def get_firehose_client():
    """Get cached Kinesis Firehose client."""
    return boto3.client("firehose", config=_get_boto_config())


@lru_cache
def get_s3_client():
    """Get cached S3 client."""
    return boto3.client("s3", config=_get_boto_config())


@lru_cache
def get_translate_client():
    """Get cached Amazon Translate client."""
    return boto3.client("translate", config=_get_boto_config())


@lru_cache
def get_comprehend_client():
    """Get cached Amazon Comprehend client."""
    return boto3.client("comprehend", config=_get_boto_config())


@lru_cache
def get_athena_client():
    """Get cached Amazon Athena client."""
    return boto3.client("athena", config=_get_boto_config())


@lru_cache
def get_cloudwatch_client():
    """Get cached CloudWatch client."""
    return boto3.client("cloudwatch", config=_get_boto_config())


@lru_cache
def get_secrets_manager_client():
    """Get cached Secrets Manager client."""
    return boto3.client("secretsmanager", config=_get_boto_config())
