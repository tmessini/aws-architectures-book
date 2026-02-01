"""Amazon Comprehend service for sentiment analysis."""

from typing import TYPE_CHECKING

from aws_lambda_powertools import Logger

from src.common.clients import get_comprehend_client
from src.common.config import get_settings
from src.common.exceptions import SentimentAnalysisError

if TYPE_CHECKING:
    from mypy_boto3_comprehend import ComprehendClient

logger = Logger()


class ComprehendService:
    """Service for Amazon Comprehend sentiment operations."""

    def __init__(self, client: "ComprehendClient | None" = None):
        self.client = client or get_comprehend_client()
        self.settings = get_settings()

    def detect_sentiment(self, text: str, language: str | None = None) -> dict:
        """Detect sentiment of text using Amazon Comprehend.

        Args:
            text: Text to analyze (must be in a supported language)
            language: Language code (defaults to settings)

        Returns:
            Dict with sentiment and confidence scores

        Raises:
            SentimentAnalysisError: If sentiment detection fails
        """
        lang = language or self.settings.comprehend_language

        if not text or not text.strip():
            return {
                "sentiment": "NEUTRAL",
                "scores": {
                    "Positive": 0.0,
                    "Negative": 0.0,
                    "Neutral": 1.0,
                    "Mixed": 0.0,
                },
            }

        try:
            response = self.client.detect_sentiment(
                Text=text[:5000],  # Comprehend limit
                LanguageCode=lang,
            )

            sentiment = response["Sentiment"]
            scores = response["SentimentScore"]

            logger.debug(
                "Sentiment detected",
                extra={
                    "sentiment": sentiment,
                    "positive": round(scores.get("Positive", 0), 4),
                    "negative": round(scores.get("Negative", 0), 4),
                    "neutral": round(scores.get("Neutral", 0), 4),
                    "mixed": round(scores.get("Mixed", 0), 4),
                },
            )

            return {
                "sentiment": sentiment,
                "scores": scores,
            }

        except Exception as e:
            raise SentimentAnalysisError(
                f"Sentiment detection failed for text (length={len(text)})",
                details={"error": str(e), "language": lang},
            ) from e

    def batch_detect_sentiment(
        self,
        texts: list[str],
        language: str | None = None,
    ) -> list[dict]:
        """Detect sentiment for multiple texts in a batch.

        Amazon Comprehend supports up to 25 documents per batch.

        Args:
            texts: List of texts to analyze
            language: Language code

        Returns:
            List of sentiment result dicts
        """
        lang = language or self.settings.comprehend_language
        results = []
        batch_size = 25  # Comprehend batch limit

        for i in range(0, len(texts), batch_size):
            batch = texts[i : i + batch_size]
            # Filter out empty texts
            valid_batch = [t[:5000] for t in batch if t and t.strip()]

            if not valid_batch:
                results.extend([{
                    "sentiment": "NEUTRAL",
                    "scores": {"Positive": 0, "Negative": 0, "Neutral": 1, "Mixed": 0},
                }] * len(batch))
                continue

            try:
                response = self.client.batch_detect_sentiment(
                    TextList=valid_batch,
                    LanguageCode=lang,
                )

                for result in response.get("ResultList", []):
                    results.append({
                        "sentiment": result["Sentiment"],
                        "scores": result["SentimentScore"],
                    })

                for error in response.get("ErrorList", []):
                    logger.error(
                        "Batch sentiment error",
                        extra={"index": error.get("Index"), "error": error.get("ErrorMessage")},
                    )
                    results.append({
                        "sentiment": "NEUTRAL",
                        "scores": {"Positive": 0, "Negative": 0, "Neutral": 1, "Mixed": 0},
                    })

            except Exception as e:
                raise SentimentAnalysisError(
                    f"Batch sentiment detection failed for {len(valid_batch)} texts",
                    details={"error": str(e)},
                ) from e

        return results
