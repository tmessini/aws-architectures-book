"""Data models for the social media dashboard."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class SourcePlatform(str, Enum):
    """Social media platform source."""

    TWITTER = "twitter"
    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"
    LINKEDIN = "linkedin"
    YOUTUBE = "youtube"
    REDDIT = "reddit"
    TIKTOK = "tiktok"


class SentimentType(str, Enum):
    """Sentiment classification from Amazon Comprehend."""

    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    NEUTRAL = "NEUTRAL"
    MIXED = "MIXED"


class SocialMediaPost(BaseModel):
    """Raw social media post ingested from content streams."""

    post_id: str = Field(..., description="Unique post identifier")
    platform: SourcePlatform = Field(..., description="Source social media platform")
    content: str = Field(..., description="Raw text content of the post")
    author: str = Field(default="", description="Post author username")
    language: str = Field(default="unknown", description="Detected or declared language code")
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Post creation timestamp",
    )
    product_line: str = Field(default="", description="Associated product line")
    hashtags: list[str] = Field(default_factory=list, description="Hashtags in the post")
    engagement_count: int = Field(default=0, ge=0, description="Likes, shares, reactions count")
    url: str = Field(default="", description="Original post URL")

    def to_firehose_record(self) -> dict:
        """Convert to Kinesis Firehose record format."""
        return {
            "Data": self.model_dump_json().encode("utf-8") + b"\n",
        }


class TranslatedPost(BaseModel):
    """Post after translation to target language."""

    post_id: str = Field(..., description="Original post identifier")
    platform: SourcePlatform = Field(..., description="Source platform")
    original_content: str = Field(..., description="Original text content")
    translated_content: str = Field(..., description="Translated text content")
    source_language: str = Field(..., description="Detected source language code")
    target_language: str = Field(default="en", description="Target language code")
    timestamp: datetime = Field(..., description="Original post timestamp")
    product_line: str = Field(default="", description="Associated product line")
    hashtags: list[str] = Field(default_factory=list, description="Hashtags")
    engagement_count: int = Field(default=0, description="Engagement count")


class SentimentResult(BaseModel):
    """Sentiment analysis result from Amazon Comprehend."""

    post_id: str = Field(..., description="Post identifier")
    platform: str = Field(..., description="Source platform")
    original_content: str = Field(..., description="Original text")
    translated_content: str = Field(..., description="Translated text")
    source_language: str = Field(..., description="Source language")
    sentiment: SentimentType = Field(..., description="Detected sentiment")
    positive_score: float = Field(default=0.0, description="Positive confidence score")
    negative_score: float = Field(default=0.0, description="Negative confidence score")
    neutral_score: float = Field(default=0.0, description="Neutral confidence score")
    mixed_score: float = Field(default=0.0, description="Mixed confidence score")
    timestamp: datetime = Field(..., description="Post timestamp")
    product_line: str = Field(default="", description="Product line")
    hashtags: list[str] = Field(default_factory=list, description="Hashtags")
    engagement_count: int = Field(default=0, description="Engagement count")
    processed_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="When sentiment was analyzed",
    )

    def to_athena_record(self) -> dict:
        """Convert to Athena-compatible dict for S3 storage."""
        return {
            "post_id": self.post_id,
            "platform": self.platform,
            "original_content": self.original_content,
            "translated_content": self.translated_content,
            "source_language": self.source_language,
            "sentiment": self.sentiment.value,
            "positive_score": round(self.positive_score, 4),
            "negative_score": round(self.negative_score, 4),
            "neutral_score": round(self.neutral_score, 4),
            "mixed_score": round(self.mixed_score, 4),
            "timestamp": self.timestamp.isoformat(),
            "product_line": self.product_line,
            "hashtags": ",".join(self.hashtags),
            "engagement_count": self.engagement_count,
            "processed_at": self.processed_at.isoformat(),
        }
