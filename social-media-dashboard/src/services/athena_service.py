"""Amazon Athena service for querying sentiment data."""

import time
from typing import TYPE_CHECKING

from aws_lambda_powertools import Logger

from src.common.clients import get_athena_client
from src.common.config import get_settings

if TYPE_CHECKING:
    from mypy_boto3_athena import AthenaClient

logger = Logger()


class AthenaService:
    """Service for Amazon Athena query operations."""

    def __init__(self, client: "AthenaClient | None" = None):
        self.client = client or get_athena_client()
        self.settings = get_settings()

    def _execute_query(self, query: str) -> list[dict]:
        """Execute an Athena query and return results.

        Args:
            query: SQL query to execute

        Returns:
            List of result row dicts
        """
        response = self.client.start_query_execution(
            QueryString=query,
            QueryExecutionContext={"Database": self.settings.athena_database},
            ResultConfiguration={
                "OutputLocation": f"s3://{self.settings.athena_results_bucket}/query-results/",
            },
        )

        query_execution_id = response["QueryExecutionId"]

        # Wait for query to complete
        max_attempts = 60
        for _ in range(max_attempts):
            status_response = self.client.get_query_execution(
                QueryExecutionId=query_execution_id
            )
            state = status_response["QueryExecution"]["Status"]["State"]

            if state == "SUCCEEDED":
                break
            elif state in ("FAILED", "CANCELLED"):
                reason = status_response["QueryExecution"]["Status"].get(
                    "StateChangeReason", "Unknown"
                )
                raise RuntimeError(f"Query {state}: {reason}")

            time.sleep(1)
        else:
            raise RuntimeError("Query timed out after 60 seconds")

        # Fetch results
        result_response = self.client.get_query_results(
            QueryExecutionId=query_execution_id
        )

        rows = result_response["ResultSet"]["Rows"]
        if len(rows) < 2:
            return []

        # First row is headers
        headers = [col["VarCharValue"] for col in rows[0]["Data"]]
        results = []
        for row in rows[1:]:
            values = [col.get("VarCharValue", "") for col in row["Data"]]
            results.append(dict(zip(headers, values)))

        return results

    def get_sentiment_summary(
        self,
        product_line: str = "",
        platform: str = "",
        days: int = 30,
    ) -> dict:
        """Get overall sentiment summary.

        Args:
            product_line: Filter by product line
            platform: Filter by platform
            days: Number of days to look back

        Returns:
            Summary dict with sentiment distribution
        """
        where_clauses = [f"timestamp >= date_add('day', -{days}, current_date)"]
        if product_line:
            where_clauses.append(f"product_line = '{product_line}'")
        if platform:
            where_clauses.append(f"platform = '{platform}'")

        where = " AND ".join(where_clauses)

        query = f"""
            SELECT
                sentiment,
                COUNT(*) as count,
                ROUND(AVG(positive_score), 4) as avg_positive,
                ROUND(AVG(negative_score), 4) as avg_negative,
                ROUND(AVG(neutral_score), 4) as avg_neutral,
                SUM(engagement_count) as total_engagement
            FROM sentiment_results
            WHERE {where}
            GROUP BY sentiment
            ORDER BY count DESC
        """

        results = self._execute_query(query)
        return {"query_type": "summary", "days": days, "results": results}

    def get_sentiment_trend(
        self,
        product_line: str = "",
        platform: str = "",
        days: int = 30,
    ) -> dict:
        """Get sentiment trend over time.

        Args:
            product_line: Filter by product line
            platform: Filter by platform
            days: Number of days

        Returns:
            Trend data with daily sentiment counts
        """
        where_clauses = [f"timestamp >= date_add('day', -{days}, current_date)"]
        if product_line:
            where_clauses.append(f"product_line = '{product_line}'")
        if platform:
            where_clauses.append(f"platform = '{platform}'")

        where = " AND ".join(where_clauses)

        query = f"""
            SELECT
                DATE(timestamp) as date,
                sentiment,
                COUNT(*) as count,
                ROUND(AVG(positive_score), 4) as avg_positive_score
            FROM sentiment_results
            WHERE {where}
            GROUP BY DATE(timestamp), sentiment
            ORDER BY date, sentiment
        """

        results = self._execute_query(query)
        return {"query_type": "trend", "days": days, "results": results}

    def get_sentiment_by_platform(
        self,
        product_line: str = "",
        days: int = 30,
    ) -> dict:
        """Get sentiment breakdown by platform.

        Args:
            product_line: Filter by product line
            days: Number of days

        Returns:
            Sentiment distribution per platform
        """
        where_clauses = [f"timestamp >= date_add('day', -{days}, current_date)"]
        if product_line:
            where_clauses.append(f"product_line = '{product_line}'")

        where = " AND ".join(where_clauses)

        query = f"""
            SELECT
                platform,
                sentiment,
                COUNT(*) as count,
                SUM(engagement_count) as total_engagement
            FROM sentiment_results
            WHERE {where}
            GROUP BY platform, sentiment
            ORDER BY platform, count DESC
        """

        results = self._execute_query(query)
        return {"query_type": "by_platform", "days": days, "results": results}

    def get_sentiment_by_language(
        self,
        product_line: str = "",
        days: int = 30,
    ) -> dict:
        """Get sentiment breakdown by source language.

        Args:
            product_line: Filter by product line
            days: Number of days

        Returns:
            Sentiment distribution per source language
        """
        where_clauses = [f"timestamp >= date_add('day', -{days}, current_date)"]
        if product_line:
            where_clauses.append(f"product_line = '{product_line}'")

        where = " AND ".join(where_clauses)

        query = f"""
            SELECT
                source_language,
                sentiment,
                COUNT(*) as count,
                SUM(engagement_count) as total_engagement
            FROM sentiment_results
            WHERE {where}
            GROUP BY source_language, sentiment
            ORDER BY count DESC
        """

        results = self._execute_query(query)
        return {"query_type": "by_language", "days": days, "results": results}
