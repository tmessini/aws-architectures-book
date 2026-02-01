################################################################################
# Kinesis Data Firehose Module
################################################################################

resource "aws_kinesis_firehose_delivery_stream" "social_media" {
  name        = "${var.project_name}-firehose"
  destination = "extended_s3"

  extended_s3_configuration {
    role_arn   = var.firehose_role_arn
    bucket_arn = var.raw_bucket_arn

    prefix              = "raw/year=!{timestamp:yyyy}/month=!{timestamp:MM}/day=!{timestamp:dd}/hour=!{timestamp:HH}/"
    error_output_prefix = "errors/year=!{timestamp:yyyy}/month=!{timestamp:MM}/day=!{timestamp:dd}/!{firehose:error-output-type}/"

    buffering_size     = var.buffer_size
    buffering_interval = var.buffer_interval
    compression_format = "UNCOMPRESSED"
  }

  tags = merge(var.tags, {
    Name = "${var.project_name}-firehose"
  })
}
