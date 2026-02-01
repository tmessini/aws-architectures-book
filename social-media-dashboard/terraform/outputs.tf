################################################################################
# Social Media Dashboard - Outputs
################################################################################

# Firehose Outputs
output "firehose_stream_name" {
  description = "Name of the Kinesis Firehose delivery stream"
  value       = module.kinesis_firehose.stream_name
}

output "firehose_stream_arn" {
  description = "ARN of the Kinesis Firehose delivery stream"
  value       = module.kinesis_firehose.stream_arn
}

# S3 Outputs
output "raw_bucket_name" {
  description = "Name of the raw data S3 bucket"
  value       = module.s3.raw_bucket_name
}

output "processed_bucket_name" {
  description = "Name of the processed data S3 bucket"
  value       = module.s3.processed_bucket_name
}

output "athena_results_bucket_name" {
  description = "Name of the Athena results S3 bucket"
  value       = module.s3.athena_results_bucket_name
}

# Glue Outputs
output "glue_database_name" {
  description = "Name of the Glue Data Catalog database"
  value       = module.glue.database_name
}

# Athena Outputs
output "athena_workgroup_name" {
  description = "Name of the Athena workgroup"
  value       = module.athena.workgroup_name
}

# Lambda Outputs
output "ingestion_function_name" {
  description = "Name of the ingestion Lambda function"
  value       = module.lambda.ingestion_function_name
}

output "sentiment_processor_function_name" {
  description = "Name of the sentiment processor Lambda function"
  value       = module.lambda.sentiment_processor_function_name
}

output "query_function_name" {
  description = "Name of the query Lambda function"
  value       = module.lambda.query_function_name
}

output "connector_function_name" {
  description = "Name of the connector Lambda function"
  value       = module.lambda.connector_function_name
}

# Secrets Manager
output "social_media_secrets_arn" {
  description = "ARN of the social media credentials secret"
  value       = module.secrets_manager.secret_arn
}

# EventBridge
output "connector_schedule_rule" {
  description = "Name of the EventBridge connector schedule rule"
  value       = module.eventbridge.rule_name
}

# CloudWatch Dashboard
output "cloudwatch_dashboard_url" {
  description = "URL to the CloudWatch dashboard"
  value       = module.cloudwatch.dashboard_url
}

# Useful Commands
output "useful_commands" {
  description = "Useful AWS CLI commands for testing"
  value = {
    test_ingestion      = "aws lambda invoke --function-name ${module.lambda.ingestion_function_name} --payload file://test-event.json response.json"
    view_firehose       = "aws firehose describe-delivery-stream --delivery-stream-name ${module.kinesis_firehose.stream_name}"
    query_athena        = "aws athena start-query-execution --query-string 'SELECT sentiment, COUNT(*) FROM sentiment_results GROUP BY sentiment' --work-group ${module.athena.workgroup_name}"
    list_processed_data = "aws s3 ls s3://${module.s3.processed_bucket_name}/sentiment-results/ --recursive"
  }
}
