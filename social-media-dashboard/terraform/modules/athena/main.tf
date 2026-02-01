################################################################################
# Amazon Athena Module
################################################################################

resource "aws_athena_workgroup" "sentiment" {
  name        = var.project_name
  description = "Workgroup for social media sentiment queries"
  state       = "ENABLED"

  configuration {
    result_configuration {
      output_location = "s3://${var.athena_results_bucket_name}/query-results/"

      encryption_configuration {
        encryption_option = "SSE_S3"
      }
    }

    enforce_workgroup_configuration    = true
    publish_cloudwatch_metrics_enabled = true
    bytes_scanned_cutoff_per_query     = 10737418240 # 10 GB
  }

  tags = var.tags
}

resource "aws_athena_named_query" "sentiment_summary" {
  name      = "${var.project_name}-sentiment-summary"
  database  = var.database_name
  workgroup = aws_athena_workgroup.sentiment.name
  query     = <<-EOT
    SELECT
        sentiment,
        COUNT(*) as count,
        ROUND(AVG(positive_score), 4) as avg_positive,
        ROUND(AVG(negative_score), 4) as avg_negative,
        SUM(engagement_count) as total_engagement
    FROM sentiment_results
    WHERE timestamp >= date_add('day', -30, current_date)
    GROUP BY sentiment
    ORDER BY count DESC;
  EOT
}

resource "aws_athena_named_query" "sentiment_by_platform" {
  name      = "${var.project_name}-sentiment-by-platform"
  database  = var.database_name
  workgroup = aws_athena_workgroup.sentiment.name
  query     = <<-EOT
    SELECT
        platform,
        sentiment,
        COUNT(*) as count,
        SUM(engagement_count) as total_engagement
    FROM sentiment_results
    WHERE timestamp >= date_add('day', -30, current_date)
    GROUP BY platform, sentiment
    ORDER BY platform, count DESC;
  EOT
}
