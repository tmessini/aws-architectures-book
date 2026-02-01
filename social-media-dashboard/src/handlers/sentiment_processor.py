"""Sentiment processor Lambda handler.

Triggered by S3 events when new raw social media data lands.
Translates content using Amazon Translate, analyzes sentiment
using Amazon Comprehend, and writes enriched data back to S3
for Athena querying.
"""

import json

from aws_lambda_powertools import Logger, Metrics, Tracer
from aws_lambda_powertools.metrics import MetricUnit
from aws_lambda_powertools.utilities.typing import LambdaContext

from src.services.translate_service import TranslateService
from src.services.comprehend_service import ComprehendService
from src.services.s3_service import S3Service

logger = Logger()
tracer = Tracer()
metrics = Metrics()


@logger.inject_lambda_context
@tracer.capture_lambda_handler
@metrics.log_metrics(capture_cold_start_metric=True)
def handler(event: dict, context: LambdaContext) -> dict:
    """Lambda handler for sentiment processing.

    Triggered by S3 event when Firehose delivers new data.
    Translates content, extracts sentiment, writes enriched results.

    Args:
        event: S3 event with new object notifications
        context: Lambda context

    Returns:
        Response with processing results
    """
    translate_service = TranslateService()
    comprehend_service = ComprehendService()
    s3_service = S3Service()

    records = event.get("Records", [])
    if not records:
        logger.info("No S3 records to process")
        return {"statusCode": 200, "body": {"processed": 0}}

    total_posts = 0
    total_processed = 0
    sentiment_counts = {"POSITIVE": 0, "NEGATIVE": 0, "NEUTRAL": 0, "MIXED": 0}

    for record in records:
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]

        logger.info("Processing S3 object", extra={"bucket": bucket, "key": key})

        # Read raw posts from S3
        raw_data = s3_service.get_object(bucket, key)
        posts = s3_service.parse_newline_json(raw_data)
        total_posts += len(posts)

        if not posts:
            logger.warning("No valid posts in object", extra={"key": key})
            continue

        # Translate and analyze each post
        sentiment_results = []
        for post in posts:
            try:
                # Translate to English if not already
                translated = translate_service.translate_text(
                    text=post.get("content", ""),
                    source_language=post.get("language", "auto"),
                )

                # Analyze sentiment with Comprehend
                sentiment = comprehend_service.detect_sentiment(
                    text=translated["translated_text"],
                )

                result = {
                    "post_id": post.get("post_id", ""),
                    "platform": post.get("platform", ""),
                    "original_content": post.get("content", ""),
                    "translated_content": translated["translated_text"],
                    "source_language": translated["source_language"],
                    "sentiment": sentiment["sentiment"],
                    "positive_score": sentiment["scores"]["Positive"],
                    "negative_score": sentiment["scores"]["Negative"],
                    "neutral_score": sentiment["scores"]["Neutral"],
                    "mixed_score": sentiment["scores"]["Mixed"],
                    "timestamp": post.get("timestamp", ""),
                    "product_line": post.get("product_line", ""),
                    "hashtags": ",".join(post.get("hashtags", [])),
                    "engagement_count": post.get("engagement_count", 0),
                }

                sentiment_results.append(result)
                sentiment_counts[sentiment["sentiment"]] += 1
                total_processed += 1

            except Exception as e:
                logger.error(
                    "Failed to process post",
                    extra={
                        "post_id": post.get("post_id", "unknown"),
                        "error": str(e),
                    },
                )
                continue

        # Write enriched data to processed bucket
        if sentiment_results:
            s3_service.write_sentiment_results(sentiment_results)

    # Record metrics
    metrics.add_metric(
        name="PostsProcessed",
        unit=MetricUnit.Count,
        value=total_processed,
    )

    for sentiment_type, count in sentiment_counts.items():
        metrics.add_metric(
            name=f"Sentiment{sentiment_type.capitalize()}",
            unit=MetricUnit.Count,
            value=count,
        )

    logger.info(
        "Sentiment processing completed",
        extra={
            "total_posts": total_posts,
            "total_processed": total_processed,
            "sentiment_distribution": sentiment_counts,
        },
    )

    return {
        "statusCode": 200,
        "body": {
            "total_posts": total_posts,
            "processed": total_processed,
            "sentiment_distribution": sentiment_counts,
        },
    }
