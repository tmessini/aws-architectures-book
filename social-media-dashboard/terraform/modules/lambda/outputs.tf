output "ingestion_function_name" {
  description = "Name of the ingestion Lambda function"
  value       = aws_lambda_function.ingestion.function_name
}

output "ingestion_function_arn" {
  description = "ARN of the ingestion Lambda function"
  value       = aws_lambda_function.ingestion.arn
}

output "sentiment_processor_function_name" {
  description = "Name of the sentiment processor Lambda function"
  value       = aws_lambda_function.sentiment_processor.function_name
}

output "sentiment_processor_function_arn" {
  description = "ARN of the sentiment processor Lambda function"
  value       = aws_lambda_function.sentiment_processor.arn
}

output "query_function_name" {
  description = "Name of the query Lambda function"
  value       = aws_lambda_function.query.function_name
}

output "query_function_arn" {
  description = "ARN of the query Lambda function"
  value       = aws_lambda_function.query.arn
}

output "connector_function_name" {
  description = "Name of the connector Lambda function"
  value       = aws_lambda_function.connector.function_name
}

output "connector_function_arn" {
  description = "ARN of the connector Lambda function"
  value       = aws_lambda_function.connector.arn
}
