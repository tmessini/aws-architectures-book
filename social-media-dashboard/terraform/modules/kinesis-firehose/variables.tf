variable "project_name" {
  description = "Project name for resource naming"
  type        = string
}

variable "raw_bucket_arn" {
  description = "ARN of the raw data S3 bucket"
  type        = string
}

variable "firehose_role_arn" {
  description = "ARN of the Firehose IAM role"
  type        = string
}

variable "buffer_interval" {
  description = "Buffer interval in seconds"
  type        = number
  default     = 60
}

variable "buffer_size" {
  description = "Buffer size in MB"
  type        = number
  default     = 5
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
