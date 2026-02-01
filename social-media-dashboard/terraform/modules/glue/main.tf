################################################################################
# AWS Glue Data Catalog Module
################################################################################

resource "aws_glue_catalog_database" "sentiment" {
  name        = replace("${var.project_name}_db", "-", "_")
  description = "Social media sentiment analysis data catalog"

  tags = var.tags
}

resource "aws_glue_catalog_table" "sentiment_results" {
  name          = "sentiment_results"
  database_name = aws_glue_catalog_database.sentiment.name
  description   = "Enriched social media posts with sentiment analysis"
  table_type    = "EXTERNAL_TABLE"

  parameters = {
    classification  = "json"
    compressionType = "none"
  }

  storage_descriptor {
    location      = "s3://${var.processed_bucket_name}/sentiment-results/"
    input_format  = "org.apache.hadoop.mapred.TextInputFormat"
    output_format = "org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat"

    ser_de_info {
      serialization_library = "org.openx.data.jsonserde.JsonSerDe"
    }

    columns {
      name = "post_id"
      type = "string"
    }

    columns {
      name = "platform"
      type = "string"
    }

    columns {
      name = "original_content"
      type = "string"
    }

    columns {
      name = "translated_content"
      type = "string"
    }

    columns {
      name = "source_language"
      type = "string"
    }

    columns {
      name = "sentiment"
      type = "string"
    }

    columns {
      name = "positive_score"
      type = "double"
    }

    columns {
      name = "negative_score"
      type = "double"
    }

    columns {
      name = "neutral_score"
      type = "double"
    }

    columns {
      name = "mixed_score"
      type = "double"
    }

    columns {
      name = "timestamp"
      type = "string"
    }

    columns {
      name = "product_line"
      type = "string"
    }

    columns {
      name = "hashtags"
      type = "string"
    }

    columns {
      name = "engagement_count"
      type = "int"
    }

    columns {
      name = "processed_at"
      type = "string"
    }
  }

  partition_keys {
    name = "year"
    type = "string"
  }

  partition_keys {
    name = "month"
    type = "string"
  }

  partition_keys {
    name = "day"
    type = "string"
  }

  partition_keys {
    name = "hour"
    type = "string"
  }
}
