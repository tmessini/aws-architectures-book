# ML Data Engineering Decision Tree

> **Purpose:** Choose the right data ingestion, transformation, and feature engineering services for ML pipelines.

## Streaming Data Decision

```mermaid
flowchart TD
    Start([Streaming Data]) --> Q1{Processing need?}

    Q1 -->|Real-time analytics| KDA[Kinesis Data<br/>Analytics]
    Q1 -->|Delivery to storage| KDF[Kinesis Data<br/>Firehose]
    Q1 -->|Custom processing| KDS[Kinesis Data<br/>Streams]

    KDA --> Q2{Analysis type?}
    Q2 -->|Anomaly detection| RCF_SQL[RANDOM_CUT_FOREST<br/>SQL function]
    Q2 -->|Aggregations| WINDOWS[Tumbling/Sliding<br/>Windows]
    Q2 -->|Joins| STREAM_JOIN[Stream-stream<br/>joins]

    KDF --> Q3{Transformation?}
    Q3 -->|Yes| LAMBDA[Lambda<br/>transformation]
    Q3 -->|No| DIRECT[Direct delivery<br/>S3/Redshift]

    LAMBDA --> LAMBDA_RETURN[Return format:<br/>recordId, result, data]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class KDA,KDF,KDS,RCF_SQL,WINDOWS,STREAM_JOIN,LAMBDA,DIRECT service
    class LAMBDA_RETURN note
```

## AWS Glue Decision

```mermaid
flowchart TD
    Start([Data Processing]) --> Q1{Task type?}

    Q1 -->|ETL transformation| GLUE_ETL[Glue ETL<br/>Spark-based]
    Q1 -->|Schema discovery| CRAWLER[Glue Crawlers<br/>Auto-catalog]
    Q1 -->|Record matching| FINDMATCHES[Glue FindMatches<br/>ML Transform]
    Q1 -->|No-code profiling| DATABREW[Glue DataBrew<br/>Visual interface]

    GLUE_ETL --> Q2{Schema flexibility?}
    Q2 -->|Schema varies| DYNAMIC[DynamicFrames<br/>Schema evolution]
    Q2 -->|Fixed schema| DATAFRAME[Standard Spark<br/>DataFrames]

    FINDMATCHES --> FM_CONFIG[Parameters:<br/>accuracyVsPrecision<br/>0.0-1.0]

    CRAWLER --> CATALOG[Glue Data Catalog<br/>Athena integration]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class GLUE_ETL,CRAWLER,FINDMATCHES,DATABREW,DYNAMIC,DATAFRAME,CATALOG service
    class FM_CONFIG note
```

## Feature Store Decision

```mermaid
flowchart TD
    Start([Feature Storage]) --> Q1{Access pattern?}

    Q1 -->|Real-time inference| ONLINE[Online Store<br/>Low latency]
    Q1 -->|Batch training| OFFLINE[Offline Store<br/>S3-backed]
    Q1 -->|Both| BOTH[Online + Offline<br/>Sync automatically]

    Start --> Q2{Ingestion source?}
    Q2 -->|Streaming| STREAM_INGEST[Kinesis/Kafka<br/>+ Lambda]
    Q2 -->|Batch| BATCH_INGEST[Glue/EMR<br/>PutRecord API]

    STREAM_INGEST --> LAMBDA_PUT[Lambda calls<br/>PutRecord API]

    ONLINE --> ONLINE_NOTE[GetRecord API<br/>Single-digit ms]
    OFFLINE --> OFFLINE_NOTE[S3 Parquet<br/>Training datasets]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class ONLINE,OFFLINE,BOTH,STREAM_INGEST,BATCH_INGEST,LAMBDA_PUT service
    class ONLINE_NOTE,OFFLINE_NOTE note
```

## IoT Data Pipeline Decision

```mermaid
flowchart TD
    Start([IoT Data]) --> Q1{Processing location?}

    Q1 -->|Cloud| IOT_CORE[IoT Core<br/>MQTT broker]
    Q1 -->|Edge| GREENGRASS[IoT Greengrass<br/>Local inference]
    Q1 -->|Analytics| IOT_ANALYTICS[IoT Analytics<br/>Time series]

    IOT_CORE --> ACTIONS{IoT Rules<br/>Actions}
    ACTIONS -->|Store| S3_ACTION[S3 bucket]
    ACTIONS -->|Process| LAMBDA_ACTION[Lambda function]
    ACTIONS -->|Stream| KINESIS_ACTION[Kinesis stream]
    ACTIONS -->|Analyze| ANALYTICS_ACTION[IoT Analytics]

    GREENGRASS --> EDGE_ML[Edge ML inference<br/>Local models]

    IOT_ANALYTICS --> Q2{Use case?}
    Q2 -->|ML on device data| SAGEMAKER[SageMaker<br/>integration]
    Q2 -->|Time series analytics| DATASET[IoT Analytics<br/>datasets]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,ACTIONS question
    class IOT_CORE,GREENGRASS,IOT_ANALYTICS,S3_ACTION,LAMBDA_ACTION,KINESIS_ACTION,ANALYTICS_ACTION,EDGE_ML,SAGEMAKER,DATASET service
```

## Lake House Architecture Decision

```mermaid
flowchart TD
    Start([Data Lake<br/>+ Warehouse]) --> Q1{Query pattern?}

    Q1 -->|Interactive SQL| REDSHIFT_SPECTRUM[Redshift Spectrum<br/>Query S3]
    Q1 -->|Ad-hoc analytics| ATHENA[Athena<br/>Serverless]
    Q1 -->|BI dashboards| QUICKSIGHT[QuickSight<br/>+ Redshift]

    Start --> Q2{Table format?}
    Q2 -->|ACID transactions| ICEBERG[Apache Iceberg<br/>Table format]
    Q2 -->|Time travel| ICEBERG
    Q2 -->|Simple Parquet| PARQUET[Standard Parquet<br/>on S3]

    Start --> Q3{Ingestion?}
    Q3 -->|Streaming| FIREHOSE[Kinesis Firehose<br/>to S3]
    Q3 -->|Batch ETL| GLUE[Glue ETL<br/>jobs]
    Q3 -->|CDC| DMS[AWS DMS<br/>replication]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class REDSHIFT_SPECTRUM,ATHENA,QUICKSIGHT,ICEBERG,PARQUET,FIREHOSE,GLUE,DMS service
```

## Data Wrangler Decision

```mermaid
flowchart TD
    Start([Data Prep Need]) --> Q1{Task?}

    Q1 -->|Custom transforms| WRANGLER[Data Wrangler]
    Q1 -->|Feature importance| QUICK_MODEL[Data Wrangler<br/>Quick Model]
    Q1 -->|Visual profiling| WRANGLER

    WRANGLER --> LANG{Language?}
    LANG -->|Pandas| PANDAS[Pandas<br/>Transforms]
    LANG -->|PySpark| PYSPARK[PySpark<br/>Transforms]
    LANG -->|SQL| SQL[SQL<br/>Transforms]

    QUICK_MODEL --> VIZ[Feature Importance<br/>Visualization]
    VIZ --> INSIGHT[Quick insights<br/>before training]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,LANG question
    class WRANGLER,QUICK_MODEL,PANDAS,PYSPARK,SQL service
    class VIZ,INSIGHT note
```

> **Rules:**
> - Data Wrangler custom transforms: ONLY Pandas, PySpark, SQL available
> - Feature importance analysis: Use Data Wrangler Quick Model visualization

## Document Processing Decision

```mermaid
flowchart TD
    Start([Document Processing]) --> Q1{Document type?}

    Q1 -->|Scanned documents| TEXTRACT[Amazon Textract<br/>OCR + forms]
    Q1 -->|Text content| COMPREHEND[Amazon Comprehend<br/>NLP]
    Q1 -->|Custom entities| COMP_CUSTOM[Comprehend<br/>Custom Entity]

    TEXTRACT --> Q2{Search needed?}
    Q2 -->|Yes| KENDRA[Amazon Kendra<br/>Intelligent search]
    Q2 -->|No| STORE[Store extracted<br/>text in S3]

    Start --> PIPELINE[Full pipeline:<br/>Textract -> Comprehend<br/>Custom -> Kendra]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class TEXTRACT,COMPREHEND,COMP_CUSTOM,KENDRA,STORE service
    class PIPELINE note
```

## Keyword -> Service Mapping

| Keywords / Signals | Service | Reasoning |
|--------------------|---------|-----------|
| custom transforms | Data Wrangler | Pandas, PySpark, SQL only |
| feature importance visualization | Data Wrangler Quick Model | Quick insights before training |
| MongoDB streaming to S3 | Kinesis Firehose + Lambda | Lambda transforms → HTTP endpoint |
| real-time JSON ingestion | Kinesis Streams + Firehose | Most efficient for real-time |
| GZIP compression streaming | Kinesis Firehose | Firehose writes (not Lambda) |
| MQTT messages | IoT Core | Kafka or Firehose actions |
| real-time features ingestion | Firehose → Online FeatureGroup | Feature Store integration |
| real-time streaming analytics | Kinesis Data Analytics | SQL on streams |
| streaming anomaly detection | KDA + RANDOM_CUT_FOREST | Built-in ML function |
| delivery to S3/Redshift | Kinesis Data Firehose | Managed delivery |
| stream transformation | Firehose + Lambda | Transform before delivery |
| MongoDB to S3 streaming | Firehose + Lambda | Source connector |
| schema discovery | Glue Crawlers | Auto-catalog |
| record deduplication | Glue FindMatches | ML-based matching |
| no-code data prep | Glue DataBrew | Visual interface |
| schema evolution | Glue DynamicFrames | Handle varying schemas |
| feature real-time lookup | Feature Store Online | Low latency |
| training dataset | Feature Store Offline | S3 Parquet |
| streaming to features | Kinesis/Kafka + Lambda | PutRecord API |
| IoT MQTT processing | IoT Core Rules | Actions-based routing |
| edge ML inference | IoT Greengrass | Local model execution |
| ACID on S3 | Apache Iceberg | Table format |
| CDC replication | AWS DMS | Change data capture |
| document search | Textract + Kendra | Extract + search |

## Elimination Rules

| Never Choose | When | Because |
|--------------|------|---------|
| Kinesis Streams | Just need S3 delivery | Firehose is simpler |
| Kinesis Analytics | No real-time SQL needed | Over-engineered |
| Glue DataBrew | Code customization needed | Use Glue ETL |
| Feature Store Online | Only batch training | Offline store sufficient |
| IoT Greengrass | All processing in cloud | IoT Core is enough |
| DMS | One-time migration only | S3 import is simpler |
| Athena | Sub-second queries needed | Use Redshift |

## Kinesis Service Comparison

| Service | Purpose | Latency | Processing |
|---------|---------|---------|------------|
| Data Streams | Custom processing | Real-time | Lambda/KCL consumer |
| Data Firehose | Delivery to storage | Near real-time | Optional Lambda transform |
| Data Analytics | SQL on streams | Real-time | Flink/SQL |

## Kinesis Firehose Lambda Return Format

```python
def lambda_handler(event, context):
    output = []
    for record in event['records']:
        # Process record
        payload = base64.b64decode(record['data'])
        # Transform
        transformed = transform(payload)

        output.append({
            'recordId': record['recordId'],
            'result': 'Ok',  # Ok, Dropped, or ProcessingFailed
            'data': base64.b64encode(transformed).decode('utf-8')
        })
    return {'records': output}
```

## Glue FindMatches Parameters

| Parameter | Values | Description |
|-----------|--------|-------------|
| `accuracyVsPrecision` | 0.0 - 1.0 | Higher = more precision, fewer matches |
| `primaryKeyColumn` | Column name | Unique identifier |
| `numberOfWorkers` | Integer | DPU allocation |
| `precisionRecallTradeoff` | `PRECISION` / `RECALL` | Favor precision or recall |
| `accuracyCostTradeoff` | `ACCURACY` / `COST` | Favor accuracy or processing speed |

### FindMatches Use Case Configuration

| Use Case | precisionRecallTradeoff | accuracyCostTradeoff | Reasoning |
|----------|------------------------|---------------------|-----------|
| Fraud detection | `RECALL` | `ACCURACY` | Better to flag legitimate than miss fraud |
| Accurate matching (dedup) | `PRECISION` | `ACCURACY` | Minimize false positives |
| Quick matching (large data) | `PRECISION` | `COST` | Speed over thoroughness |

> **Rule:** Fraud detection → `precisionRecallTradeoff='RECALL'` + `accuracyCostTradeoff='ACCURACY'`

## Feature Store Architecture

```mermaid
flowchart LR
    STREAMING[Streaming<br/>Sources] --> LAMBDA[Lambda]
    BATCH[Batch<br/>Sources] --> GLUE[Glue ETL]

    LAMBDA --> ONLINE[Online Store<br/>Low Latency]
    GLUE --> ONLINE

    ONLINE --> OFFLINE[Offline Store<br/>S3 Parquet]

    INFERENCE[Real-time<br/>Inference] --> |GetRecord| ONLINE
    TRAINING[Model<br/>Training] --> |Athena Query| OFFLINE

    %% Styling
    classDef source fill:#FFE4B5,stroke:#FF8C00,stroke-width:1px,color:#000000
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef store fill:#E6E6FA,stroke:#9370DB,stroke-width:2px,color:#000000
    classDef consumer fill:#ADD8E6,stroke:#4169E1,stroke-width:1px,color:#000000

    class STREAMING,BATCH source
    class LAMBDA,GLUE service
    class ONLINE,OFFLINE store
    class INFERENCE,TRAINING consumer
```

## AWS DMS with CDC

### Oracle LogMiner Configuration

```json
{
  "SourceEndpoint": {
    "EngineName": "oracle",
    "ExtraConnectionAttributes": "useLogMinerReader=Y;useBfile=Y"
  },
  "MigrationTask": {
    "MigrationType": "cdc",
    "ReplicationTaskSettings": {
      "ChangeProcessingTuning": {
        "BatchApplyEnabled": true
      }
    }
  }
}
```

## Lake House Architecture Components

| Component | Service | Purpose |
|-----------|---------|---------|
| Raw Zone | S3 | Landing zone for raw data |
| Curated Zone | S3 + Iceberg | Cleaned, transformed data |
| Query Engine | Redshift Spectrum | Unified query across S3 |
| Catalog | Glue Data Catalog | Metadata management |
| Ingestion | Kinesis Firehose | Streaming ingestion |
| ETL | Glue ETL | Transformation jobs |
| BI | QuickSight | Visualization |

## DR and Backup for ML Data

| Requirement | Solution |
|-------------|----------|
| S3 bucket backup | AWS Backup |
| Cross-region DR | S3 Cross-Region Replication |
| Redshift backup | Automated snapshots + cross-region copy |
| Infrastructure DR | CloudFormation StackSets |
| DynamoDB backup | Point-in-time recovery + Global Tables |

## Real-World Scenarios

### Scenario 1: Real-time Fraud Anomaly Detection
**Requirement:** Detect anomalies in transaction stream
**Decision:** Kinesis Data Analytics + RANDOM_CUT_FOREST SQL
**Reasoning:** Built-in streaming ML function

### Scenario 2: MongoDB to S3 Streaming
**Requirement:** Stream MongoDB changes to S3
**Decision:** Kinesis Firehose + Lambda transformation
**Reasoning:** Firehose handles delivery, Lambda transforms

### Scenario 3: Real-time Feature Serving
**Requirement:** Serve features for real-time inference
**Decision:** Feature Store Online + GetRecord API
**Reasoning:** Single-digit millisecond latency

### Scenario 4: IoT Edge ML Inference
**Requirement:** Run ML on IoT devices in the field
**Decision:** IoT Core + IoT Analytics + IoT Greengrass
**Reasoning:** Edge inference, cloud analytics

### Scenario 5: Document Search System
**Requirement:** Extract and search scanned documents
**Decision:** Textract + Comprehend Custom Entity + Kendra
**Reasoning:** OCR -> entity extraction -> intelligent search

### Scenario 6: Lake House with ACID
**Requirement:** ACID transactions on S3 data lake
**Decision:** Apache Iceberg + Redshift Spectrum + Firehose
**Reasoning:** Table format for transactions, unified queries

### Scenario 7: CDC from Oracle to S3
**Requirement:** Replicate Oracle changes to S3
**Decision:** AWS DMS with Oracle LogMiner
**Configuration:** useLogMinerReader=Y;useBfile=Y

## Common Mistakes

1. **Mistake:** Using Kinesis Streams for simple S3 delivery
   **Correct:** Use Kinesis Firehose for managed delivery

2. **Mistake:** Glue ETL for no-code data prep
   **Correct:** Use Glue DataBrew for visual interface

3. **Mistake:** Wrong Lambda return format for Firehose
   **Correct:** Return {recordId, result, data} for each record

4. **Mistake:** Feature Store Online for batch-only training
   **Correct:** Offline store is sufficient and cheaper

5. **Mistake:** IoT Greengrass for cloud-only processing
   **Correct:** IoT Core is sufficient for cloud processing

6. **Mistake:** Standard Parquet for ACID requirements
   **Correct:** Use Iceberg or Delta Lake table formats

7. **Mistake:** Building custom deduplication logic
   **Correct:** Use Glue FindMatches ML Transform

## IoT Architecture for ML

```mermaid
flowchart TD
    DEVICES[IoT Devices] --> |MQTT| CORE[IoT Core]

    CORE --> RULES{IoT Rules}
    RULES --> S3[S3 Raw Data]
    RULES --> ANALYTICS[IoT Analytics]
    RULES --> KINESIS[Kinesis]

    ANALYTICS --> SAGEMAKER[SageMaker<br/>Training]

    SAGEMAKER --> MODEL[Trained<br/>Model]
    MODEL --> GREENGRASS[IoT Greengrass]
    GREENGRASS --> DEVICES

    %% Styling
    classDef device fill:#FFE4B5,stroke:#FF8C00,stroke-width:1px,color:#000000
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000

    class DEVICES device
    class CORE,S3,ANALYTICS,KINESIS,SAGEMAKER,MODEL,GREENGRASS service
    class RULES question
```

---

# Advanced Streaming & IoT Patterns

## IoT Data Processing Paths

| Requirement | Architecture |
|-------------|--------------|
| ML at edge (field devices) | SageMaker (train) -> IoT Greengrass (deploy) |
| Enrichment + analytics | IoT Core -> IoT Analytics (enrich) -> S3 -> SageMaker |
| Simple transform + storage | IoT Core -> Kinesis Firehose -> S3 |
| Real-time anomaly detection | IoT Core -> Kinesis Streams -> Kinesis Analytics (RCF) -> Alerts |
| Legacy mainframe + IoT | Storage Gateway (File/NFS) + Kinesis Firehose -> Lambda enrich |
| Encrypted IoT (healthcare) | Kinesis Data Streams -> KMS encrypt -> S3 |
| IoT for ML inference | IoT Core -> Firehose -> Lambda (serialize) -> SageMaker endpoint |

## Feature Store Streaming Sources

| Source | Supported | Notes |
|--------|-----------|-------|
| Apache Kafka | **Yes** | PutRecord API |
| Kinesis + Lambda | **Yes** | Lambda calls PutRecord |
| Kinesis Firehose → Online FeatureGroup | **Yes** | Direct integration |
| Apache Spark Streaming | **No** | NOT supported |
| Apache Spark ML Serving | **No** | NOT supported |
| Apache Flink | **No** | NOT directly supported |

> **Rule:** Feature Store streaming ingestion: Use Kafka OR Kinesis + Lambda. NOT Spark Streaming/Flink.

## Streaming Service Selection

| Need | Service |
|------|---------|
| Simple S3/Redshift delivery | Kinesis Data Firehose |
| Custom processing with consumers | Kinesis Data Streams |
| Replay capability | Kinesis Data Streams |
| Real-time analytics (SQL, windowing) | Kinesis Data Analytics (Flink) |
| Stream enrichment | Kinesis Data Analytics |
| Anomaly detection (RCF) | Kinesis Data Analytics |
| Kafka ecosystem | Amazon MSK |

## File Format Optimization

| Issue | Solution |
|-------|----------|
| Small files problem in S3 | Firehose + Parquet + Snappy |
| Columnar format for analytics | Firehose -> Parquet (not CSV/JSON) |
| Need compression | Firehose -> Lambda (GZIP) -> S3 |

---

# Advanced Data Lake & ETL

## Lake Formation Pipeline

```
Lake Formation Complete Pipeline:
1. Collect from disparate sources (APIs, databases, files)
2. Catalog with Glue Data Catalog
3. Transform and classify data
4. Load into S3 data lake
5. Governance and access control
```

## ETL Pipeline Patterns

| Scenario | Solution |
|----------|----------|
| One-time migration | AWS DMS |
| Scheduled ETL | Glue ETL jobs |
| Continuous replication | DMS with CDC |
| SQL Server to S3 | Data Pipeline -> S3 -> SageMaker |
| Merge multiple databases | Glue Crawler -> Glue ETL -> S3 |

## Glue FindMatches Labeling Requirements

**CRITICAL:** UTF-8 without BOM encoding
- CSV format
- First two columns: id, label_id
- Remaining columns: match data schema

## Query Performance Optimization

### Best File Formats for Athena

| Format | Recommendation |
|--------|----------------|
| Parquet | BEST - columnar, compression, partitioning |
| ORC | Good - columnar |
| CSV/TSV | Avoid - row-based, reads entire row |
| JSON | Avoid - nested structure, slow |
| LZO | Avoid - no columnar, no partitioning |

### Partitioning Strategy

Partition by common query filters:
- Date/time (year/month/day)
- Region/location
- Category/type

### File Size Optimization

- Optimal: 128 MB - 1 GB per file
- Too small: overhead, slow queries
- Too large: reduced parallelism

## Automation & Orchestration

| Pattern | Solution |
|---------|----------|
| Automated ETL on schedule | Glue Triggers (event or scheduled) |
| Complex workflows | Step Functions |
| S3 upload -> Glue job | Lambda (S3 trigger) -> Glue Crawler -> CloudWatch -> Glue ETL |

## Data Lake Best Practices

```
Storage Layer:
├─ S3 (most cost-effective)
├─ Partition by date/region
└─ Lifecycle: Standard -> IA -> Glacier

Catalog Layer:
├─ Glue Data Catalog (central metadata)
├─ Glue Crawlers (auto schema discovery)
└─ Lake Formation (governance)

Processing Layer:
├─ Glue ETL (serverless Spark)
├─ Athena (serverless SQL)
└─ EMR (complex transformations)

Consumption Layer:
├─ SageMaker (ML training)
├─ QuickSight (visualization)
└─ Redshift Spectrum (analytics)
```

## Streaming Quick Rules

```
IF IoT to cloud -> THEN IoT Core
IF IoT at edge -> THEN IoT Greengrass
IF simple S3 delivery -> THEN Kinesis Firehose
IF real-time analytics -> THEN Kinesis Analytics (Flink)
IF third-party HTTP endpoint -> THEN Firehose + Lambda
```

## Related Decisions

- [ML Algorithms Decisions](./ml-algorithms-decisions.md) - Algorithm selection
- [SageMaker Training Decisions](./sagemaker-training-decisions.md) - Training configuration
- [ML Evaluation & Security](./ml-evaluation-security-decisions.md) - Security patterns
- [Analytics Decisions](./analytics-decisions.md) - General analytics

---

## Quick Reference

1. **Streaming anomaly detection** -> Kinesis Data Analytics + RANDOM_CUT_FOREST
2. **Stream to S3** -> Kinesis Data Firehose
3. **Stream transformation** -> Firehose + Lambda (recordId, result, data)
4. **Schema discovery** -> Glue Crawlers
5. **Record matching/dedup** -> Glue FindMatches
6. **No-code data prep** -> Glue DataBrew
7. **Schema evolution** -> Glue DynamicFrames
8. **Real-time features** -> Feature Store Online
9. **Training features** -> Feature Store Offline
10. **Stream to features** -> Kinesis/Kafka + Lambda + PutRecord (NOT Spark Streaming/Flink)
11. **IoT to cloud** -> IoT Core Rules
12. **Edge ML** -> IoT Greengrass
13. **ACID on S3** -> Apache Iceberg
14. **CDC replication** -> AWS DMS
15. **Document search** -> Textract + Comprehend + Kendra
16. **Fraud matching** -> FindMatches (precisionRecall='RECALL', accuracyCost='ACCURACY')
17. **Accurate deduplication** -> FindMatches (precisionRecall='PRECISION', accuracyCost='ACCURACY')
18. **Custom transforms** -> Data Wrangler (Pandas, PySpark, SQL ONLY)
19. **Feature importance** -> Data Wrangler Quick Model visualization
20. **MongoDB streaming** -> Kinesis Firehose + Lambda (HTTP endpoint)
21. **Real-time JSON ingestion** -> Kinesis Streams + Firehose (most efficient)
22. **GZIP compression** -> Kinesis Firehose (Firehose writes, not Lambda)
23. **MQTT messages** -> IoT Core (Kafka or Firehose actions)
24. **Feature Store streaming** -> Firehose → Online FeatureGroup
