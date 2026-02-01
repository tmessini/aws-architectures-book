"""Query handler Lambda function.

Provides an API endpoint for querying sentiment data via Amazon Athena.
Used by Amazon QuickSight or direct API calls to retrieve dashboard data.
"""

import json

from aws_lambda_powertools import Logger, Metrics, Tracer
from aws_lambda_powertools.metrics import MetricUnit
from aws_lambda_powertools.utilities.typing import LambdaContext

from src.services.athena_service import AthenaService

logger = Logger()
tracer = Tracer()
metrics = Metrics()


@logger.inject_lambda_context
@tracer.capture_lambda_handler
@metrics.log_metrics(capture_cold_start_metric=True)
def handler(event: dict, context: LambdaContext) -> dict:
    """Lambda handler for querying sentiment data.

    Accepts query parameters and executes Athena queries against
    the processed sentiment data.

    Args:
        event: API Gateway event with query parameters
        context: Lambda context

    Returns:
        API Gateway response with query results
    """
    athena_service = AthenaService()

    params = event.get("queryStringParameters") or {}
    query_type = params.get("type", "summary")
    product_line = params.get("product_line", "")
    platform = params.get("platform", "")
    days = int(params.get("days", "30"))

    logger.info(
        "Processing query request",
        extra={
            "query_type": query_type,
            "product_line": product_line,
            "platform": platform,
            "days": days,
        },
    )

    try:
        if query_type == "summary":
            results = athena_service.get_sentiment_summary(
                product_line=product_line,
                platform=platform,
                days=days,
            )
        elif query_type == "trend":
            results = athena_service.get_sentiment_trend(
                product_line=product_line,
                platform=platform,
                days=days,
            )
        elif query_type == "by_platform":
            results = athena_service.get_sentiment_by_platform(
                product_line=product_line,
                days=days,
            )
        elif query_type == "by_language":
            results = athena_service.get_sentiment_by_language(
                product_line=product_line,
                days=days,
            )
        else:
            return {
                "statusCode": 400,
                "body": json.dumps({
                    "error": f"Unknown query type: {query_type}",
                    "valid_types": ["summary", "trend", "by_platform", "by_language"],
                }),
            }

        metrics.add_metric(
            name="QueriesExecuted",
            unit=MetricUnit.Count,
            value=1,
        )

        return {
            "statusCode": 200,
            "body": json.dumps(results, default=str),
        }

    except Exception as e:
        logger.error("Query execution failed", extra={"error": str(e)})
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Query execution failed", "details": str(e)}),
        }
