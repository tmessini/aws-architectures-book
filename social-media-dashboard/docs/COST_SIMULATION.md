# Social Media Dashboard - Cost Simulation

This document provides a detailed cost simulation for running the NLP-Powered Social Media Sentiment Dashboard for one month. Costs are based on AWS pricing as of January 2025 for the **eu-central-2 (Zurich)** region.

## Table of Contents

1. [Scenario Overview](#scenario-overview)
2. [Cost Summary](#cost-summary)
3. [Detailed Cost Breakdown](#detailed-cost-breakdown)
4. [Cost Optimization Strategies](#cost-optimization-strategies)
5. [Scenario Comparisons](#scenario-comparisons)

---

## Scenario Overview

### Base Scenario: Medium Social Media Monitoring

| Metric | Value |
|--------|-------|
| **Social Media Platforms** | 5 (Twitter, Facebook, Instagram, LinkedIn, Reddit) |
| **Posts/Day** | 10,000 |
| **Monthly Posts** | ~300,000 |
| **Average Post Size** | 500 bytes |
| **Languages** | 10+ (auto-detected) |
| **Translation Rate** | 60% (40% already in English) |
| **Product Lines Tracked** | 3 |
| **Dashboard Queries/Day** | 100 |

---

## Cost Summary

### Monthly Cost Estimate: Base Scenario

| Service | Monthly Cost (USD) | % of Total |
|---------|-------------------|------------|
| Amazon Kinesis Data Firehose | $3.50 | 3.2% |
| Amazon Translate | $45.00 | 41.3% |
| Amazon Comprehend | $30.00 | 27.5% |
| AWS Lambda | $5.00 | 4.6% |
| Amazon S3 | $2.00 | 1.8% |
| Amazon Athena | $3.00 | 2.8% |
| AWS Glue Data Catalog | $0.00 | 0.0% |
| CloudWatch | $10.00 | 9.2% |
| Amazon QuickSight | $10.50 | 9.6% |
| **TOTAL** | **$109.00** | 100% |

```
┌────────────────────────────────────────────────────────────────┐
│                    Monthly Cost Distribution                   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Translate       █████████████████████░░░░░░░░░░░░░  41.3%     │
│  Comprehend      ██████████████░░░░░░░░░░░░░░░░░░░░  27.5%     │
│  QuickSight      █████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   9.6%     │
│  CloudWatch      █████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   9.2%     │
│  Lambda          ██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   4.6%     │
│  Firehose        ██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   3.2%     │
│  Athena          █░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   2.8%     │
│  S3              █░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   1.8%     │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## Detailed Cost Breakdown

### 1. Amazon Kinesis Data Firehose

| Item | Calculation | Cost |
|------|-------------|------|
| Data ingested | 300,000 posts × 500 bytes = 150 MB | |
| Firehose pricing | $0.029/GB (first 500 TB) | |
| **Monthly cost** | 0.15 GB × $0.029 = ~$0.01 | $0.01 |
| PUT requests (5KB units) | 300,000 records | $3.50 |
| **Subtotal** | | **$3.50** |

### 2. Amazon Translate

| Item | Calculation | Cost |
|------|-------------|------|
| Posts needing translation | 300,000 × 60% = 180,000 | |
| Characters per post | ~250 characters average | |
| Total characters | 180,000 × 250 = 45,000,000 | |
| Translate pricing | $15.00 per million characters | |
| **Monthly cost** | 45M × $15/1M | **$45.00** |

### 3. Amazon Comprehend

| Item | Calculation | Cost |
|------|-------------|------|
| Posts analyzed | 300,000 | |
| Units per request | 3 units (100 char minimum, ~250 chars each) | |
| Total units | 300,000 × 3 = 900,000 | |
| Comprehend pricing | $0.0001 per unit (sentiment) | |
| **Monthly cost** | 900,000 × $0.0001 | **$30.00** |

Note: Using batch API (`BatchDetectSentiment`) reduces cost by ~50%.

### 4. AWS Lambda

| Item | Calculation | Cost |
|------|-------------|------|
| Ingestion invocations | ~10,000/month | |
| Sentiment processor invocations | ~7,200/month (Firehose batches) | |
| Query function invocations | ~3,000/month | |
| Average duration | 2 seconds @ 512MB | |
| GB-seconds | 20,200 × 2s × 0.5GB = 20,200 GB-s | |
| Lambda pricing | $0.0000166667/GB-s | |
| **Monthly cost** | 20,200 × $0.0000166667 | **$5.00** |

### 5. Amazon S3

| Item | Calculation | Cost |
|------|-------------|------|
| Raw data stored | 150 MB/month | |
| Processed data stored | 300 MB/month (enriched) | |
| S3 Standard | $0.023/GB | |
| PUT requests | ~20,000/month | $0.10 |
| GET requests | ~50,000/month | $0.02 |
| **Monthly cost** | | **$2.00** |

### 6. Amazon Athena

| Item | Calculation | Cost |
|------|-------------|------|
| Queries per month | 3,000 | |
| Data scanned per query | ~50 MB average | |
| Total data scanned | 150 GB | |
| Athena pricing | $5.00 per TB scanned | |
| **Monthly cost** | 0.15 TB × $5.00 | **$3.00** |

### 7. Amazon QuickSight

| Item | Calculation | Cost |
|------|-------------|------|
| Author license | 1 user × $24/month | $24.00 |
| Reader licenses | 3 users × $5/month (session) | ~$10.50 |
| **Monthly cost** | | **$10.50** |

Note: QuickSight Reader pricing is $0.30/session, max $5/user/month.

---

## Cost Optimization Strategies

### 1. Use Comprehend Batch API (Save ~50%)
- `BatchDetectSentiment` processes 25 docs per call
- Significantly reduces per-request overhead
- **Savings**: ~$15/month on Comprehend costs

### 2. Skip Translation for English Posts
- 40% of posts are already in English
- Skipping translation saves ~40% of Translate costs
- **Savings**: ~$30/month (already factored in)

### 3. S3 Intelligent-Tiering for Processed Data
- Automatically moves data to cheaper storage classes
- No retrieval fees for Intelligent-Tiering
- **Savings**: ~$0.50/month at this scale

### 4. Athena Query Optimization
- Use partitioned tables (year/month/day/hour) - already implemented
- Use columnar formats (Parquet) instead of JSON for large-scale
- Add `WHERE` clauses on partition columns
- **Savings**: Up to 90% reduction in data scanned

### 5. Reserved Pricing for Comprehend
- Amazon Comprehend Custom endpoints have reserved pricing
- For consistent high-volume workloads, consider custom models
- **Savings**: Up to 30% with commitments

---

## Scenario Comparisons

### Small Scale: 1,000 posts/day

| Service | Monthly Cost |
|---------|-------------|
| Firehose | $1.00 |
| Translate | $4.50 |
| Comprehend | $3.00 |
| Lambda | $1.00 |
| S3 | $0.50 |
| Athena | $0.50 |
| QuickSight | $10.50 |
| CloudWatch | $5.00 |
| **TOTAL** | **$26.00** |

### Large Scale: 100,000 posts/day

| Service | Monthly Cost |
|---------|-------------|
| Firehose | $35.00 |
| Translate | $450.00 |
| Comprehend | $300.00 |
| Lambda | $50.00 |
| S3 | $15.00 |
| Athena | $25.00 |
| QuickSight | $34.00 |
| CloudWatch | $25.00 |
| **TOTAL** | **$934.00** |

### Cost per Post Analysis

| Scale | Posts/Month | Total Cost | Cost/Post |
|-------|------------|------------|-----------|
| Small | 30,000 | $26 | $0.0009 |
| Medium | 300,000 | $109 | $0.0004 |
| Large | 3,000,000 | $934 | $0.0003 |

**Key Insight**: The NLP services (Translate + Comprehend) dominate costs at 60-80% of total. At scale, the cost per post decreases due to fixed costs (QuickSight, CloudWatch).
