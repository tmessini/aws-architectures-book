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

## Agricultural IoT Decision

```mermaid
flowchart TD
    Start([Agricultural<br/>IoT Sensors]) --> Q1{Protocol?}

    Q1 -->|LoRaWAN / NB-IoT| IOT_CORE[IoT Core<br/>Native LoRaWAN]
    Q1 -->|Standard WiFi| DIRECT[Direct IoT Core]

    IOT_CORE --> SITEWISE[IoT SiteWise<br/>Asset modeling]
    SITEWISE --> METRICS[Computed metrics<br/>Aggregations]

    SITEWISE --> EVENTS[IoT Events<br/>Multi-source correlation]
    EVENTS --> ALERTS[Condition-based<br/>alerts]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1 question
    class IOT_CORE,DIRECT,SITEWISE,METRICS,EVENTS,ALERTS service
```

> **Key Decision:** Agricultural sensors (LoRaWAN/NB-IoT) → IoT Core + IoT SiteWise + IoT Events
> - IoT Core: Native LoRaWAN support
> - IoT SiteWise: Asset modeling + computed metrics
> - IoT Events: Multi-source correlation
> - ❌ NOT custom protocol handlers

## Offline Data Collection Decision

```mermaid
flowchart TD
    Start([Disconnected<br/>Data Collection]) --> Q1{Connectivity?}

    Q1 -->|Intermittent/None| SNOWBALL[Snowball Edge<br/>On-vehicle/on-site]
    Q1 -->|Periodic sync| DATASYNC[DataSync<br/>At depot/station]

    SNOWBALL --> COLLECT[Collect offline<br/>4TB+ per day]
    COLLECT --> DEPOT{At depot?}
    DEPOT -->|Yes| DATASYNC
    DATASYNC --> S3[Transfer to S3<br/>Nightly batch]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,DEPOT question
    class SNOWBALL,DATASYNC,COLLECT,S3 service
```

> **Key Decision:** Vehicle/field data with limited connectivity → Snowball Edge + DataSync
> - Snowball Edge: Collect offline (4TB+/day)
> - DataSync: Transfer at depot/station
> - ❌ NOT direct streaming (no connectivity)
> - ❌ NOT Storage Gateway (needs network)

## High-Volume Streaming Ingestion Decision

```mermaid
flowchart TD
    Start([10K+ sources<br/>per minute]) --> Q1{Output format?}

    Q1 -->|JSON to Parquet| KINESIS[Kinesis Streams<br/>+ Firehose]
    Q1 -->|Raw JSON| KDS_ONLY[Kinesis Streams<br/>only]

    KINESIS --> PARTITION{Partitioning}
    PARTITION --> DYNAMIC[Dynamic partitioning<br/>region/date/hour]
    PARTITION --> GLUE_CATALOG[Glue Data Catalog<br/>schema]

    KINESIS --> FEATURES[Native Parquet<br/>Snappy compression<br/>Serverless]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,PARTITION question
    class KINESIS,KDS_ONLY,DYNAMIC,GLUE_CATALOG service
    class FEATURES note
```

> **Key Decision:** High-volume JSON to Parquet → Kinesis Streams + Firehose
> - Native JSON → Parquet conversion
> - Dynamic partitioning by region/date
> - ❌ NOT API Gateway (rate limits at 10K+/min)
> - ❌ NOT custom NiFi (Kinesis is native)

## Feature Store Versioning and Time Travel Decision

```mermaid
flowchart TD
    Start([Feature Versioning<br/>+ Time Travel]) --> FS[SageMaker Feature Store<br/>+ EventTime]

    FS --> FEATURES{Features}
    FEATURES --> EVENTTIME[EventTime parameter<br/>enables time travel]
    FEATURES --> ONLINE[Online store<br/>real-time inference]
    FEATURES --> OFFLINE[Offline store<br/>batch training]
    FEATURES --> VERSION[Built-in versioning<br/>+ lineage tracking]

    FS --> USE_CASES[A/B testing<br/>Rollback<br/>Train/inference consistency]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class FS service
    class EVENTTIME,ONLINE,OFFLINE,VERSION,USE_CASES note
```

> **Key Decision:** Feature versioning + time travel + consistency → Feature Store + EventTime
> - EventTime enables time travel queries
> - ❌ NOT RDS/DynamoDB (no versioning/time travel)
> - ❌ NOT custom S3 (no managed consistency)

## Regulatory Reproducibility Decision

```mermaid
flowchart TD
    Start([Recreate Exact<br/>Past Training Data]) --> FS[Feature Store Offline<br/>+ EventTime]

    FS --> FEATURES{Features}
    FEATURES --> OFFLINE[Offline store<br/>all historical records]
    FEATURES --> TIME_TRAVEL[Time travel queries<br/>exact past values]
    FEATURES --> VERSION_CODE[Version-controlled<br/>Processing jobs]

    FS --> AUDIT[Complete audit trail<br/>data + code]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class FS service
    class OFFLINE,TIME_TRAVEL,VERSION_CODE,AUDIT note
```

> **Key Decision:** Regulatory reproducibility + compliance → Feature Store Offline + EventTime
> - Recreate exact training data at any point
> - Version-controlled processing for audit trail
> - ❌ NOT snapshots (no fine-grained time travel)

## Real-Time Streaming Features Decision

```mermaid
flowchart TD
    Start([Sub-Second<br/>Streaming Features]) --> PIPELINE[Kinesis Streams<br/>+ Managed Flink<br/>+ Feature Store Online]

    PIPELINE --> KINESIS[Kinesis Data Streams<br/>reliable ingest]
    KINESIS --> FLINK[Managed Flink<br/>windowed aggregations]
    FLINK --> ONLINE[Feature Store Online<br/>sub-second reads]

    PIPELINE --> BENEFITS[Native SageMaker integration<br/>Exactly-once processing]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class PIPELINE service
    class KINESIS,FLINK,ONLINE,BENEFITS note
```

> **Key Decision:** Sub-second windowed aggregations → Kinesis + Managed Flink + Feature Store Online
> - ❌ NOT Firehose (min 60s buffer)
> - ❌ NOT Lambda at high volume (throttling)

## Streaming Feature Quality Decision

```mermaid
flowchart TD
    Start([1M Events/Min<br/>Quality Validation]) --> PIPELINE[Kinesis Data Analytics<br/>+ Glue Data Quality]

    PIPELINE --> KDA[Real-time SQL<br/>quality validation]
    KDA --> GLUE_DQ[Glue Data Quality rules<br/>declarative]
    GLUE_DQ --> ROUTE{Route}
    ROUTE --> VALID[Valid → Feature Store]
    ROUTE --> DLQ[Failed → Dead letter queue]

    PIPELINE --> SCALE[Scales to 1M events/min]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class ROUTE question
    class PIPELINE,KDA,GLUE_DQ service
    class VALID,DLQ,SCALE note
```

> **Key Decision:** High-volume streaming quality → Kinesis Data Analytics + Glue DQ Rules
> - ❌ NOT Lambda (limits at 1M events/min)
> - ❌ NOT custom validation (use declarative rules)

## Automatic Feature Selection Decision

```mermaid
flowchart TD
    Start([500 Features<br/>Auto-Determine Optimal]) --> RFECV[SageMaker Processing<br/>+ scikit-learn RFECV]

    RFECV --> FEATURES{Method}
    FEATURES --> RFE[Recursive Feature<br/>Elimination]
    FEATURES --> CV[Cross-validation<br/>RFECV]
    FEATURES --> ESTIMATOR[Tree-based estimator<br/>Random Forest]

    RFECV --> OUTPUT[Auto-determines<br/>optimal feature count]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class RFECV service
    class RFE,CV,ESTIMATOR,OUTPUT note
```

> **Key Decision:** 500 features + auto-determine count → SageMaker Processing + RFECV
> - Evaluates features in model context
> - ❌ NOT PCA (not interpretable)
> - ❌ NOT manual selection (not scalable)

## Unified Data Catalog Decision

```mermaid
flowchart TD
    Start([20 Teams<br/>Hourly Updates]) --> CATALOG[Glue Data Catalog<br/>+ Crawlers + Lake Formation]

    CATALOG --> FEATURES{Features}
    FEATURES --> CENTRAL[Central metadata<br/>repository]
    FEATURES --> AUTO[Auto-discover<br/>structured + unstructured]
    FEATURES --> INCREMENTAL[Hourly incremental<br/>crawling]
    FEATURES --> ACCESS[Lake Formation<br/>access control]

    CATALOG --> TOOLS[Works with SageMaker<br/>EMR, Athena]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class CATALOG service
    class CENTRAL,AUTO,INCREMENTAL,ACCESS,TOOLS note
```

> **Key Decision:** Multi-team catalog + hourly updates → Glue Data Catalog + Crawlers + Lake Formation
> - Central metadata for all tools
> - Incremental crawling for updates

## Deeply Nested JSON Processing Decision

```mermaid
flowchart TD
    Start([Nested JSON<br/>20 Levels Deep]) --> GLUE[Glue DynamicFrames<br/>+ relationalize]

    GLUE --> FEATURES{Features}
    FEATURES --> DYNAMIC[DynamicFrames<br/>varying schemas]
    FEATURES --> FLATTEN[relationalize<br/>flattens nested JSON]
    FEATURES --> PARQUET[Parquet output<br/>reduces scan costs]
    FEATURES --> BOOKMARK[Job bookmarks<br/>incremental processing]

    GLUE --> CRAWLERS[Crawlers auto-detect<br/>schema evolution]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class GLUE service
    class DYNAMIC,FLATTEN,PARQUET,BOOKMARK,CRAWLERS note
```

> **Key Decision:** Deeply nested JSON + schema evolution → Glue DynamicFrames + relationalize()
> - Handles varying schemas automatically
> - ❌ NOT standard Spark DataFrames (schema issues)

## Complex JSONPath Queries Decision

```mermaid
flowchart TD
    Start([100M Docs<br/>Complex JSONPath]) --> DOCDB[Amazon DocumentDB<br/>+ Read Replicas]

    DOCDB --> FEATURES{Features}
    FEATURES --> NATIVE[Native JSONPath<br/>query support]
    FEATURES --> AUTO_INDEX[Auto-indexes all<br/>document attributes]
    FEATURES --> REPLICAS[Read replicas<br/>horizontal scaling]

    DOCDB --> LATENCY[Sub-second query<br/>response]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class DOCDB service
    class NATIVE,AUTO_INDEX,REPLICAS,LATENCY note
```

> **Key Decision:** Complex JSONPath + sub-second response → Amazon DocumentDB
> - Purpose-built for JSON documents
> - ❌ NOT DynamoDB (limited JSONPath)
> - ❌ NOT Athena (not sub-second)

## Columnar Analytics Optimization Decision

```mermaid
flowchart TD
    Start([10TB Daily<br/>20-30 of 200 Columns]) --> PARQUET[Parquet + Snappy<br/>+ 256 MB Block]

    PARQUET --> CONFIG{Configuration}
    CONFIG --> COLUMNAR[Columnar format<br/>read only needed columns]
    CONFIG --> SNAPPY[Snappy compression<br/>fast decompress]
    CONFIG --> BLOCK[256 MB block size<br/>better for wide tables]
    CONFIG --> STATS[Column statistics<br/>predicate pushdown]

    PARQUET --> SPLITTABLE[Splittable for<br/>parallel processing]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class PARQUET service
    class COLUMNAR,SNAPPY,BLOCK,STATS,SPLITTABLE note
```

> **Key Decision:** Wide table analytics + 30-min SLA → Parquet + Snappy + 256 MB block
> - ❌ NOT GZIP (slower decompress)
> - ❌ NOT CSV/JSON (row-based, reads everything)

## Real Estate Data Pipeline Decision

```mermaid
flowchart TD
    Start([Multi-Source<br/>Real Estate Data]) --> PIPELINE[Glue + DMS<br/>+ Comprehend]

    PIPELINE --> SOURCES{Sources}
    SOURCES --> SCRAPE[Glue Python shell<br/>web scraping]
    SOURCES --> API[Glue custom connectors<br/>RESO APIs]
    SOURCES --> DB[DMS<br/>database replication]

    PIPELINE --> PROCESS{Processing}
    PROCESS --> DEDUP[Glue ML transforms<br/>deduplication]
    PROCESS --> NLP[Comprehend<br/>NLP feature extraction]
    PROCESS --> INDEX[OpenSearch + Lambda<br/>less than 10 min index]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class SOURCES,PROCESS question
    class PIPELINE service
    class SCRAPE,API,DB,DEDUP,NLP,INDEX note
```

> **Key Decision:** Multi-source ingestion + NLP + dedup → Glue + DMS + Comprehend
> - Purpose-built services for each source type

## Sparse Data for Recommendations Decision

```mermaid
flowchart TD
    Start([10M Users x 1M Items<br/>0.01% Density]) --> TFRECORD[TFRecord<br/>+ tf.io.serialize_sparse]

    TFRECORD --> FEATURES{Features}
    FEATURES --> OPTIMAL[Optimal for sparse<br/>DL data]
    FEATURES --> SPARSE[Maintains sparse<br/>structure]
    FEATURES --> EFFICIENT[Only stores non-zero<br/>values + indices]

    TFRECORD --> INTEGRATION[Seamless with<br/>SageMaker + S3]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class TFRECORD service
    class OPTIMAL,SPARSE,EFFICIENT,INTEGRATION note
```

> **Key Decision:** 0.01% sparse recommendation data → TFRecord + serialize_sparse
> - ❌ NOT convert to dense (massive waste)
> - ❌ NOT CSV (doesn't preserve sparse structure)

## Comprehensive Data Lineage Decision

```mermaid
flowchart TD
    Start([Healthcare Regulatory<br/>RDS + S3 + IoT]) --> GLUE[Glue Data Quality<br/>+ Catalog Lineage<br/>+ Workflows]

    GLUE --> FEATURES{Features}
    FEATURES --> NATIVE[Native lineage<br/>tracking]
    FEATURES --> DEPS[Transformation<br/>dependencies captured]
    FEATURES --> DQ[Data Quality<br/>validation + monitoring]
    FEATURES --> SCHEMA[Data Catalog<br/>schema evolution]

    GLUE --> AUDIT[CloudTrail immutable logs<br/>EventBridge notifications]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class GLUE service
    class NATIVE,DEPS,DQ,SCHEMA,AUDIT note
```

> **Key Decision:** Healthcare regulatory lineage → Glue (Data Quality + Catalog + Workflows)
> - Serverless, minimal overhead
> - ❌ NOT Apache Atlas on EMR (high operational overhead)
> - ❌ NOT DataZone (business-level, not technical ML)
> - ❌ NOT custom Step Functions + Neptune

## Model Registry Access Control Decision

```mermaid
flowchart TD
    Start([Team-Based<br/>Model Access]) --> IAM[IAM Policies<br/>ModelPackageGroupName<br/>+ RequestTag]

    IAM --> FEATURES{Features}
    FEATURES --> GROUP[sagemaker:ModelPackageGroupName<br/>condition]
    FEATURES --> TAG[aws:RequestTag<br/>tag-based deployment]
    FEATURES --> ROLES[Team roles with<br/>restricted actions]
    FEATURES --> ACTIONS[CreateModel/CreateEndpoint<br/>controlled]

    IAM --> AUDIT[CloudTrail auto-audit<br/>all API calls]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class IAM service
    class GROUP,TAG,ROLES,ACTIONS,AUDIT note
```

> **Key Decision:** Team-based Model Registry access → IAM with ModelPackageGroupName + RequestTag
> - Native AWS, minimal overhead
> - ❌ NOT separate accounts per team

## Distributed Time-Window Features Decision

```mermaid
flowchart TD
    Start([50M Records<br/>2-Hour Deadline]) --> PROCESSING[SageMaker Processing<br/>+ PySpark]

    PROCESSING --> FEATURES{Features}
    FEATURES --> DISTRIBUTED[Distributed computing<br/>multi-instance]
    FEATURES --> PARALLEL[PySpark parallel<br/>time-window aggregations]
    FEATURES --> SHARDING[Macrosharding +<br/>microsharding]
    FEATURES --> SCALE[Scalable for<br/>50M records]

    PROCESSING --> BENEFIT[Better ML workflow<br/>integration]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class PROCESSING service
    class DISTRIBUTED,PARALLEL,SHARDING,SCALE,BENEFIT note
```

> **Key Decision:** 50M records + 2-hour deadline → SageMaker Processing + PySpark
> - ❌ NOT Data Wrangler (interactive tool, not for batch)

## Geospatial Features Decision

```mermaid
flowchart TD
    Start([5M Addresses<br/>Spatial Relationships]) --> PIPELINE[SageMaker Processing<br/>+ GeoPandas + H3<br/>+ Feature Store]

    PIPELINE --> FEATURES{Features}
    FEATURES --> GEOPANDAS[GeoPandas<br/>standard geospatial lib]
    FEATURES --> H3[H3 hexagonal indexing<br/>clustering]
    FEATURES --> ISO[Isochrones<br/>reachable service areas]
    FEATURES --> GEOHASH[Feature Store<br/>geohash partitioning]

    PIPELINE --> BENEFIT[Efficient spatial<br/>queries]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class PIPELINE service
    class GEOPANDAS,H3,ISO,GEOHASH,BENEFIT note
```

> **Key Decision:** 5M addresses + spatial features → Processing + GeoPandas + H3 + Feature Store
> - ❌ NOT quad-trees in-memory (doesn't scale)

## Incremental Data Loading Decision

```mermaid
flowchart TD
    Start([500 GB/Hour<br/>Exactly-Once]) --> HUDI[Apache Hudi MoR<br/>+ Glue + Timeline]

    HUDI --> FEATURES{Features}
    FEATURES --> INCREMENTAL[Hudi incremental<br/>processing]
    FEATURES --> EXACTLY[Exactly-once<br/>semantics built-in]
    FEATURES --> MOR[Merge-on-read<br/>optimized for writes]
    FEATURES --> BOOKMARK[Glue bookmarks<br/>state tracking]
    FEATURES --> TIMELINE[Hudi timeline<br/>time-travel queries]

    HUDI --> BENEFIT[Concurrent reads<br/>during writes]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class HUDI service
    class INCREMENTAL,EXACTLY,MOR,BOOKMARK,TIMELINE,BENEFIT note
```

> **Key Decision:** 500 GB/hr + exactly-once + time-travel → Apache Hudi MoR + Glue
> - ❌ NOT DMS (database migration tool)

## Data Standardization Decision

```mermaid
flowchart TD
    Start([10M Products<br/>Currency/Unit/Date]) --> DATABREW[Glue DataBrew<br/>+ Recipe Versioning<br/>+ CDC]

    DATABREW --> FEATURES{Features}
    FEATURES --> TRANSFORMS[250+ built-in<br/>transformations]
    FEATURES --> PARSE[Parse currencies<br/>convert units<br/>normalize dates]
    FEATURES --> VISUAL[Visual interface<br/>fast development]
    FEATURES --> VERSION[Recipe versioning<br/>audit trail]

    DATABREW --> INCREMENTAL[Incremental<br/>processing CDC]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class DATABREW service
    class TRANSFORMS,PARSE,VISUAL,VERSION,INCREMENTAL note
```

> **Key Decision:** 10M product standardization → Glue DataBrew + Recipe Versioning
> - ❌ NOT Athena SQL (complex standardization at scale)

## Multi-Source Healthcare ETL Decision

```mermaid
flowchart TD
    Start([CSV + XML + Text<br/>Entity Extraction]) --> GLUE[Glue Studio Visual ETL<br/>+ Custom Transforms]

    GLUE --> FEATURES{Features}
    FEATURES --> VISUAL[Visual ETL<br/>interface]
    FEATURES --> FORMATS[Multiple formats<br/>CSV, XML, text]
    FEATURES --> CUSTOM[Custom transforms<br/>entity extraction]
    FEATURES --> JOINS[Visual join<br/>operations]

    GLUE --> LINEAGE[Data Catalog<br/>automatic lineage]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class GLUE service
    class VISUAL,FORMATS,CUSTOM,JOINS,LINEAGE note
```

> **Key Decision:** Multi-source healthcare ETL → Glue Studio Visual ETL + Custom Transforms
> - Automatic lineage tracking

## High-Volume CDR Processing Decision

```mermaid
flowchart TD
    Start([50B CDRs/Day<br/>300% Spikes]) --> PIPELINE[Kinesis On-Demand<br/>+ Managed Flink<br/>+ DynamoDB + Firehose]

    PIPELINE --> COMPONENTS{Components}
    COMPONENTS --> KINESIS[Kinesis on-demand<br/>auto-handle spikes]
    COMPONENTS --> FLINK[Flink Table API<br/>stream-table joins]
    COMPONENTS --> DYNAMO[DynamoDB<br/>customer enrichment]
    COMPONENTS --> MASK[Flink masking<br/>anonymization]
    COMPONENTS --> FIREHOSE[Firehose dynamic<br/>partitioning by region]

    PIPELINE --> SLA[5-minute<br/>processing met]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class COMPONENTS question
    class PIPELINE service
    class KINESIS,FLINK,DYNAMO,MASK,FIREHOSE,SLA note
```

> **Key Decision:** 50B CDRs/day + 300% spikes → Kinesis + Flink + DynamoDB + Firehose
> - ❌ NOT Direct Connect (not for application ingestion)
> - ❌ NOT IoT Core (for IoT devices, not network switches)

## Educational Platform Streaming Decision

```mermaid
flowchart TD
    Start([5M Students<br/>SCORM/xAPI]) --> PIPELINE[Kinesis + Lambda<br/>+ CloudHSM + Analytics]

    PIPELINE --> COMPONENTS{Components}
    COMPONENTS --> STREAMS[Kinesis streams<br/>per data format]
    COMPONENTS --> LAMBDA[Lambda format<br/>normalization]
    COMPONENTS --> HSM[CloudHSM<br/>PII tokenization FERPA]
    COMPONENTS --> KDA[Kinesis Analytics<br/>real-time adaptive]
    COMPONENTS --> AGG[Firehose + Lambda<br/>hourly aggregation]

    PIPELINE --> OUTPUT[Redshift dashboards<br/>S3 + Glacier archival]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class COMPONENTS question
    class PIPELINE service
    class STREAMS,LAMBDA,HSM,KDA,AGG,OUTPUT note
```

> **Key Decision:** Educational SCORM/xAPI + FERPA → Kinesis + Lambda + CloudHSM
> - CloudHSM for PII tokenization compliance

## Kafka to Feature Store Decision

```mermaid
flowchart TD
    Start([Kafka 50K TPS<br/>Sub-Second]) --> PIPELINE[Managed Flink<br/>+ Lambda<br/>+ Feature Store]

    PIPELINE --> COMPONENTS{Components}
    COMPONENTS --> CONSUME[Flink consume<br/>Kafka topics]
    COMPONENTS --> AGGREGATE[Flink SQL windowed<br/>1min, 5min, 1hr]
    COMPONENTS --> PUTRECORD[Lambda PutRecord<br/>to Feature Store]

    PIPELINE --> RESULT[Sub-second latency<br/>50K TPS handled]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class COMPONENTS question
    class PIPELINE service
    class CONSUME,AGGREGATE,PUTRECORD,RESULT note
```

> **Key Decision:** Kafka 50K TPS + sub-second → Managed Flink + Lambda + Feature Store
> - ❌ NOT Glue Streaming (not sub-second)
> - ❌ NOT Kinesis Data Analytics SQL (deprecated)

## IoT Schema Evolution Decision

```mermaid
flowchart TD
    Start([Monthly New Sensors<br/>No Manual Work]) --> REGISTRY[Glue Schema Registry<br/>+ Feature Processor SDK]

    REGISTRY --> FEATURES{Features}
    FEATURES --> CENTRAL[Schema Registry<br/>centralized versions]
    FEATURES --> AVRO[Avro backward<br/>compatibility]
    FEATURES --> COMPAT[New fields don't<br/>break consumers]
    FEATURES --> SDK[Feature Processor SDK<br/>dynamic transformations]

    REGISTRY --> DECORATOR[@feature_processor<br/>auto-load, transform, ingest]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class REGISTRY service
    class CENTRAL,AVRO,COMPAT,SDK,DECORATOR note
```

> **Key Decision:** IoT schema evolution → Glue Schema Registry (Avro) + Feature Processor SDK
> - Backward compatible schema changes

## Isolated Camera Network Decision

```mermaid
flowchart TD
    Start([500 Cameras<br/>No Internet]) --> PANORAMA[Panorama + SageMaker<br/>+ IoT Greengrass]

    PANORAMA --> COMPONENTS{Components}
    COMPONENTS --> CAMERA[Panorama<br/>purpose-built for cameras]
    COMPONENTS --> LOCAL[Process multiple<br/>streams locally]
    COMPONENTS --> OFFLINE[No internet for<br/>inference]
    COMPONENTS --> TRAIN[SageMaker<br/>train models]
    COMPONENTS --> UPDATE[IoT Greengrass<br/>remote model updates]

    PANORAMA --> MANAGE[Systems Manager<br/>remote management]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class COMPONENTS question
    class PANORAMA service
    class CAMERA,LOCAL,OFFLINE,TRAIN,UPDATE,MANAGE note
```

> **Key Decision:** Isolated cameras + quarterly updates → Panorama + SageMaker + IoT Greengrass
> - ❌ NOT Kinesis Video Streams (needs internet)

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
> - Drop duplicates: Use Data Wrangler drop duplicates transform (NOT EMR)
> - Z-Score normalization: Use Glue DataBrew (standardizes to mean=0, std=1)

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

## JSON to Parquet Streaming Decision

```mermaid
flowchart TD
    Start([JSON Streaming]) --> Q1{Delivery need?}

    Q1 -->|S3 with format conversion| FIREHOSE[Kinesis Firehose<br/>JSON to Parquet]
    Q1 -->|Custom processing| STREAMS[Kinesis Streams<br/>+ Lambda]

    FIREHOSE --> CONFIG{Configuration}
    CONFIG --> FORMAT[Output format: Parquet<br/>Compression: Snappy]
    CONFIG --> BUFFER[Buffer hints:<br/>Size + Interval]

    FORMAT --> GLUE[Glue Data Catalog<br/>for schema]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,CONFIG question
    class FIREHOSE,STREAMS,FORMAT,BUFFER,GLUE service
```

> **Rule:** JSON to Parquet streaming: Use Kinesis Firehose (NOT Kinesis Streams) for format conversion. Configure output format=Parquet, compression=Snappy.

## IoT Weather Forecasting Decision

```mermaid
flowchart TD
    Start([Weather Forecasting]) --> INGEST{Data Ingestion}

    INGEST --> IOT[IoT Core<br/>Sensor data]
    IOT --> TIMESTREAM[Amazon Timestream<br/>Time series storage]

    TIMESTREAM --> ENRICH{Enrichment}
    ENRICH --> GEOSPATIAL[Geospatial ML<br/>Location features]
    ENRICH --> LOCATION[Location Service<br/>Coordinates]

    GEOSPATIAL --> DEEPAR[DeepAR<br/>Time series forecast]
    DEEPAR --> OUTPUT[Weather predictions<br/>with location context]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class INGEST,ENRICH question
    class IOT,TIMESTREAM,GEOSPATIAL,LOCATION,DEEPAR,OUTPUT service
```

> **Rule:** Weather forecasting with IoT sensors: IoT Core → Timestream → Geospatial ML (location enrichment) → DeepAR (NOT IoT Analytics for time series storage).

## Glue Data Quality Decision

```mermaid
flowchart TD
    Start([Data Quality Need]) --> Q1{Scale?}

    Q1 -->|Multi-tenant 1-5TB/day| GLUE_DQ[Glue Data Quality<br/>ML Anomaly Detection]
    Q1 -->|Small scale| CUSTOM[Custom Lambda<br/>validation]

    GLUE_DQ --> FEATURES{Features}
    FEATURES --> AUTO[Automatic anomaly<br/>detection]
    FEATURES --> CATALOG[Data Catalog level<br/>deployment]
    FEATURES --> TENANT[Tenant isolation<br/>maintained]
    FEATURES --> CW[CloudWatch + SNS<br/>built-in]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,FEATURES question
    class GLUE_DQ,CUSTOM service
    class AUTO,CATALOG,TENANT,CW note
```

> **Key Decision:** Multi-tenant + high volume + auto-detection → Glue Data Quality + ML Anomaly Detection
> - ML learns patterns (no manual rules)
> - Data Catalog level deployment
> - ❌ NOT Lambda (limits at 1-5TB/day)
> - ❌ NOT Model Monitor (model drift ≠ data quality)
> - ❌ NOT Apache Griffin on EMR (expensive per-tenant clusters)

## Glue Schema Registry Decision

```mermaid
flowchart TD
    Start([Schema Governance]) --> Q1{Protocol?}

    Q1 -->|Avro + Kinesis| GLUE_SR[Glue Schema Registry]
    Q1 -->|EventBridge events| EB_SR[EventBridge Schema<br/>Registry]

    GLUE_SR --> FEATURES{Features}
    FEATURES --> COMPAT[Compatibility modes<br/>backward/forward/full]
    FEATURES --> MULTI_ENV[Multiple registries<br/>per environment]
    FEATURES --> KINESIS[Seamless Kinesis<br/>integration]
    FEATURES --> AUTO_SER[Auto serialization/<br/>deserialization]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,FEATURES question
    class GLUE_SR,EB_SR service
    class COMPAT,MULTI_ENV,KINESIS,AUTO_SER note
```

> **Key Decision:** Avro + Kinesis + schema governance → Glue Schema Registry
> - Native Kinesis integration
> - Compatibility modes: backward, forward, full
> - ❌ NOT EventBridge Schema Registry (EventBridge events only)
> - ❌ NOT Confluent on EKS (Kubernetes overhead)

## Audio Feature Extraction Decision

```mermaid
flowchart TD
    Start([Audio to Features]) --> TRANSCRIBE[Amazon Transcribe<br/>Audio to text]

    TRANSCRIBE --> COMPREHEND[Amazon Comprehend]
    COMPREHEND --> FEATURES{Features}
    FEATURES --> SENTIMENT[Sentiment analysis]
    FEATURES --> ENTITIES[Entity extraction]
    FEATURES --> TOPICS[Key topics]

    TRANSCRIBE --> SPEAKER[Speaker diarization<br/>Identify speakers]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class TRANSCRIBE,COMPREHEND service
    class SENTIMENT,ENTITIES,TOPICS,SPEAKER note
```

> **Key Decision:** Audio → features with minimal code → Transcribe + Comprehend
> - Transcribe: Audio → text
> - Comprehend: Text → sentiment, entities, topics
> - ❌ NOT Batch + BERT + EMR (extensive custom code)
> - ❌ NOT Rekognition (images/video, not audio)

## Multi-Protocol Ingestion Decision

```mermaid
flowchart TD
    Start([Multi-Protocol<br/>Ingestion]) --> PROTOCOLS{Protocol}

    PROTOCOLS -->|EDI/AS2 40%| B2B[B2B Data<br/>Interchange]
    PROTOCOLS -->|REST 30%| APIGW[API Gateway]
    PROTOCOLS -->|SFTP 20%| TRANSFER[Transfer Family]
    PROTOCOLS -->|Email 10%| WORKMAIL[WorkMail + Lambda]

    B2B --> GLUE[Glue Workflows<br/>Transform + Validate]
    APIGW --> GLUE
    TRANSFER --> GLUE
    WORKMAIL --> GLUE

    GLUE --> AUDIT[CloudTrail + Glue<br/>Job Bookmarks]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class PROTOCOLS question
    class B2B,APIGW,TRANSFER,WORKMAIL,GLUE service
    class AUDIT note
```

> **Key Decision:** Multi-protocol ingestion → Purpose-built services
> - EDI/AS2 → B2B Data Interchange
> - REST → API Gateway
> - SFTP → Transfer Family
> - Email → WorkMail + Lambda
> - ❌ NOT DataSync (no AS2/REST)
> - ❌ NOT MSK + Kafka Connect (no AS2/email connectors)

## Keyword -> Service Mapping

| Keywords / Signals | Service | Reasoning |
|--------------------|---------|-----------|
| JSON to Parquet streaming | Kinesis Firehose | Built-in format conversion |
| drop duplicates | Data Wrangler | Drop duplicates transform |
| Z-Score normalization | Glue DataBrew | Standardization recipe |
| weather forecasting IoT | Timestream + Geospatial ML + DeepAR | Time series + location |
| multi-tenant data quality | Glue Data Quality + ML Anomaly Detection | Auto pattern learning |
| Avro schema governance | Glue Schema Registry | Kinesis integration |
| audio feature extraction | Transcribe + Comprehend | Minimal custom code |
| EDI/AS2 ingestion | B2B Data Interchange | Native protocol support |
| multi-protocol ingestion | B2B + API Gateway + Transfer Family | Purpose-built services |
| visual no-code data prep | Glue DataBrew | 250+ transformations |
| custom transforms | Data Wrangler | Pandas, PySpark, SQL only |
| feature importance visualization | Data Wrangler Quick Model | Quick insights before training |
| MongoDB streaming to S3 | Kinesis Firehose + Lambda | Lambda transforms → HTTP endpoint |
| real-time JSON ingestion | Kinesis Streams + Firehose | Most efficient for real-time |
| GZIP compression streaming | Kinesis Firehose | Firehose writes (not Lambda) |
| MQTT messages | IoT Core | Kafka or Firehose actions |
| real-time features ingestion | Firehose → Online FeatureGroup | Feature Store integration |
| real-time streaming analytics | Kinesis Data Analytics | SQL on streams |
| streaming anomaly detection | KDA + RANDOM_CUT_FOREST | Built-in ML function |
| agricultural LoRaWAN sensors | IoT Core + IoT SiteWise + IoT Events | Asset modeling + correlation |
| offline vehicle data 4TB+/day | Snowball Edge + DataSync | Collect offline, sync at depot |
| 10K+ sources/minute JSON to Parquet | Kinesis Streams + Firehose | Dynamic partitioning |
| disconnected data collection | Snowball Edge | On-site collection |
| feature versioning + time travel | Feature Store + EventTime | A/B testing, rollback |
| regulatory reproducibility | Feature Store Offline + EventTime | Audit trail compliance |
| sub-second streaming features | Kinesis + Managed Flink + Feature Store Online | Windowed aggregations |
| streaming feature quality 1M/min | Kinesis Data Analytics + Glue DQ | Declarative validation |
| 500 features auto-selection | SageMaker Processing + RFECV | Auto-determines optimal count |
| unified catalog 20 teams | Glue Data Catalog + Crawlers + Lake Formation | Central metadata |
| nested JSON 20 levels | Glue DynamicFrames + relationalize() | Flatten + Parquet output |
| complex JSONPath 100M docs | Amazon DocumentDB + Read Replicas | Sub-second response |
| columnar analytics 200 columns | Parquet + Snappy + 256 MB block | Predicate pushdown |
| multi-source real estate | Glue + DMS + Comprehend | Web scraping + API + DB |
| sparse data 0.01% density | TFRecord + serialize_sparse | Only stores non-zero values |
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
25. **JSON to Parquet** -> Kinesis Firehose (format conversion + Snappy compression)
26. **Drop duplicates** -> Data Wrangler drop duplicates transform (NOT EMR)
27. **Z-Score normalization** -> Glue DataBrew (standardization recipe)
28. **Weather forecasting IoT** -> Timestream + Geospatial ML + DeepAR
29. **Multi-tenant data quality** -> Glue Data Quality + ML Anomaly Detection
30. **Avro + Kinesis schema governance** -> Glue Schema Registry
31. **Audio to features** -> Transcribe + Comprehend (minimal code)
32. **Visual no-code data prep** -> Glue DataBrew (250+ transformations)
33. **EDI/AS2 protocol** -> AWS B2B Data Interchange
34. **Multi-protocol ingestion** -> B2B + API Gateway + Transfer Family + WorkMail
35. **Agricultural LoRaWAN sensors** -> IoT Core + IoT SiteWise + IoT Events
36. **Offline vehicle data (4TB+/day)** -> Snowball Edge + DataSync at depot
37. **High-volume (10K+/min) JSON to Parquet** -> Kinesis Streams + Firehose (dynamic partitioning)
38. **Disconnected data collection** -> Snowball Edge (on-site collection)
39. **Feature versioning + time travel** -> Feature Store + EventTime
40. **Regulatory reproducibility** -> Feature Store Offline + EventTime (audit trail)
41. **Sub-second streaming features** -> Kinesis + Managed Flink + Feature Store Online
42. **Streaming quality 1M events/min** -> Kinesis Data Analytics + Glue DQ Rules
43. **500 features auto-selection** -> SageMaker Processing + RFECV
44. **Unified catalog 20+ teams** -> Glue Data Catalog + Crawlers + Lake Formation
45. **Deeply nested JSON (20 levels)** -> Glue DynamicFrames + relationalize()
46. **Complex JSONPath queries** -> Amazon DocumentDB + Read Replicas
47. **Columnar analytics 200 columns** -> Parquet + Snappy + 256 MB block
48. **Multi-source real estate pipeline** -> Glue + DMS + Comprehend
49. **Sparse data 0.01% density** -> TFRecord + serialize_sparse
