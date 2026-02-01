"""Ingestion Lambda handler.

Receives social media posts from API Gateway and sends them
to Kinesis Data Firehose for delivery to S3.
"""

from aws_lambda_powertools import Logger, Metrics, Tracer
from aws_lambda_powertools.metrics import MetricUnit
from aws_lambda_powertools.utilities.typing import LambdaContext

from src.services.firehose_service import FirehoseService

logger = Logger()
tracer = Tracer()
metrics = Metrics()


@logger.inject_lambda_context
@tracer.capture_lambda_handler
@metrics.log_metrics(capture_cold_start_metric=True)
def handler(event: dict, context: LambdaContext) -> dict:
    """Lambda handler for social media post ingestion.

    Receives posts via API Gateway and sends them to Kinesis Data Firehose.
    Firehose delivers raw data to S3 for downstream processing.

    Args:
        event: API Gateway event with social media posts
        context: Lambda context

    Returns:
        API Gateway response with ingestion results
    """
    firehose_service = FirehoseService()

    import json

    try:
        body = json.loads(event.get("body", "{}"))
    except json.JSONDecodeError:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Invalid JSON body"}),
        }

    posts = body.get("posts", [])
    if not posts:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "No posts provided"}),
        }

    logger.info(
        "Ingesting social media posts",
        extra={"post_count": len(posts)},
    )

    result = firehose_service.send_posts(posts)

    metrics.add_metric(
        name="PostsIngested",
        unit=MetricUnit.Count,
        value=result["success_count"],
    )
    metrics.add_metric(
        name="PostsFailedIngestion",
        unit=MetricUnit.Count,
        value=result["failure_count"],
    )

    logger.info(
        "Ingestion completed",
        extra={
            "success_count": result["success_count"],
            "failure_count": result["failure_count"],
        },
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Posts ingested successfully",
            "success_count": result["success_count"],
            "failure_count": result["failure_count"],
        }),
    }
