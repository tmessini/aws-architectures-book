"""EventBridge-scheduled Lambda handler for social media connector orchestration."""

from concurrent.futures import ThreadPoolExecutor, as_completed

from aws_lambda_powertools import Logger, Metrics, Tracer
from aws_lambda_powertools.metrics import MetricUnit
from aws_lambda_powertools.utilities.typing import LambdaContext

from src.common.config import get_settings
from src.common.exceptions import ConnectorError, RateLimitError, AuthenticationError
from src.connectors import CONNECTOR_REGISTRY
from src.services.firehose_service import FirehoseService
from src.services.secrets_service import SecretsService

logger = Logger()
tracer = Tracer()
metrics = Metrics(namespace="SocialMediaDashboard")


def _fetch_platform(
    platform_name: str,
    connector_class: type,
    credentials: dict,
    search_keywords: list[str],
    max_results: int,
) -> dict:
    """Fetch posts from a single platform.

    Args:
        platform_name: Platform identifier.
        connector_class: Connector class to instantiate.
        credentials: Platform API credentials.
        search_keywords: Keywords to search for.
        max_results: Maximum posts to fetch.

    Returns:
        Dict with platform, posts list, and error info.
    """
    try:
        connector = connector_class(credentials=credentials, search_keywords=search_keywords)
        posts = connector.fetch_recent_posts(max_results=max_results)
        return {
            "platform": platform_name,
            "posts": [post.model_dump() for post in posts],
            "count": len(posts),
            "error": None,
        }
    except RateLimitError as e:
        logger.warning("Rate limit hit", extra={"platform": platform_name, "error": str(e)})
        return {"platform": platform_name, "posts": [], "count": 0, "error": f"rate_limit: {e.message}"}
    except AuthenticationError as e:
        logger.error("Authentication failed", extra={"platform": platform_name, "error": str(e)})
        return {"platform": platform_name, "posts": [], "count": 0, "error": f"auth_error: {e.message}"}
    except ConnectorError as e:
        logger.error("Connector error", extra={"platform": platform_name, "error": str(e)})
        return {"platform": platform_name, "posts": [], "count": 0, "error": f"connector_error: {e.message}"}
    except Exception as e:
        logger.exception("Unexpected error", extra={"platform": platform_name})
        return {"platform": platform_name, "posts": [], "count": 0, "error": f"unexpected: {str(e)}"}


@logger.inject_lambda_context
@tracer.capture_lambda_handler
@metrics.log_metrics(capture_cold_start_metric=True)
def handler(event: dict, context: LambdaContext) -> dict:
    """Orchestrate social media connectors to fetch and ingest posts.

    Triggered by EventBridge on a schedule (e.g. every 5 minutes).
    Fetches posts from all configured platforms in parallel and sends
    them to Kinesis Firehose via the existing ingestion pipeline.

    Args:
        event: EventBridge scheduled event.
        context: Lambda context.

    Returns:
        Summary of fetched and ingested posts per platform.
    """
    settings = get_settings()

    # Load credentials from Secrets Manager
    secrets_service = SecretsService()
    all_credentials = secrets_service.get_all_credentials()

    search_keywords = settings.search_keywords
    max_results = settings.connector_max_results

    logger.info(
        "Starting connector orchestration",
        extra={
            "configured_platforms": list(all_credentials.keys()),
            "search_keywords": search_keywords,
            "max_results": max_results,
        },
    )

    # Run connectors in parallel
    results = []
    with ThreadPoolExecutor(max_workers=7) as executor:
        futures = {}
        for platform_name, connector_class in CONNECTOR_REGISTRY.items():
            creds = all_credentials.get(platform_name)
            if not creds:
                logger.info("No credentials for platform, skipping", extra={"platform": platform_name})
                continue

            future = executor.submit(
                _fetch_platform,
                platform_name,
                connector_class,
                creds,
                search_keywords,
                max_results,
            )
            futures[future] = platform_name

        for future in as_completed(futures):
            result = future.result()
            results.append(result)

    # Aggregate all posts and send to Firehose
    all_posts = []
    platform_summary = {}

    for result in results:
        platform_name = result["platform"]
        platform_summary[platform_name] = {
            "fetched": result["count"],
            "error": result["error"],
        }

        if result["posts"]:
            all_posts.extend(result["posts"])

        # Record metrics per platform
        metrics.add_metric(
            name=f"PostsFetched_{platform_name}",
            unit=MetricUnit.Count,
            value=result["count"],
        )
        if result["error"]:
            metrics.add_metric(
                name=f"ConnectorErrors_{platform_name}",
                unit=MetricUnit.Count,
                value=1,
            )

    # Send all posts to Firehose
    ingestion_result = {"success_count": 0, "failure_count": 0}
    if all_posts:
        firehose_service = FirehoseService()
        ingestion_result = firehose_service.send_posts(all_posts)

        metrics.add_metric(name="TotalPostsIngested", unit=MetricUnit.Count, value=ingestion_result["success_count"])

    logger.info(
        "Connector orchestration complete",
        extra={
            "total_fetched": len(all_posts),
            "ingested": ingestion_result["success_count"],
            "failed": ingestion_result["failure_count"],
            "platform_summary": platform_summary,
        },
    )

    return {
        "statusCode": 200,
        "body": {
            "total_fetched": len(all_posts),
            "ingested": ingestion_result["success_count"],
            "failed": ingestion_result["failure_count"],
            "platforms": platform_summary,
        },
    }
