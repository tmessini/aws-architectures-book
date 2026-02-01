variable "project_name" {
  description = "Project name for resource naming"
  type        = string
}

variable "athena_results_bucket_name" {
  description = "Name of the Athena results S3 bucket"
  type        = string
}

variable "database_name" {
  description = "Glue database name"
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
