"""Unit tests for data models."""

import json
from datetime import datetime

import pytest

from src.common.models import (
    SentimentResult,
    SentimentType,
    SocialMediaPost,
    SourcePlatform,
    TranslatedPost,
)


class TestSocialMediaPost:
    """Tests for SocialMediaPost model."""

    def test_create_valid_post(self):
        """Test creating a valid social media post."""
        post = SocialMediaPost(
            post_id="POST-001",
            platform=SourcePlatform.TWITTER,
            content="Great product!",
        )

        assert post.post_id == "POST-001"
        assert post.platform == SourcePlatform.TWITTER
        assert post.content == "Great product!"
        assert post.language == "unknown"
        assert post.engagement_count == 0

    def test_post_with_all_fields(self):
        """Test post with all fields specified."""
        timestamp = datetime(2024, 6, 15, 10, 30, 0)
        post = SocialMediaPost(
            post_id="POST-002",
            platform=SourcePlatform.FACEBOOK,
            content="Tolles Produkt!",
            author="user123",
            language="de",
            timestamp=timestamp,
            product_line="widget-pro",
            hashtags=["#widget", "#pro"],
            engagement_count=250,
            url="https://facebook.com/post/123",
        )

        assert post.language == "de"
        assert post.product_line == "widget-pro"
        assert len(post.hashtags) == 2
        assert post.engagement_count == 250

    def test_engagement_count_validation(self):
        """Test engagement count must be non-negative."""
        with pytest.raises(ValueError):
            SocialMediaPost(
                post_id="POST-001",
                platform=SourcePlatform.TWITTER,
                content="Test",
                engagement_count=-1,
            )

    def test_to_firehose_record(self):
        """Test converting to Firehose record format."""
        post = SocialMediaPost(
            post_id="POST-001",
            platform=SourcePlatform.TWITTER,
            content="Great product!",
        )

        record = post.to_firehose_record()

        assert "Data" in record
        assert isinstance(record["Data"], bytes)
        assert record["Data"].endswith(b"\n")

        # Verify data can be parsed back
        data = json.loads(record["Data"].decode("utf-8").strip())
        assert data["post_id"] == "POST-001"
        assert data["platform"] == "twitter"

    def test_platform_enum_values(self):
        """Test all platform enum values."""
        platforms = [
            SourcePlatform.TWITTER,
            SourcePlatform.FACEBOOK,
            SourcePlatform.INSTAGRAM,
            SourcePlatform.LINKEDIN,
            SourcePlatform.YOUTUBE,
            SourcePlatform.REDDIT,
            SourcePlatform.TIKTOK,
        ]
        assert len(platforms) == 7


class TestTranslatedPost:
    """Tests for TranslatedPost model."""

    def test_create_translated_post(self):
        """Test creating a translated post."""
        post = TranslatedPost(
            post_id="POST-001",
            platform=SourcePlatform.TWITTER,
            original_content="Tolles Produkt!",
            translated_content="Great product!",
            source_language="de",
            target_language="en",
            timestamp=datetime(2024, 6, 15, 10, 30, 0),
        )

        assert post.original_content == "Tolles Produkt!"
        assert post.translated_content == "Great product!"
        assert post.source_language == "de"


class TestSentimentResult:
    """Tests for SentimentResult model."""

    def test_create_sentiment_result(self):
        """Test creating a sentiment result."""
        result = SentimentResult(
            post_id="POST-001",
            platform="twitter",
            original_content="Great product!",
            translated_content="Great product!",
            source_language="en",
            sentiment=SentimentType.POSITIVE,
            positive_score=0.95,
            negative_score=0.01,
            neutral_score=0.03,
            mixed_score=0.01,
            timestamp=datetime(2024, 6, 15, 10, 30, 0),
            product_line="widget-pro",
        )

        assert result.sentiment == SentimentType.POSITIVE
        assert result.positive_score == 0.95

    def test_to_athena_record(self):
        """Test converting to Athena-compatible dict."""
        result = SentimentResult(
            post_id="POST-001",
            platform="twitter",
            original_content="Great product!",
            translated_content="Great product!",
            source_language="en",
            sentiment=SentimentType.POSITIVE,
            positive_score=0.95,
            negative_score=0.01,
            neutral_score=0.03,
            mixed_score=0.01,
            timestamp=datetime(2024, 6, 15, 10, 30, 0),
            product_line="widget-pro",
            hashtags=["#widget", "#great"],
            engagement_count=100,
        )

        record = result.to_athena_record()

        assert record["post_id"] == "POST-001"
        assert record["sentiment"] == "POSITIVE"
        assert record["positive_score"] == 0.95
        assert record["hashtags"] == "#widget,#great"
        assert record["engagement_count"] == 100

    def test_sentiment_enum_values(self):
        """Test all sentiment enum values."""
        sentiments = [
            SentimentType.POSITIVE,
            SentimentType.NEGATIVE,
            SentimentType.NEUTRAL,
            SentimentType.MIXED,
        ]
        assert len(sentiments) == 4
