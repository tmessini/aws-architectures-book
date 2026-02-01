"""S3 service for reading and writing social media data."""

import json
from datetime import datetime
from typing import TYPE_CHECKING

from aws_lambda_powertools import Logger

from src.common.clients import get_s3_client
from src.common.config import get_settings

if TYPE_CHECKING:
    from mypy_boto3_s3 import S3Client

logger = Logger()


class S3Service:
    """Service for S3 operations."""

    def __init__(self, client: "S3Client | None" = None):
        self.client = client or get_s3_client()
        self.settings = get_settings()

    def get_object(self, bucket: str, key: str) -> str:
        """Read object content from S3.

        Args:
            bucket: S3 bucket name
            key: S3 object key

        Returns:
            Object content as string
        """
        response = self.client.get_object(Bucket=bucket, Key=key)
        return response["Body"].read().decode("utf-8")

    def parse_newline_json(self, data: str) -> list[dict]:
        """Parse newline-delimited JSON data.

        Args:
            data: Newline-delimited JSON string

        Returns:
            List of parsed dictionaries
        """
        records = []
        for line in data.strip().split("\n"):
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as e:
                logger.warning(
                    "Skipping invalid JSON line",
                    extra={"error": str(e), "line_preview": line[:100]},
                )
        return records

    def write_sentiment_results(self, results: list[dict]) -> str:
        """Write sentiment results to the processed S3 bucket.

        Data is partitioned by date for efficient Athena querying.

        Args:
            results: List of sentiment result dictionaries

        Returns:
            S3 object key where data was written
        """
        now = datetime.utcnow()
        key = (
            f"sentiment-results/"
            f"year={now.year}/"
            f"month={now.month:02d}/"
            f"day={now.day:02d}/"
            f"hour={now.hour:02d}/"
            f"results-{now.strftime('%Y%m%dT%H%M%S')}.json"
        )

        # Write as newline-delimited JSON for Athena compatibility
        body = "\n".join(json.dumps(r) for r in results) + "\n"

        self.client.put_object(
            Bucket=self.settings.processed_bucket,
            Key=key,
            Body=body.encode("utf-8"),
            ContentType="application/json",
        )

        logger.info(
            "Wrote sentiment results to S3",
            extra={
                "bucket": self.settings.processed_bucket,
                "key": key,
                "record_count": len(results),
            },
        )

        return key
