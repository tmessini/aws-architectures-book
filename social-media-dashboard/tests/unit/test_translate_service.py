"""Unit tests for the Translate service."""

from unittest.mock import MagicMock, patch

import pytest

from src.common.exceptions import TranslationError
from src.services.translate_service import TranslateService


class TestTranslateService:
    """Tests for TranslateService."""

    def test_translate_text_success(self):
        """Test successful text translation."""
        mock_client = MagicMock()
        mock_client.translate_text.return_value = {
            "TranslatedText": "Great product!",
            "SourceLanguageCode": "de",
            "TargetLanguageCode": "en",
        }

        service = TranslateService(client=mock_client)
        result = service.translate_text("Tolles Produkt!", source_language="de")

        assert result["translated_text"] == "Great product!"
        assert result["source_language"] == "de"

    def test_skip_translation_same_language(self):
        """Test that translation is skipped when source equals target."""
        mock_client = MagicMock()
        service = TranslateService(client=mock_client)
        result = service.translate_text("Already English", source_language="en")

        assert result["translated_text"] == "Already English"
        mock_client.translate_text.assert_not_called()

    def test_empty_text_returns_empty(self):
        """Test that empty text returns empty result."""
        mock_client = MagicMock()
        service = TranslateService(client=mock_client)
        result = service.translate_text("", source_language="de")

        assert result["translated_text"] == ""
        mock_client.translate_text.assert_not_called()

    def test_translate_text_error_raises(self):
        """Test that API errors raise TranslationError."""
        mock_client = MagicMock()
        mock_client.translate_text.side_effect = Exception("API Error")

        service = TranslateService(client=mock_client)
        with pytest.raises(TranslationError):
            service.translate_text("Some text", source_language="de")

    def test_batch_translate(self):
        """Test batch translation of multiple texts."""
        mock_client = MagicMock()
        mock_client.translate_text.return_value = {
            "TranslatedText": "Translated",
            "SourceLanguageCode": "de",
            "TargetLanguageCode": "en",
        }

        service = TranslateService(client=mock_client)
        results = service.batch_translate(["Text 1", "Text 2"], source_language="de")

        assert len(results) == 2
        assert all(r["translated_text"] == "Translated" for r in results)
