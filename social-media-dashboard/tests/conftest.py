"""Pytest configuration and fixtures for social media dashboard tests."""

import os
from datetime import datetime
from unittest.mock import MagicMock

import boto3
import pytest
from moto import mock_aws

from src.common.models import SocialMediaPost, SourcePlatform


@pytest.fixture(autouse=True)
def aws_credentials():
    """Set up mock AWS credentials for moto."""
    os.environ["AWS_ACCESS_KEY_ID"] = "testing"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
    os.environ["AWS_SECURITY_TOKEN"] = "testing"
    os.environ["AWS_SESSION_TOKEN"] = "testing"
    os.environ["AWS_DEFAULT_REGION"] = "eu-central-2"


@pytest.fixture(autouse=True)
def env_setup():
    """Set up environment variables for tests."""
    os.environ["FIREHOSE_STREAM_NAME"] = "test-social-media-firehose"
    os.environ["RAW_BUCKET"] = "test-social-media-raw"
    os.environ["PROCESSED_BUCKET"] = "test-social-media-processed"
    os.environ["ATHENA_DATABASE"] = "test_social_media_db"
    os.environ["ATHENA_RESULTS_BUCKET"] = "test-athena-results"
    os.environ["LOG_LEVEL"] = "DEBUG"
    os.environ["ENVIRONMENT"] = "test"


@pytest.fixture
def sample_post():
    """Create a sample social media post."""
    return SocialMediaPost(
        post_id="POST-001",
        platform=SourcePlatform.TWITTER,
        content="I love this new product! Amazing quality.",
        author="@user123",
        language="en",
        timestamp=datetime(2024, 6, 15, 10, 30, 0),
        product_line="widget-pro",
        hashtags=["#WidgetPro", "#BestProduct"],
        engagement_count=150,
        url="https://twitter.com/user123/status/123456",
    )


@pytest.fixture
def sample_posts():
    """Create a list of sample social media posts in different languages."""
    return [
        SocialMediaPost(
            post_id=f"POST-{i:03d}",
            platform=SourcePlatform.TWITTER if i % 3 == 0
            else SourcePlatform.FACEBOOK if i % 3 == 1
            else SourcePlatform.INSTAGRAM,
            content=content,
            author=f"user{i}",
            language=lang,
            timestamp=datetime(2024, 6, 15, 10, 30, i),
            product_line="widget-pro",
            hashtags=[f"#tag{i}"],
            engagement_count=i * 10,
        )
        for i, (content, lang) in enumerate([
            ("Great product, highly recommend!", "en"),
            ("Tolles Produkt, sehr empfehlenswert!", "de"),
            ("Excellent produit, je recommande!", "fr"),
            ("This is terrible, worst purchase ever.", "en"),
            ("Este producto es increíble!", "es"),
            ("製品の品質がとても良いです。", "ja"),
        ])
    ]


@pytest.fixture
def mock_s3_client():
    """Create a mock S3 client with buckets."""
    with mock_aws():
        client = boto3.client("s3", region_name="eu-central-2")
        client.create_bucket(
            Bucket="test-social-media-raw",
            CreateBucketConfiguration={"LocationConstraint": "eu-central-2"},
        )
        client.create_bucket(
            Bucket="test-social-media-processed",
            CreateBucketConfiguration={"LocationConstraint": "eu-central-2"},
        )
        client.create_bucket(
            Bucket="test-athena-results",
            CreateBucketConfiguration={"LocationConstraint": "eu-central-2"},
        )
        yield client


@pytest.fixture
def lambda_context():
    """Create a mock Lambda context."""
    context = MagicMock()
    context.function_name = "test-function"
    context.memory_limit_in_mb = 256
    context.invoked_function_arn = "arn:aws:lambda:eu-central-2:123456789012:function:test"
    context.aws_request_id = "test-request-id"
    context.get_remaining_time_in_millis = MagicMock(return_value=60000)
    return context
