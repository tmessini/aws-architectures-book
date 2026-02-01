"""Amazon Translate service for multilingual content translation."""

from typing import TYPE_CHECKING

from aws_lambda_powertools import Logger

from src.common.clients import get_translate_client
from src.common.config import get_settings
from src.common.exceptions import TranslationError

if TYPE_CHECKING:
    from mypy_boto3_translate import TranslateClient

logger = Logger()


class TranslateService:
    """Service for Amazon Translate operations."""

    def __init__(self, client: "TranslateClient | None" = None):
        self.client = client or get_translate_client()
        self.settings = get_settings()

    def translate_text(
        self,
        text: str,
        source_language: str = "auto",
        target_language: str | None = None,
    ) -> dict:
        """Translate text to the target language.

        Args:
            text: Text to translate
            source_language: Source language code (or 'auto' for detection)
            target_language: Target language code (defaults to settings)

        Returns:
            Dict with translated_text and source_language

        Raises:
            TranslationError: If translation fails
        """
        target = target_language or self.settings.target_language

        # Skip translation if already in target language
        if source_language == target:
            return {
                "translated_text": text,
                "source_language": source_language,
            }

        if not text or not text.strip():
            return {
                "translated_text": "",
                "source_language": source_language,
            }

        try:
            response = self.client.translate_text(
                Text=text[:5000],  # Translate API limit is 5000 bytes
                SourceLanguageCode=source_language,
                TargetLanguageCode=target,
            )

            detected_language = response.get("SourceLanguageCode", source_language)

            logger.debug(
                "Text translated",
                extra={
                    "source_language": detected_language,
                    "target_language": target,
                    "input_length": len(text),
                    "output_length": len(response["TranslatedText"]),
                },
            )

            return {
                "translated_text": response["TranslatedText"],
                "source_language": detected_language,
            }

        except Exception as e:
            raise TranslationError(
                f"Translation failed for text (length={len(text)})",
                details={"error": str(e), "source_language": source_language},
            ) from e

    def batch_translate(
        self,
        texts: list[str],
        source_language: str = "auto",
    ) -> list[dict]:
        """Translate multiple texts.

        Args:
            texts: List of texts to translate
            source_language: Source language code

        Returns:
            List of translation result dicts
        """
        results = []
        for text in texts:
            try:
                result = self.translate_text(text, source_language)
                results.append(result)
            except TranslationError as e:
                logger.error("Batch translation item failed", extra={"error": str(e)})
                results.append({
                    "translated_text": text,
                    "source_language": source_language,
                })
        return results
