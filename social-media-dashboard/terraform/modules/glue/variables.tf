variable "project_name" {
  description = "Project name for resource naming"
  type        = string
}

variable "processed_bucket_name" {
  description = "Name of the processed data S3 bucket"
  type        = string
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
