################################################################################
# Lambda Functions Module
################################################################################

# Lambda deployment package
data "archive_file" "lambda_package" {
  type        = "zip"
  source_dir  = "${path.module}/../../../src"
  output_path = "${path.module}/../../../dist/lambda.zip"
}

# Ingestion Function
resource "aws_lambda_function" "ingestion" {
  function_name = "${var.project_name}-ingestion"
  role          = var.lambda_role_arn
  handler       = "handlers.ingestion_handler.handler"
  runtime       = var.runtime
  memory_size   = var.memory_size
  timeout       = var.timeout

  filename         = data.archive_file.lambda_package.output_path
  source_code_hash = data.archive_file.lambda_package.output_base64sha256

  tracing_config {
    mode = "Active"
  }

  environment {
    variables = {
      ENVIRONMENT          = var.environment
      LOG_LEVEL            = "INFO"
      POWERTOOLS_SERVICE_NAME = var.project_name
      FIREHOSE_STREAM_NAME = var.firehose_stream_name
    }
  }

  tags = var.tags
}

# Sentiment Processor Function
resource "aws_lambda_function" "sentiment_processor" {
  function_name = "${var.project_name}-sentiment-processor"
  role          = var.lambda_role_arn
  handler       = "handlers.sentiment_processor.handler"
  runtime       = var.runtime
  memory_size   = 1024
  timeout       = 300

  filename         = data.archive_file.lambda_package.output_path
  source_code_hash = data.archive_file.lambda_package.output_base64sha256

  tracing_config {
    mode = "Active"
  }

  environment {
    variables = {
      ENVIRONMENT             = var.environment
      LOG_LEVEL               = "INFO"
      POWERTOOLS_SERVICE_NAME = var.project_name
      RAW_BUCKET              = var.raw_bucket_name
      PROCESSED_BUCKET        = var.processed_bucket_name
      TARGET_LANGUAGE         = "en"
      COMPREHEND_LANGUAGE     = "en"
    }
  }

  tags = var.tags
}

# S3 trigger for Sentiment Processor
resource "aws_lambda_permission" "s3_trigger" {
  statement_id  = "AllowS3Invoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.sentiment_processor.function_name
  principal     = "s3.amazonaws.com"
  source_arn    = var.raw_bucket_arn
}

resource "aws_s3_bucket_notification" "raw_bucket" {
  bucket = var.raw_bucket_name

  lambda_function {
    lambda_function_arn = aws_lambda_function.sentiment_processor.arn
    events              = ["s3:ObjectCreated:*"]
    filter_prefix       = "raw/"
  }

  depends_on = [aws_lambda_permission.s3_trigger]
}

# Query Function
resource "aws_lambda_function" "query" {
  function_name = "${var.project_name}-query"
  role          = var.lambda_role_arn
  handler       = "handlers.query_handler.handler"
  runtime       = var.runtime
  memory_size   = 256
  timeout       = 60

  filename         = data.archive_file.lambda_package.output_path
  source_code_hash = data.archive_file.lambda_package.output_base64sha256

  tracing_config {
    mode = "Active"
  }

  environment {
    variables = {
      ENVIRONMENT             = var.environment
      LOG_LEVEL               = "INFO"
      POWERTOOLS_SERVICE_NAME = var.project_name
      ATHENA_DATABASE         = var.athena_database
      ATHENA_RESULTS_BUCKET   = var.athena_results_bucket_name
      PROCESSED_BUCKET        = var.processed_bucket_name
    }
  }

  tags = var.tags
}

# Connector Function (EventBridge-scheduled)
resource "aws_lambda_function" "connector" {
  function_name = "${var.project_name}-connector"
  role          = var.lambda_role_arn
  handler       = "handlers.connector_handler.handler"
  runtime       = var.runtime
  memory_size   = 1024
  timeout       = 300

  filename         = data.archive_file.lambda_package.output_path
  source_code_hash = data.archive_file.lambda_package.output_base64sha256

  tracing_config {
    mode = "Active"
  }

  environment {
    variables = {
      ENVIRONMENT              = var.environment
      LOG_LEVEL                = "INFO"
      POWERTOOLS_SERVICE_NAME  = var.project_name
      FIREHOSE_STREAM_NAME     = var.firehose_stream_name
      SOCIAL_MEDIA_SECRETS_ARN = var.social_media_secrets_arn
      CONNECTOR_MAX_RESULTS    = "100"
      CONNECTOR_TIMEOUT        = "60"
      SEARCH_KEYWORDS          = var.search_keywords
    }
  }

  reserved_concurrent_executions = 1

  tags = var.tags
}
