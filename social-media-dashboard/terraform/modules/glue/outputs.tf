output "database_name" {
  description = "Name of the Glue database"
  value       = aws_glue_catalog_database.sentiment.name
}

output "table_name" {
  description = "Name of the Glue table"
  value       = aws_glue_catalog_table.sentiment_results.name
}
