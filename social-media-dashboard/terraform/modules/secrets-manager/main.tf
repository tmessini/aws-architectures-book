################################################################################
# Secrets Manager Module
################################################################################

resource "aws_secretsmanager_secret" "social_media" {
  name                    = "${var.project_name}/social-media-credentials"
  description             = "API credentials for social media platform connectors"
  recovery_window_in_days = 7

  tags = var.tags
}

resource "aws_secretsmanager_secret_version" "social_media" {
  secret_id = aws_secretsmanager_secret.social_media.id

  # Placeholder - populate with real credentials after deployment
  secret_string = jsonencode({
    twitter = {
      bearer_token = "REPLACE_ME"
    }
    facebook = {
      access_token = "REPLACE_ME"
      page_id      = "REPLACE_ME"
    }
    instagram = {
      access_token = "REPLACE_ME"
      user_id      = "REPLACE_ME"
    }
    linkedin = {
      access_token    = "REPLACE_ME"
      organization_id = "REPLACE_ME"
    }
    youtube = {
      api_key = "REPLACE_ME"
    }
    reddit = {
      client_id     = "REPLACE_ME"
      client_secret = "REPLACE_ME"
      username      = "REPLACE_ME"
      password      = "REPLACE_ME"
    }
    tiktok = {
      access_token = "REPLACE_ME"
    }
  })

  lifecycle {
    ignore_changes = [secret_string]
  }
}
