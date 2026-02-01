variable "project_name" {
  description = "Project name for resource naming"
  type        = string
}

variable "connector_lambda_arn" {
  description = "ARN of the connector Lambda function"
  type        = string
}

variable "connector_lambda_function_name" {
  description = "Name of the connector Lambda function"
  type        = string
}

variable "schedule_expression" {
  description = "EventBridge schedule expression"
  type        = string
  default     = "rate(5 minutes)"
}

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "tags" {
  description = "Tags to apply to resources"
  type        = map(string)
  default     = {}
}
