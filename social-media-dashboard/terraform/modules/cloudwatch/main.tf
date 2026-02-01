################################################################################
# CloudWatch Monitoring Module
################################################################################

resource "aws_cloudwatch_dashboard" "sentiment" {
  dashboard_name = var.project_name

  dashboard_body = jsonencode({
    widgets = [
      {
        type   = "metric"
        x      = 0
        y      = 0
        width  = 12
        height = 6
        properties = {
          title   = "Firehose - Incoming Records"
          metrics = [
            ["AWS/Firehose", "IncomingRecords", "DeliveryStreamName", var.firehose_stream_name, { stat = "Sum", period = 300 }],
          ]
          region = data.aws_region.current.name
        }
      },
      {
        type   = "metric"
        x      = 12
        y      = 0
        width  = 12
        height = 6
        properties = {
          title   = "Firehose - Delivery to S3"
          metrics = [
            ["AWS/Firehose", "DeliveryToS3.Records", "DeliveryStreamName", var.firehose_stream_name, { stat = "Sum", period = 300 }],
            ["AWS/Firehose", "DeliveryToS3.Success", "DeliveryStreamName", var.firehose_stream_name, { stat = "Average", period = 300 }],
          ]
          region = data.aws_region.current.name
        }
      },
      {
        type   = "metric"
        x      = 0
        y      = 6
        width  = 24
        height = 6
        properties = {
          title = "Lambda - Function Metrics"
          metrics = [
            for name in var.lambda_function_names : [
              "AWS/Lambda", "Invocations", "FunctionName", name, { stat = "Sum", period = 300 }
            ]
          ]
          region = data.aws_region.current.name
        }
      },
      {
        type   = "metric"
        x      = 0
        y      = 12
        width  = 24
        height = 6
        properties = {
          title = "Lambda - Errors"
          metrics = [
            for name in var.lambda_function_names : [
              "AWS/Lambda", "Errors", "FunctionName", name, { stat = "Sum", period = 300 }
            ]
          ]
          region = data.aws_region.current.name
        }
      },
    ]
  })
}

data "aws_region" "current" {}

# Alarm for Firehose delivery failures
resource "aws_cloudwatch_metric_alarm" "firehose_delivery_failures" {
  alarm_name          = "${var.project_name}-firehose-delivery-failures"
  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = 2
  metric_name         = "DeliveryToS3.DataFreshness"
  namespace           = "AWS/Firehose"
  period              = 300
  statistic           = "Maximum"
  threshold           = 900  # 15 minutes
  alarm_description   = "Firehose delivery to S3 is delayed"

  dimensions = {
    DeliveryStreamName = var.firehose_stream_name
  }

  tags = var.tags
}
