################################################################################
# Social Media Dashboard - Variables
################################################################################

variable "aws_region" {
  description = "AWS region for deployment"
  type        = string
  default     = "eu-central-2"
}

variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "social-media-dashboard"
}

variable "environment" {
  description = "Environment (dev, staging, prod)"
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

################################################################################
# Firehose Configuration
################################################################################

variable "firehose_buffer_interval" {
  description = "Firehose buffer interval in seconds"
  type        = number
  default     = 60

  validation {
    condition     = var.firehose_buffer_interval >= 60 && var.firehose_buffer_interval <= 900
    error_message = "Buffer interval must be between 60 and 900 seconds."
  }
}

variable "firehose_buffer_size" {
  description = "Firehose buffer size in MB"
  type        = number
  default     = 5

  validation {
    condition     = var.firehose_buffer_size >= 1 && var.firehose_buffer_size <= 128
    error_message = "Buffer size must be between 1 and 128 MB."
  }
}

################################################################################
# Lambda Configuration
################################################################################

variable "lambda_memory_size" {
  description = "Memory size for Lambda functions (MB)"
  type        = number
  default     = 512

  validation {
    condition     = var.lambda_memory_size >= 128 && var.lambda_memory_size <= 10240
    error_message = "Memory must be between 128 and 10240 MB."
  }
}

variable "connector_schedule_expression" {
  description = "EventBridge schedule for social media connector"
  type        = string
  default     = "rate(5 minutes)"
}

variable "search_keywords" {
  description = "Comma-separated search keywords for social media connectors"
  type        = string
  default     = ""
}

variable "lambda_timeout" {
  description = "Timeout for Lambda functions (seconds)"
  type        = number
  default     = 120

  validation {
    condition     = var.lambda_timeout >= 1 && var.lambda_timeout <= 900
    error_message = "Timeout must be between 1 and 900 seconds."
  }
}
