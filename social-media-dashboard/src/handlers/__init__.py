"""Lambda handlers for the social media dashboard."""

from .ingestion_handler import handler as ingestion_handler
from .sentiment_processor import handler as sentiment_processor_handler
from .query_handler import handler as query_handler
from .connector_handler import handler as connector_handler

__all__ = [
    "ingestion_handler",
    "sentiment_processor_handler",
    "query_handler",
    "connector_handler",
]
