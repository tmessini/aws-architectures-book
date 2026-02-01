variable "project_name" {
  description = "Project name for resource naming"
  type        = string
}

variable "firehose_stream_name" {
  description = "Name of the Firehose delivery stream"
  type        = string
}

variable "lambda_function_names" {
  description = "Names of Lambda functions to monitor"
  type        = list(string)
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
