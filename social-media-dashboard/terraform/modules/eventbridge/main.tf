################################################################################
# EventBridge Module - Scheduled Connector Trigger
################################################################################

resource "aws_cloudwatch_event_rule" "connector_schedule" {
  name                = "${var.project_name}-connector-schedule"
  description         = "Triggers social media connector Lambda every 5 minutes"
  schedule_expression = var.schedule_expression

  tags = var.tags
}

resource "aws_cloudwatch_event_target" "connector" {
  rule      = aws_cloudwatch_event_rule.connector_schedule.name
  target_id = "connector-lambda"
  arn       = var.connector_lambda_arn
}

resource "aws_lambda_permission" "eventbridge" {
  statement_id  = "AllowEventBridgeInvoke"
  action        = "lambda:InvokeFunction"
  function_name = var.connector_lambda_function_name
  principal     = "events.amazonaws.com"
  source_arn    = aws_cloudwatch_event_rule.connector_schedule.arn
}
