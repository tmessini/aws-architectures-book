"""Unit tests for the Comprehend service."""

from unittest.mock import MagicMock

import pytest

from src.common.exceptions import SentimentAnalysisError
from src.services.comprehend_service import ComprehendService


class TestComprehendService:
    """Tests for ComprehendService."""

    def test_detect_sentiment_positive(self):
        """Test detecting positive sentiment."""
        mock_client = MagicMock()
        mock_client.detect_sentiment.return_value = {
            "Sentiment": "POSITIVE",
            "SentimentScore": {
                "Positive": 0.95,
                "Negative": 0.01,
                "Neutral": 0.03,
                "Mixed": 0.01,
            },
        }

        service = ComprehendService(client=mock_client)
        result = service.detect_sentiment("I love this product!")

        assert result["sentiment"] == "POSITIVE"
        assert result["scores"]["Positive"] == 0.95

    def test_detect_sentiment_negative(self):
        """Test detecting negative sentiment."""
        mock_client = MagicMock()
        mock_client.detect_sentiment.return_value = {
            "Sentiment": "NEGATIVE",
            "SentimentScore": {
                "Positive": 0.02,
                "Negative": 0.90,
                "Neutral": 0.05,
                "Mixed": 0.03,
            },
        }

        service = ComprehendService(client=mock_client)
        result = service.detect_sentiment("Terrible experience, avoid!")

        assert result["sentiment"] == "NEGATIVE"
        assert result["scores"]["Negative"] == 0.90

    def test_empty_text_returns_neutral(self):
        """Test that empty text returns neutral sentiment."""
        mock_client = MagicMock()
        service = ComprehendService(client=mock_client)
        result = service.detect_sentiment("")

        assert result["sentiment"] == "NEUTRAL"
        assert result["scores"]["Neutral"] == 1.0
        mock_client.detect_sentiment.assert_not_called()

    def test_detect_sentiment_error_raises(self):
        """Test that API errors raise SentimentAnalysisError."""
        mock_client = MagicMock()
        mock_client.detect_sentiment.side_effect = Exception("API Error")

        service = ComprehendService(client=mock_client)
        with pytest.raises(SentimentAnalysisError):
            service.detect_sentiment("Some text")

    def test_batch_detect_sentiment(self):
        """Test batch sentiment detection."""
        mock_client = MagicMock()
        mock_client.batch_detect_sentiment.return_value = {
            "ResultList": [
                {
                    "Index": 0,
                    "Sentiment": "POSITIVE",
                    "SentimentScore": {"Positive": 0.9, "Negative": 0.02, "Neutral": 0.05, "Mixed": 0.03},
                },
                {
                    "Index": 1,
                    "Sentiment": "NEGATIVE",
                    "SentimentScore": {"Positive": 0.05, "Negative": 0.85, "Neutral": 0.07, "Mixed": 0.03},
                },
            ],
            "ErrorList": [],
        }

        service = ComprehendService(client=mock_client)
        results = service.batch_detect_sentiment(["Great!", "Terrible!"])

        assert len(results) == 2
        assert results[0]["sentiment"] == "POSITIVE"
        assert results[1]["sentiment"] == "NEGATIVE"
