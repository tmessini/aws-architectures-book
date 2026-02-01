# AWS NLP-Powered Social Media Sentiment Dashboard

An NLP-powered social media dashboard that analyzes sentiment across multiple platforms and languages using Amazon Kinesis Data Firehose, Amazon Translate, Amazon Comprehend, Amazon Athena, and Amazon QuickSight.

## Use Case

Your marketing department wishes to understand how their products are being represented across various social media platforms. They need insights into the reception of a current product line to plan for the roll-out of a new product. This service organizes social media content by sentiment across all languages so the marketing team can determine how best to introduce the new product.

## Architecture

```
┌────────────────────────────────────────────────────────────────────────────────┐
│                                                                                │
│  ┌───────────────┐     ┌──────────────────┐    ┌────────────────────────┐      │
│  │ Social Media  │     │ Amazon Kinesis   │    │ S3 Bucket              │      │
│  │ Streams       │───▶ │ Data Firehose   │───▶│ <bucket>/raw/          │      │
│  │ (Twitter,     │     │ (DirectPut)      │    │                        │      │
│  │  Facebook,    │     │ Buffer: 60s/5MB  │    │                        │      │
│  │  Instagram,   │     └──────────────────┘    └───────────┬────────────┘      │
│  │  LinkedIn...) │                                         │                   │
│  └───────────────┘                                S3 Event Trigger             │
│                                                            │                   │
│                                                            ▼                   │
│                                              ┌────────────────────────┐        │
│                                              │ Lambda Function        │        │
│                                              │ (Sentiment Processor)  │        │
│                                              │                        │        │
│                                              │ ┌────────────────────┐ │        │
│                                              │ │ Amazon Translate   │ │        │
│                                              │ │ (multi-language    │ │        │
│                                              │ │  to English)       │ │        │
│                                              │ └────────────────────┘ │        │
│                                              │ ┌────────────────────┐ │        │
│                                              │ │ Amazon Comprehend  │ │        │
│                                              │ │ (NLP sentiment     │ │        │
│                                              │ │  detection)        │ │        │
│                                              │ └────────────────────┘ │        │
│                                              └───────────┬────────────┘        │
│                                                          │                     │
│                                                          ▼                     │
│  ┌──────────────┐    ┌──────────────────┐    ┌────────────────────────┐        │
│  │ Amazon       │    │ Amazon Athena    │    │ S3 Bucket              │        │
│  │ QuickSight   │◀── │ (SQL Queries)   │◀── │ <bucket>/enriched/     │         │
│  │ (Dashboards) │    └──────────────────┘    └────────────────────────┘        │
│  └──────────────┘              ▲                          ▲                    │
│                                │                          │                    │
│                      ┌──────────────────┐                 │                    │
│                      │ AWS Glue Data    │─────────────────┘                    │
│                      │ Catalog          │                                      │
│                      └──────────────────┘                                      │
│                                                                                │
└────────────────────────────────────────────────────────────────────────────────┘
```

## Key Components

### 1. Data Ingestion (Kinesis Data Firehose)
- **Delivery Stream**: DirectPut mode for social media content
- **Buffering**: 60 seconds / 5 MB (configurable)
- **S3 Delivery**: Hive-partitioned by year/month/day/hour
- **Use Case**: Capture and prepare social media content from all platforms

### 2. Sentiment Processing (Lambda + Translate + Comprehend)
- **Lambda Function**: Triggered by S3 events when new raw data arrives
- **Amazon Translate**: Auto-detects source language, translates to English
- **Amazon Comprehend**: Classifies sentiment (POSITIVE, NEGATIVE, NEUTRAL, MIXED)
- **Output**: Enriched data written to S3 processed bucket

### 3. Data Catalog (AWS Glue)
- **Database**: Stores schema metadata for Athena queries
- **Table**: `sentiment_results` with JSON SerDe and date partitioning
- **Use Case**: Makes S3 data queryable via standard SQL

### 4. Analytics (Amazon Athena)
- **Workgroup**: Cost-controlled query execution with 10 GB scan limit
- **Named Queries**: Pre-built queries for sentiment summary and platform breakdown
- **Use Case**: Ad-hoc and programmatic querying of sentiment data

### 5. Visualization (Amazon QuickSight)
- **Data Source**: Connected to Athena for live dashboard data
- **Dashboards**: Sentiment trends, platform comparison, language breakdown
- **Use Case**: Marketing team self-service analytics

## Technology Stack

- **Language**: Python 3.12
- **Infrastructure**: Terraform / CloudFormation / SAM
- **AWS Services**:
  - Amazon Kinesis Data Firehose
  - AWS Lambda
  - Amazon S3
  - Amazon Translate
  - Amazon Comprehend
  - AWS Glue Data Catalog
  - Amazon Athena
  - Amazon QuickSight
  - Amazon CloudWatch
  - AWS X-Ray

## Project Structure

```
social-media-dashboard/
├── src/
│   ├── common/
│   │   ├── __init__.py
│   │   ├── config.py           # Configuration settings
│   │   ├── models.py           # Pydantic data models
│   │   ├── clients.py          # AWS client initialization
│   │   └── exceptions.py       # Custom exceptions
│   ├── handlers/
│   │   ├── __init__.py
│   │   ├── ingestion_handler.py    # Firehose ingestion
│   │   ├── sentiment_processor.py  # Translate + Comprehend
│   │   └── query_handler.py        # Athena query API
│   └── services/
│       ├── __init__.py
│       ├── firehose_service.py     # Kinesis Firehose operations
│       ├── translate_service.py    # Amazon Translate operations
│       ├── comprehend_service.py   # Amazon Comprehend operations
│       ├── s3_service.py           # S3 read/write operations
│       └── athena_service.py       # Athena query execution
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   ├── terraform.tfvars
│   └── modules/
│       ├── kinesis-firehose/
│       ├── lambda/
│       ├── s3/
│       ├── iam/
│       ├── glue/
│       ├── athena/
│       └── cloudwatch/
├── cloudformation/
│   ├── main.yaml
│   └── nested/
│       ├── s3.yaml
│       ├── iam.yaml
│       ├── kinesis-firehose.yaml
│       ├── lambda.yaml
│       ├── glue.yaml
│       ├── athena.yaml
│       └── cloudwatch.yaml
├── sam/
│   ├── samconfig.toml
│   └── template.yaml
├── tests/
│   ├── unit/
│   └── integration/
├── scripts/
│   ├── build.sh
│   ├── deploy.sh
│   ├── test.sh
│   └── destroy.sh
├── docs/
│   ├── architecture.png
│   ├── BUSINESS_LOGIC.md
│   └── COST_SIMULATION.md
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Prerequisites

- Python 3.12+
- Terraform 1.5+
- AWS CLI configured with appropriate credentials
- AWS SAM CLI (optional, for SAM deployment)

## Quick Start

### 1. Install Dependencies

```bash
cd social-media-dashboard
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 2. Deploy Infrastructure

```bash
cd terraform
terraform init
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"
```

### 3. Run Tests

```bash
./scripts/test.sh
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FIREHOSE_STREAM_NAME` | Kinesis Firehose delivery stream name | `social-media-firehose` |
| `RAW_BUCKET` | S3 bucket for raw social media data | - |
| `PROCESSED_BUCKET` | S3 bucket for enriched sentiment data | - |
| `ATHENA_DATABASE` | Glue database for Athena queries | `social_media_db` |
| `ATHENA_RESULTS_BUCKET` | S3 bucket for Athena query results | - |
| `TARGET_LANGUAGE` | Translation target language | `en` |
| `COMPREHEND_LANGUAGE` | Comprehend analysis language | `en` |
| `LOG_LEVEL` | Logging level | `INFO` |

## Data Models

### Social Media Post (Input)

```json
{
  "post_id": "TW-123456789",
  "platform": "twitter",
  "content": "Dieses Produkt ist fantastisch!",
  "author": "@user_de",
  "language": "de",
  "timestamp": "2024-06-15T10:30:00Z",
  "product_line": "widget-pro",
  "hashtags": ["#WidgetPro", "#BestProduct"],
  "engagement_count": 150
}
```

### Sentiment Result (Output)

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
  "engagement_count": 150,
  "processed_at": "2024-06-15T10:31:45Z"
}
```

## Querying Sentiment Data

### Via API

```bash
# Sentiment summary
curl "https://<api-endpoint>/query?type=summary&product_line=widget-pro&days=30"

# Sentiment trend over time
curl "https://<api-endpoint>/query?type=trend&days=14"

# Sentiment by platform
curl "https://<api-endpoint>/query?type=by_platform&product_line=widget-pro"

# Sentiment by language
curl "https://<api-endpoint>/query?type=by_language"
```

### Via Athena Console

```sql
-- Overall sentiment distribution
SELECT sentiment, COUNT(*) as count
FROM sentiment_results
WHERE product_line = 'widget-pro'
  AND timestamp >= date_add('day', -30, current_date)
GROUP BY sentiment
ORDER BY count DESC;

-- Sentiment trend by day
SELECT DATE(timestamp) as date, sentiment, COUNT(*) as count
FROM sentiment_results
GROUP BY DATE(timestamp), sentiment
ORDER BY date;
```

## Monitoring

CloudWatch dashboards include:
- Firehose incoming records and delivery success rate
- Lambda invocations, errors, and duration
- Custom metrics: posts processed, sentiment distribution

## Cost Optimization

- Skip translation for English-language posts (auto-detected)
- Use Comprehend batch API for up to 50% cost reduction
- Hive-partitioned S3 data reduces Athena scan costs by 90%+
- S3 lifecycle rules transition old data to cheaper storage classes
- Athena workgroup enforces 10 GB scan limit per query

## Multi-Cloud Deployment

This architecture can be implemented on other cloud providers using equivalent services.

### Service Mapping

| Component | AWS | Azure | GCP |
|-----------|-----|-------|-----|
| **Stream Ingestion** | Kinesis Data Firehose | Event Hubs Capture | Pub/Sub + Dataflow |
| **Object Storage** | S3 | Blob Storage | Cloud Storage |
| **Serverless Compute** | Lambda | Azure Functions | Cloud Functions |
| **Translation** | Amazon Translate | Azure Translator | Cloud Translation |
| **Sentiment Analysis** | Amazon Comprehend | Azure Text Analytics | Natural Language AI |
| **Data Catalog** | AWS Glue Data Catalog | Azure Data Catalog | Data Catalog |
| **SQL Analytics** | Amazon Athena | Azure Synapse Serverless | BigQuery |
| **Dashboards** | Amazon QuickSight | Power BI | Looker Studio |
| **Monitoring** | CloudWatch | Azure Monitor | Cloud Monitoring |
| **IaC** | Terraform / CloudFormation | Terraform / Bicep | Terraform / Deployment Manager |

### Architecture on Azure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  ┌──────────────┐    ┌──────────────────┐    ┌──────────────────┐           │
│  │ Social Media │───▶│ Event Hubs      │───▶│ Blob Storage     │           │
│  │ Streams      │    │ Capture          │    │ (raw data)       │           │
│  └──────────────┘    └──────────────────┘    └────────┬─────────┘           │
│                                                       │                     │
│                                                       ▼                     │
│                                              ┌──────────────────┐           │
│                                              │ Azure Functions  │           │
│                                              │ + Translator     │           │
│                                              │ + Text Analytics │           │
│                                              └────────┬─────────┘           │
│                                                       ▼                     │
│  ┌──────────────┐    ┌──────────────────┐    ┌──────────────────┐           │
│  │ Power BI     │◀──│ Synapse          │◀── │ Blob Storage     │           │
│  │ (Dashboards) │    │ Serverless SQL   │    │ (enriched data)  │           │
│  └──────────────┘    └──────────────────┘    └──────────────────┘           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Architecture on Google Cloud

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  ┌──────────────┐    ┌──────────────────┐    ┌──────────────────┐           │
│  │ Social Media │───▶│ Pub/Sub         │───▶│ Cloud Storage    │           │
│  │ Streams      │    │ + Dataflow       │    │ (raw data)       │           │
│  └──────────────┘    └──────────────────┘    └────────┬─────────┘           │
│                                                       │                     │
│                                                       ▼                     │
│                                              ┌──────────────────┐           │
│                                              │ Cloud Functions  │           │
│                                              │ + Translation API│           │
│                                              │ + NL API         │           │
│                                              └────────┬─────────┘           │
│                                                       ▼                     │
│  ┌──────────────┐    ┌──────────────────┐    ┌──────────────────┐           │
│  │ Looker Studio│◀──│ BigQuery         │◀── │ Cloud Storage    │           │
│  │ (Dashboards) │    │ (SQL Analytics)  │    │ (enriched data)  │           │
│  └──────────────┘    └──────────────────┘    └──────────────────┘           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Choosing the Right Platform

| Criteria | Best Choice | Reason |
|----------|-------------|--------|
| **Existing AWS investment** | AWS | Native service integration, single billing |
| **Microsoft ecosystem** | Azure | Power BI, Teams, Dynamics 365 integration |
| **Highest translation quality** | GCP | Google Translate is industry-leading |
| **Cost sensitivity** | GCP BigQuery | Pay per query, no provisioned infrastructure |
| **Real-time requirements** | AWS | Firehose + Lambda offers lowest latency |
| **Enterprise dashboards** | Azure | Power BI is the industry standard for BI |

## Reference

- [Build a social media dashboard using machine learning and BI services](https://aws.amazon.com/blogs/machine-learning/build-a-social-media-dashboard-using-machine-learning-and-bi-services/)
- [Amazon Comprehend Documentation](https://aws.amazon.com/comprehend/)
- [Amazon Translate Documentation](https://aws.amazon.com/translate/)
- [Amazon Kinesis Data Firehose Documentation](https://aws.amazon.com/kinesis/data-firehose/)
- [Amazon Athena Documentation](https://aws.amazon.com/athena/)
- [Amazon QuickSight Documentation](https://aws.amazon.com/quicksight/)

## License

This project is for educational and demonstration purposes.
