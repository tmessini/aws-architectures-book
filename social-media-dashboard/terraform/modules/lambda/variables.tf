variable "project_name" {
  description = "Project name for resource naming"
  type        = string
}

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "runtime" {
  description = "Lambda runtime"
  type        = string
  default     = "python3.12"
}

variable "memory_size" {
  description = "Lambda memory size in MB"
  type        = number
  default     = 512
}

variable "timeout" {
  description = "Lambda timeout in seconds"
  type        = number
  default     = 120
}

variable "lambda_role_arn" {
  description = "ARN of the Lambda IAM role"
  type        = string
}

variable "firehose_stream_name" {
  description = "Name of the Firehose delivery stream"
  type        = string
}

variable "raw_bucket_name" {
  description = "Name of the raw data S3 bucket"
  type        = string
}

variable "raw_bucket_arn" {
  description = "ARN of the raw data S3 bucket"
  type        = string
}

variable "processed_bucket_name" {
  description = "Name of the processed data S3 bucket"
  type        = string
}

variable "athena_database" {
  description = "Athena/Glue database name"
  type        = string
}

variable "athena_results_bucket_name" {
  description = "Name of the Athena results S3 bucket"
  type        = string
}

variable "social_media_secrets_arn" {
  description = "ARN of the Secrets Manager secret for social media credentials"
  type        = string
  default     = ""
}

variable "search_keywords" {
  description = "Comma-separated search keywords for social media connectors"
  type        = string
  default     = ""
}

variable "tags" {
  description = "Tags to apply to resources"
  type        = map(string)
  default     = {}
}
