"""Kinesis Data Firehose service for social media data ingestion."""

import json
from typing import TYPE_CHECKING

from aws_lambda_powertools import Logger

from src.common.clients import get_firehose_client
from src.common.config import get_settings
from src.common.exceptions import IngestionError
from src.common.models import SocialMediaPost

if TYPE_CHECKING:
    from mypy_boto3_firehose import FirehoseClient

logger = Logger()


class FirehoseService:
    """Service for Kinesis Data Firehose operations."""

    def __init__(self, client: "FirehoseClient | None" = None):
        self.client = client or get_firehose_client()
        self.settings = get_settings()

    def send_posts(self, posts: list[dict]) -> dict:
        """Send social media posts to Firehose.

        Args:
            posts: List of post dictionaries to ingest

        Returns:
            Dict with success and failure counts

        Raises:
            IngestionError: If the batch send fails
        """
        if not posts:
            return {"success_count": 0, "failure_count": 0}

        records = []
        for post_data in posts:
            try:
                post = SocialMediaPost(**post_data)
                records.append(post.to_firehose_record())
            except Exception as e:
                logger.warning(
                    "Skipping invalid post",
                    extra={"error": str(e), "post_id": post_data.get("post_id", "unknown")},
                )
                continue

        if not records:
            return {"success_count": 0, "failure_count": len(posts)}

        try:
            # Firehose supports batches up to 500 records
            batch_size = 500
            total_success = 0
            total_failure = 0

            for i in range(0, len(records), batch_size):
                batch = records[i : i + batch_size]
                response = self.client.put_record_batch(
                    DeliveryStreamName=self.settings.firehose_stream_name,
                    Records=batch,
                )

                failed = response.get("FailedPutCount", 0)
                total_success += len(batch) - failed
                total_failure += failed

                if failed > 0:
                    logger.warning(
                        "Some records failed to send",
                        extra={"failed_count": failed, "batch_index": i},
                    )

            return {"success_count": total_success, "failure_count": total_failure}

        except Exception as e:
            raise IngestionError(
                f"Failed to send {len(records)} records to Firehose",
                details={"error": str(e)},
            ) from e

    def send_single_post(self, post: SocialMediaPost) -> dict:
        """Send a single post to Firehose.

        Args:
            post: Social media post to send

        Returns:
            Firehose put record response

        Raises:
            IngestionError: If the send fails
        """
        try:
            response = self.client.put_record(
                DeliveryStreamName=self.settings.firehose_stream_name,
                Record=post.to_firehose_record(),
            )
            logger.debug(
                "Sent post to Firehose",
                extra={"post_id": post.post_id, "record_id": response.get("RecordId")},
            )
            return response
        except Exception as e:
            raise IngestionError(
                f"Failed to send post {post.post_id}",
                details={"error": str(e)},
            ) from e
