# Social Media Dashboard - Business Logic Documentation

This document describes the business logic, data flows, and processing rules for the NLP-Powered Social Media Sentiment Dashboard.

## Table of Contents

1. [System Overview](#system-overview)
2. [Data Flow Architecture](#data-flow-architecture)
3. [Data Ingestion](#data-ingestion)
4. [Translation Pipeline](#translation-pipeline)
5. [Sentiment Analysis](#sentiment-analysis)
6. [Data Cataloging and Querying](#data-cataloging-and-querying)
7. [Dashboard and Visualization](#dashboard-and-visualization)
8. [Monitoring and Alerting](#monitoring-and-alerting)

---

## System Overview

### Purpose

The Social Media Dashboard enables marketing teams to:
- Aggregate social media content from multiple platforms (Twitter, Facebook, Instagram, LinkedIn, YouTube, Reddit, TikTok)
- Translate multilingual content to English for unified analysis
- Analyze sentiment across all content streams using NLP
- Visualize sentiment trends by platform, language, product line, and time period
- Plan product launches based on reception data of existing product lines

### Core Business Requirements

| Requirement | Implementation |
|-------------|----------------|
| Multi-platform ingestion | Kinesis Data Firehose with DirectPut |
| Multi-language support | Amazon Translate with auto-detection |
| Sentiment classification | Amazon Comprehend (POSITIVE, NEGATIVE, NEUTRAL, MIXED) |
| Queryable data warehouse | AWS Glue Data Catalog + Amazon Athena |
| Visual dashboards | Amazon QuickSight connected to Athena |
| Near-real-time processing | S3 event-driven Lambda pipeline |

---

## Data Flow Architecture

### High-Level Flow

```
┌────────────────────────────────────────────────────────────────────────────────┐
│                     SOCIAL MEDIA SENTIMENT PIPELINE                            │
├────────────────────────────────────────────────────────────────────────────────┤
│                                                                                │
│  ┌──────────────┐    ┌──────────────────┐    ┌────────────────────────┐        │
│  │ Social Media │    │ Amazon Kinesis   │    │ S3 Bucket              │        │
│  │ Content      │───▶│ Data Firehose   │───▶│ <bucket>/raw/          │        │
│  │ (Twitter,    │    │ (DirectPut)      │    │ (newline-delimited     │        │
│  │  Facebook,   │    │                  │    │  JSON, partitioned     │        │
│  │  Instagram,  │    │ Buffering:       │    │  by date/hour)         │        │
│  │  LinkedIn...)│    │  60s / 5MB       │    │                        │        │
│  └──────────────┘    └──────────────────┘    └───────────┬────────────┘        │
│                                                           │                    │
│                                              S3 Event Notification             │
│                                                           │                    │
│                                                           ▼                    │
│                                              ┌────────────────────────┐        │
│                                              │ Lambda Function        │        │
│                                              │ (Sentiment Processor)  │        │
│                                              │                        │        │
│                                              │ 1. Read raw posts      │        │
│                                              │ 2. Amazon Translate    │        │
│                                              │ 3. Amazon Comprehend   │        │
│                                              │ 4. Write enriched data │        │
│                                              └───────────┬────────────┘        │
│                                                           │                    │
│                                                           ▼                    │
│  ┌──────────────┐    ┌──────────────────┐    ┌────────────────────────┐        │
│  │ Amazon       │    │ Amazon Athena    │    │ S3 Bucket              │        │
│  │ QuickSight   │◀──│ (SQL Queries)     │◀──│ <bucket>/enriched/     │        │
│  │ (Dashboards) │    │                  │    │ (sentiment results,    │        │
│  │              │    │ Workgroup with   │    │  partitioned by        │        │
│  │ - Sentiment  │    │ cost controls    │    │  year/month/day/hour)  │        │
│  │   trends     │    │                  │    │                        │        │
│  │ - Platform   │    └──────────────────┘    └────────────────────────┘        │
│  │   breakdown  │              ▲                         ▲                     │
│  │ - Language   │              │                         │                     │
│  │   analysis   │    ┌──────────────────┐                │                     │
│  └──────────────┘    │ AWS Glue Data    │────────────────┘                     │
│                      │ Catalog          │                                      │
│                      │ (Schema + Table) │                                      │
│                      └──────────────────┘                                      │
│                                                                                │
└────────────────────────────────────────────────────────────────────────────────┘
```

---

## Data Ingestion

### Input Format

Social media posts are ingested via API Gateway or direct Firehose PutRecord:

```json
{
  "post_id": "TW-123456789",
  "platform": "twitter",
  "content": "Dieses Produkt ist fantastisch! Beste Qualität ever.",
  "author": "@user_de",
  "language": "de",
  "timestamp": "2024-06-15T10:30:00Z",
  "product_line": "widget-pro",
  "hashtags": ["#WidgetPro", "#BestProduct"],
  "engagement_count": 150,
  "url": "https://twitter.com/user_de/status/123456789"
}
```

### Firehose Configuration

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| Delivery type | DirectPut | Simple integration, no Kinesis stream needed |
| Buffer interval | 60 seconds | Balance between latency and cost |
| Buffer size | 5 MB | Reasonable batch size for S3 objects |
| S3 prefix | `raw/year=.../month=.../day=.../hour=.../` | Hive-compatible partitioning |
| Compression | UNCOMPRESSED | JSON readability for Lambda processing |

---

## Translation Pipeline

### Amazon Translate Processing Rules

1. **Language Detection**: If `source_language` is "auto" or "unknown", Translate auto-detects
2. **Skip Translation**: If source language equals target language (en), skip the API call
3. **Text Limit**: Amazon Translate supports up to 5,000 bytes per request
4. **Error Handling**: On translation failure, fall back to original text with error logging

### Supported Languages

Amazon Translate supports 75+ languages. Key markets for this use case:
- English (en), German (de), French (fr), Spanish (es)
- Japanese (ja), Korean (ko), Chinese Simplified (zh)
- Portuguese (pt), Italian (it), Dutch (nl)
- Arabic (ar), Hindi (hi), Russian (ru)

---

## Sentiment Analysis

### Amazon Comprehend Classification

Each translated post is classified into one of four sentiments:

| Sentiment | Description | Score Range |
|-----------|-------------|-------------|
| **POSITIVE** | Favorable opinion about the product | 0.0 - 1.0 |
| **NEGATIVE** | Unfavorable opinion about the product | 0.0 - 1.0 |
| **NEUTRAL** | Neither positive nor negative | 0.0 - 1.0 |
| **MIXED** | Both positive and negative elements | 0.0 - 1.0 |

### Processing Rules

1. **Empty text**: Returns NEUTRAL with 1.0 neutral score
2. **Text limit**: Comprehend supports up to 5,000 bytes per request
3. **Batch processing**: Up to 25 documents per `BatchDetectSentiment` call
4. **Language**: Comprehend requires text in a supported language (hence translation first)

### Output Schema

```json
{
  "post_id": "TW-123456789",
  "platform": "twitter",
  "original_content": "Dieses Produkt ist fantastisch!",
  "translated_content": "This product is fantastic!",
  "source_language": "de",
  "sentiment": "POSITIVE",
  "positive_score": 0.9523,
  "negative_score": 0.0012,
  "neutral_score": 0.0341,
  "mixed_score": 0.0124,
  "timestamp": "2024-06-15T10:30:00Z",
  "product_line": "widget-pro",
  "hashtags": "#WidgetPro,#BestProduct",
  "engagement_count": 150,
  "processed_at": "2024-06-15T10:31:45Z"
}
```

---

## Data Cataloging and Querying

### AWS Glue Data Catalog

The Glue Data Catalog provides schema metadata so Athena can query S3 data:

- **Database**: `social_media_dashboard_dev_db`
- **Table**: `sentiment_results`
- **Format**: JSON with Hive-style partitioning (year/month/day/hour)
- **SerDe**: `org.openx.data.jsonserde.JsonSerDe`

### Amazon Athena Queries

Pre-built named queries for common dashboard needs:

1. **Sentiment Summary**: Overall distribution (POSITIVE/NEGATIVE/NEUTRAL/MIXED counts)
2. **Sentiment by Platform**: Breakdown per social media platform
3. **Sentiment Trend**: Daily sentiment over configurable time window
4. **Sentiment by Language**: Distribution by source language

---

## Dashboard and Visualization

### Amazon QuickSight Integration

QuickSight connects to Athena as a data source to build interactive dashboards:

1. **Sentiment Overview**: Pie chart of overall sentiment distribution
2. **Trend Analysis**: Line chart showing sentiment over time
3. **Platform Comparison**: Bar chart comparing sentiment across platforms
4. **Language Heatmap**: Geographic/language distribution of sentiment
5. **Product Line View**: Sentiment filtered by product line for launch planning
6. **Top Engagement**: Posts with highest engagement and their sentiment

---

## Monitoring and Alerting

### CloudWatch Metrics

| Metric | Source | Alert Threshold |
|--------|--------|----------------|
| Firehose IncomingRecords | AWS/Firehose | N/A (informational) |
| Firehose DeliveryToS3.Success | AWS/Firehose | < 95% |
| Lambda Invocations | AWS/Lambda | N/A (informational) |
| Lambda Errors | AWS/Lambda | > 0 per 5 min |
| Lambda Duration | AWS/Lambda | > 80% of timeout |
| PostsProcessed | Custom | N/A (informational) |
| SentimentPositive/Negative | Custom | N/A (informational) |
