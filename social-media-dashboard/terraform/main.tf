################################################################################
# Social Media Dashboard - Main Terraform Configuration
################################################################################

terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    archive = {
      source  = "hashicorp/archive"
      version = "~> 2.4"
    }
  }

  # Uncomment for remote state
  # backend "s3" {
  #   bucket         = "terraform-state-social-media-dashboard"
  #   key            = "social-media/terraform.tfstate"
  #   region         = "eu-central-2"
  #   encrypt        = true
  #   dynamodb_table = "terraform-locks"
  # }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = local.common_tags
  }
}

################################################################################
# Local Variables
################################################################################

locals {
  project_name = "${var.project_name}-${var.environment}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "terraform"
    Application = "social-media-dashboard"
  }
}

################################################################################
# Data Sources
################################################################################

data "aws_caller_identity" "current" {}
data "aws_region" "current" {}

################################################################################
# S3 Buckets
################################################################################

module "s3" {
  source = "./modules/s3"

  project_name = local.project_name
  environment  = var.environment
  account_id   = data.aws_caller_identity.current.account_id

  tags = local.common_tags
}

################################################################################
# IAM Roles and Policies
################################################################################

module "secrets_manager" {
  source = "./modules/secrets-manager"

  project_name = local.project_name
  environment  = var.environment

  tags = local.common_tags
}

module "iam" {
  source = "./modules/iam"

  project_name              = local.project_name
  raw_bucket_arn            = module.s3.raw_bucket_arn
  processed_bucket_arn      = module.s3.processed_bucket_arn
  athena_results_bucket_arn = module.s3.athena_results_bucket_arn
  social_media_secrets_arn  = module.secrets_manager.secret_arn
  environment               = var.environment

  tags = local.common_tags
}

################################################################################
# Kinesis Data Firehose
################################################################################

module "kinesis_firehose" {
  source = "./modules/kinesis-firehose"

  project_name       = local.project_name
  raw_bucket_arn     = module.s3.raw_bucket_arn
  firehose_role_arn  = module.iam.firehose_role_arn
  buffer_interval    = var.firehose_buffer_interval
  buffer_size        = var.firehose_buffer_size
  environment        = var.environment

  tags = local.common_tags
}

################################################################################
# Lambda Functions
################################################################################

module "lambda" {
  source = "./modules/lambda"

  project_name = local.project_name
  environment  = var.environment

  # Lambda configuration
  runtime     = "python3.12"
  memory_size = var.lambda_memory_size
  timeout     = var.lambda_timeout

  # IAM roles
  lambda_role_arn = module.iam.lambda_role_arn

  # Resource references
  firehose_stream_name       = module.kinesis_firehose.stream_name
  raw_bucket_name            = module.s3.raw_bucket_name
  raw_bucket_arn             = module.s3.raw_bucket_arn
  processed_bucket_name      = module.s3.processed_bucket_name
  athena_database            = module.glue.database_name
  athena_results_bucket_name = module.s3.athena_results_bucket_name
  social_media_secrets_arn   = module.secrets_manager.secret_arn
  search_keywords            = var.search_keywords

  tags = local.common_tags
}

################################################################################
# AWS Glue Data Catalog
################################################################################

module "glue" {
  source = "./modules/glue"

  project_name          = local.project_name
  processed_bucket_name = module.s3.processed_bucket_name
  environment           = var.environment

  tags = local.common_tags
}

################################################################################
# Amazon Athena
################################################################################

module "athena" {
  source = "./modules/athena"

  project_name               = local.project_name
  athena_results_bucket_name = module.s3.athena_results_bucket_name
  database_name              = module.glue.database_name
  environment                = var.environment

  tags = local.common_tags
}

################################################################################
# CloudWatch Monitoring
################################################################################

################################################################################
# EventBridge - Connector Schedule
################################################################################

module "eventbridge" {
  source = "./modules/eventbridge"

  project_name                   = local.project_name
  connector_lambda_arn           = module.lambda.connector_function_arn
  connector_lambda_function_name = module.lambda.connector_function_name
  schedule_expression            = var.connector_schedule_expression
  environment                    = var.environment

  tags = local.common_tags
}

################################################################################
# CloudWatch Monitoring
################################################################################

module "cloudwatch" {
  source = "./modules/cloudwatch"

  project_name        = local.project_name
  firehose_stream_name = module.kinesis_firehose.stream_name
  lambda_function_names = [
    module.lambda.ingestion_function_name,
    module.lambda.sentiment_processor_function_name,
    module.lambda.query_function_name,
    module.lambda.connector_function_name,
  ]
  environment = var.environment

  tags = local.common_tags
}
