output "secret_arn" {
  description = "ARN of the social media credentials secret"
  value       = aws_secretsmanager_secret.social_media.arn
}

output "secret_name" {
  description = "Name of the social media credentials secret"
  value       = aws_secretsmanager_secret.social_media.name
}
