# ML Evaluation & Security Decision Tree

> **Purpose:** Choose the right evaluation metrics, validation strategies, and security configurations for ML workloads.

## Evaluation Metric Decision

```mermaid
flowchart TD
    Start([Choose Metric]) --> Q1{Problem type?}

    Q1 -->|Binary classification| Q2{Priority?}
    Q1 -->|Multi-class| Q3{Evaluation scope?}
    Q1 -->|Regression| Q4{Outlier sensitivity?}
    Q1 -->|Ranking| AUC[AUC-ROC]

    Q2 -->|Balanced precision/recall| F1[F1 Score]
    Q2 -->|False positive cost high| PRECISION[Precision]
    Q2 -->|False negative cost high| RECALL[Recall]
    Q2 -->|Overall discrimination| AUC

    Q3 -->|Overall accuracy| ACCURACY[Accuracy]
    Q3 -->|Per-class performance| PER_CLASS[Per-class<br/>Precision/Recall/F1]

    Q4 -->|Robust to outliers| MAE[MAE<br/>Mean Absolute Error]
    Q4 -->|Penalize large errors| MSE[MSE/RMSE]

    %% Styling
    classDef metric fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3,Q4 question
    class F1,PRECISION,RECALL,AUC,ACCURACY,PER_CLASS,MAE,MSE metric
```

## Cross-Validation Decision

```mermaid
flowchart TD
    Start([Validation Strategy]) --> Q1{Data type?}

    Q1 -->|Time series| TIMESPLIT[TimeSeriesSplit<br/>Preserve temporal order]
    Q1 -->|Tabular, i.i.d.| KFOLD[K-Fold<br/>Cross-validation]
    Q1 -->|Small dataset| LOOCV[Leave-One-Out<br/>CV]
    Q1 -->|Imbalanced classes| STRATIFIED[Stratified<br/>K-Fold]

    TIMESPLIT --> TS_NOTE[Train on past<br/>Validate on future]
    KFOLD --> K_NOTE[k=5 or k=10<br/>typical choices]

    Start --> Q2{Hyperparameter tuning?}
    Q2 -->|Yes| NESTED[Nested CV<br/>Inner + Outer loops]
    Q2 -->|No| SIMPLE[Simple holdout<br/>or single CV]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class TIMESPLIT,KFOLD,LOOCV,STRATIFIED,NESTED,SIMPLE method
    class TS_NOTE,K_NOTE note
```

## Model Explainability Decision

```mermaid
flowchart TD
    Start([Explainability Need]) --> Q1{Data type?}

    Q1 -->|Image classification| GRADIENT[Gradient-based<br/>Attribution Methods]
    Q1 -->|Tabular data| SHAP[SHAP Values]
    Q1 -->|Text| ATTENTION[Attention<br/>Visualization]

    GRADIENT --> METHODS{Method?}
    METHODS -->|Integrated Gradients| IG[Integrated Gradients<br/>Saliency maps]
    METHODS -->|Class activation| GRADCAM[GradCAM<br/>Heatmaps]

    IG --> OUTPUT[Visual heatmaps showing<br/>which PIXELS influenced decision]
    GRADCAM --> OUTPUT

    SHAP --> SHAP_USE[Global feature importance<br/>Local explanations]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,METHODS question
    class GRADIENT,SHAP,ATTENTION,IG,GRADCAM method
    class OUTPUT,SHAP_USE note
```

> **Rules:**
> - Image misclassification + stakeholder trust → Integrated Gradients / GradCAM saliency maps
> - PCA is NOT for explaining individual predictions (dimensionality reduction only)
> - Global SHAP on pixels is NOT meaningful for individual images (better for tabular)
> - Counterfactual examples show decision boundaries but don't explain actual model features

## SageMaker Clarify Feature Interaction Decision

```mermaid
flowchart TD
    Start([Feature Analysis Need]) --> Q1{Analysis type?}

    Q1 -->|Feature interactions| CLARIFY[SageMaker Clarify<br/>PDPs + SHAP]
    Q1 -->|Pre-training analysis| WRANGLER[Data Wrangler<br/>VIF + correlations]
    Q1 -->|Business metrics| QUICKSIGHT[QuickSight<br/>ML Insights]

    CLARIFY --> OUTPUTS{Outputs}
    OUTPUTS -->|Marginal effects| PDP[Partial Dependence<br/>Plots]
    OUTPUTS -->|Feature importance| SHAP[SHAP Interaction<br/>Values]
    OUTPUTS -->|Individual| LOCAL[Local explanations]
    OUTPUTS -->|Aggregated| GLOBAL[Global explanations]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,OUTPUTS question
    class CLARIFY,WRANGLER,QUICKSIGHT method
    class PDP,SHAP,LOCAL,GLOBAL note
```

> **Key Distinction:**
> - **Data Wrangler** = PRE-training (VIF, correlations)
> - **SageMaker Clarify** = POST-training (PDPs, SHAP)
> - **QuickSight** = Business forecasting, NOT model explainability

## Pre-Training Bias Detection Decision

```mermaid
flowchart TD
    Start([Bias Detection]) --> Q1{Stage?}

    Q1 -->|Before training| PRE[Clarify Pre-Training<br/>Bias Analysis]
    Q1 -->|After training| POST[Clarify Post-Training<br/>Bias Analysis]
    Q1 -->|In production| MONITOR[Model Monitor<br/>Bias Drift]

    PRE --> METRICS{Bias Metrics}
    METRICS -->|Class distribution| DP[Demographic Parity]
    METRICS -->|Outcome ratios| DI[Disparate Impact]
    METRICS -->|Approval rates| CI[Class Imbalance]

    PRE --> FACETS[Configure facet groups<br/>for sensitive attributes]
    FACETS --> REPORT[Visual reports in<br/>SageMaker Studio]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,METRICS question
    class PRE,POST,MONITOR method
    class DP,DI,CI,FACETS,REPORT note
```

> **Key Decision:** Pre-training bias detection → SageMaker Clarify
> - Computes Demographic Parity, Disparate Impact, Class Imbalance
> - No trained model required (analyzes data)
> - ❌ NOT Model Monitor (production drift, not pre-deployment)
> - ❌ NOT Data Wrangler (target leakage ≠ bias)

## Inference Data Capture Decision

```mermaid
flowchart TD
    Start([Production<br/>Monitoring]) --> CAPTURE[DataCaptureConfig<br/>on endpoint]

    CAPTURE --> CONFIG{Configuration}
    CONFIG --> SAMPLE[SamplingPercentage<br/>e.g., 10%]
    CONFIG --> ENCRYPT[KmsKeyId<br/>for encryption]
    CONFIG --> DEST[DestinationS3Uri<br/>compliant storage]

    CAPTURE --> MONITOR[Model Monitor<br/>scheduled jobs]
    MONITOR --> DRIFT[Detect data drift<br/>quality issues]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class CAPTURE,MONITOR config
    class SAMPLE,ENCRYPT,DEST,DRIFT note
```

> **Key Decision:** Capture inference data + encrypt + sample → DataCaptureConfig
> - SamplingPercentage controls volume
> - KmsKeyId for encryption at rest
> - Feeds Model Monitor for drift detection

## API Audit with Tamper-Proof Retention Decision

```mermaid
flowchart TD
    Start([API Audit<br/>7 Year Retention]) --> CLOUDTRAIL[CloudTrail + S3 Object Lock<br/>+ CloudWatch Alarms]

    CLOUDTRAIL --> FEATURES{Features}
    FEATURES --> ALL_API[CloudTrail<br/>ALL API calls logged]
    FEATURES --> INTEGRITY[Integrity validation<br/>tamper-proof]
    FEATURES --> LOCK[S3 Object Lock<br/>7-year retention]
    FEATURES --> ALARMS[CloudWatch alarms<br/>unauthorized access]

    LOCK --> WORM[WORM compliance<br/>cannot bypass]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class CLOUDTRAIL config
    class ALL_API,INTEGRITY,LOCK,ALARMS,WORM note
```

> **Key Decision:** API audit + tamper-proof + 7 years → CloudTrail + S3 Object Lock
> - ❌ NOT CloudWatch Logs (no tamper-proof)
> - ❌ NOT VPC Flow Logs (network, not API)
> - ❌ NOT AWS Config (compliance, not API calls)

## SageMaker Security Monitoring Decision

```mermaid
flowchart TD
    Start([Suspicious Activity<br/>SOC Integration]) --> GUARDDUTY[GuardDuty + EventBridge<br/>+ SNS]

    GUARDDUTY --> FEATURES{Features}
    FEATURES --> DETECT[Auto-detect anomalous<br/>API calls]
    FEATURES --> PATTERNS[Unusual data<br/>access patterns]
    FEATURES --> FILTER[EventBridge<br/>filter by severity]
    FEATURES --> NOTIFY[SNS<br/>notify security team]

    GUARDDUTY --> SOC[Firehose → SOC<br/>CloudTrail logs]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class GUARDDUTY config
    class DETECT,PATTERNS,FILTER,NOTIFY,SOC note
```

> **Key Decision:** SageMaker security monitoring + SOC → GuardDuty + EventBridge + SNS
> - Auto-detects anomalous SageMaker activity
> - Firehose for SOC integration

## HIPAA-Compliant Data Transformation Decision

```mermaid
flowchart TD
    Start([HIPAA Transform<br/>PII Masking]) --> DATABREW[Glue DataBrew + KMS<br/>+ Lake Formation]

    DATABREW --> FEATURES{Features}
    FEATURES --> PII[Built-in PII<br/>handling]
    FEATURES --> MASK[Data masking<br/>transformations]
    FEATURES --> KMS[Customer-managed KMS<br/>encryption control]
    FEATURES --> LF[Native Lake Formation<br/>integration]

    DATABREW --> AUDIT[CloudTrail<br/>comprehensive logs]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class DATABREW config
    class PII,MASK,KMS,LF,AUDIT note
```

> **Key Decision:** HIPAA transformation + PII + masking → Glue DataBrew + KMS + Lake Formation
> - Built-in PII detection and masking

## Edge Computer Vision Decision

```mermaid
flowchart TD
    Start([Security Cameras<br/>No Internet]) --> PANORAMA[AWS Panorama<br/>+ Rekognition Custom Labels]

    PANORAMA --> FEATURES{Features}
    FEATURES --> PURPOSE[Purpose-built<br/>for cameras]
    FEATURES --> OFFLINE[No internet<br/>required]
    FEATURES --> MODEL[Rekognition<br/>PPE detection model]
    FEATURES --> LOCAL[Local real-time<br/>inference]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class PANORAMA config
    class PURPOSE,OFFLINE,MODEL,LOCAL note
```

> **Key Decision:** Edge cameras + no internet → AWS Panorama + Rekognition Custom Labels
> - ❌ NOT Rekognition on Outposts (not available)
> - ❌ NOT cloud inference (needs internet)

## Target Leakage Detection Decision

```mermaid
flowchart TD
    Start([High Train Accuracy<br/>Low Production]) --> WRANGLER[Data Wrangler<br/>Target Leakage Analysis]

    WRANGLER --> DETECTS{Detects}
    DETECTS --> SUSPICIOUS[Suspiciously predictive<br/>features]
    DETECTS --> OUTCOME[Features that are<br/>outcome variables]
    DETECTS --> UNAVAILABLE[Not available at<br/>prediction time]

    WRANGLER --> FIX[Remove leaked<br/>feature from training]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class DETECTS question
    class WRANGLER method
    class SUSPICIOUS,OUTCOME,UNAVAILABLE,FIX note
```

> **Key Decision:** High train / low production accuracy → Data Wrangler Target Leakage Analysis
> - Identifies features derived from target

## Data Wrangler Balance Transform Decision

```mermaid
flowchart TD
    Start([2% Minority Class<br/>Poor Recall]) --> BALANCE[Data Wrangler<br/>Balance Transform]

    BALANCE --> METHOD{Method}
    METHOD --> OVERSAMPLE[Random oversample<br/>duplicate minority]
    METHOD --> RATIO[Achieves balanced<br/>ratio 1:1]
    METHOD --> PRESERVE[Preserves all<br/>majority class data]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class METHOD question
    class BALANCE method
    class OVERSAMPLE,RATIO,PRESERVE note
```

> **Key Decision:** Imbalanced classification in Data Wrangler → Balance Transform + Random Oversample
> - Built-in balance data transform

## Data Wrangler PCA Visualization Decision

```mermaid
flowchart TD
    Start([1000 Features<br/>2D Visualization]) --> WRANGLER[Data Wrangler PCA<br/>+ Scatter Plot]

    WRANGLER --> FEATURES{Features}
    FEATURES --> PCA[Built-in PCA<br/>transform]
    FEATURES --> SCATTER[Scatter plot<br/>visualization]
    FEATURES --> NOCODE[No code<br/>required]
    FEATURES --> SERVERLESS[Serverless<br/>minimal overhead]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class WRANGLER method
    class PCA,SCATTER,NOCODE,SERVERLESS note
```

> **Key Decision:** High-dim visualization (least overhead) → Data Wrangler PCA + Scatter Plot
> - No code required

## Model Performance Monitoring Decision

```mermaid
flowchart TD
    Start([500 Stores<br/>Daily Metrics]) --> PIPELINE[S3 + Glue ETL<br/>+ QuickSight ML Anomaly]

    PIPELINE --> COMPONENTS{Components}
    COMPONENTS --> GLUE[Glue ETL<br/>daily metric calculation]
    COMPONENTS --> QS[QuickSight<br/>interactive dashboards]
    COMPONENTS --> ML[ML-powered<br/>anomaly detection]

    PIPELINE --> OUTPUT[Auto-identify<br/>underperforming stores]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class COMPONENTS question
    class PIPELINE service
    class GLUE,QS,ML,OUTPUT note
```

> **Key Decision:** Multi-store performance monitoring → S3 + Glue + QuickSight ML Anomaly
> - Serverless, minimal overhead

## Image to Description Generation Decision

```mermaid
flowchart TD
    Start([Product Images<br/>to Descriptions]) --> PIPELINE[Rekognition + Bedrock FM]

    PIPELINE --> REK[Rekognition<br/>detect labels, scenes]
    REK --> BEDROCK[Bedrock FM<br/>generate descriptions]

    PIPELINE --> OUTPUT[Natural language<br/>product descriptions]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class PIPELINE,REK,BEDROCK service
    class OUTPUT note
```

> **Key Decision:** Image → natural language descriptions → Rekognition + Bedrock FM
> - Serverless, minimal overhead

## Multi-Label Classification Features Decision

```mermaid
flowchart TD
    Start([Products Multiple<br/>Categories]) --> FEATURES[Binary + Co-occurrence<br/>+ Label TF-IDF]

    FEATURES --> TYPES{Feature Types}
    TYPES --> BINARY[Binary indicators<br/>direct label info]
    TYPES --> COOCCUR[Co-occurrence<br/>label correlations]
    TYPES --> TFIDF[Label-specific TF-IDF<br/>per-label term importance]

    FEATURES --> PROCESS[SageMaker Processing<br/>scalable]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class TYPES question
    class FEATURES method
    class BINARY,COOCCUR,TFIDF,PROCESS note
```

> **Key Decision:** Multi-label classification features → Binary + Co-occurrence + Label-Specific TF-IDF
> - Captures label correlations

## NLP Semantic Drift Detection Decision

```mermaid
flowchart TD
    Start([Chatbot Response<br/>Quality Degradation]) --> DRIFT[Embedding Similarity<br/>Monitoring]

    DRIFT --> CONFIG{Configuration}
    CONFIG --> EMBED[Compute embeddings<br/>for responses]
    CONFIG --> SIMILARITY[Cosine similarity<br/>to reference set]
    CONFIG --> THRESHOLD[Threshold-based<br/>alerts]
    CONFIG --> SCHEDULE[Daily/weekly<br/>Model Monitor job]

    DRIFT --> OUTPUT[Detect semantic<br/>drift in responses]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class DRIFT method
    class EMBED,SIMILARITY,THRESHOLD,SCHEDULE,OUTPUT note
```

> **Key Decision:** NLP response quality monitoring → Embedding Similarity + Model Monitor
> - Compute embeddings and track cosine similarity
> - ❌ NOT lexical metrics alone (miss semantic changes)

## Manufacturing Visual Inspection Drift Decision

```mermaid
flowchart TD
    Start([CV Defect Detection<br/>New Product Line]) --> MONITOR[Pattern Monitoring<br/>+ Baseline Update]

    MONITOR --> CONFIG{Configuration}
    CONFIG --> VISUAL[Track defect<br/>pattern distribution]
    CONFIG --> NEW_BASELINE[Update baseline for<br/>new product lines]
    CONFIG --> DRIFT[Monitor for<br/>pattern drift]
    CONFIG --> RETRAIN[Trigger retraining<br/>when drift detected]

    MONITOR --> CONTINUOUS[Continuous quality<br/>monitoring pipeline]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class MONITOR method
    class VISUAL,NEW_BASELINE,DRIFT,RETRAIN,CONTINUOUS note
```

> **Key Decision:** Manufacturing CV monitoring → Pattern distribution + baseline updates
> - Update baselines for new product lines
> - Monitor defect pattern drift

## Per-Segment Model Monitoring Decision

```mermaid
flowchart TD
    Start([Multi-Segment<br/>Model Monitoring]) --> SEGMENT[Per-Segment<br/>Quality + Drift Monitors]

    SEGMENT --> CONFIG{Configuration}
    CONFIG --> SEPARATE[Separate monitors<br/>per customer segment]
    CONFIG --> THRESHOLDS[Segment-specific<br/>thresholds]
    CONFIG --> ALERTS[Per-segment<br/>alerting]
    CONFIG --> FAIRNESS[Track segment<br/>fairness metrics]

    SEGMENT --> BENEFIT[Catch segment-specific<br/>degradation early]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class SEGMENT method
    class SEPARATE,THRESHOLDS,ALERTS,FAIRNESS,BENEFIT note
```

> **Key Decision:** Multi-segment models → Per-segment quality and drift monitors
> - Segment-specific thresholds
> - ❌ NOT aggregate monitoring only (hides segment issues)

## VPC PII Masking for Feature Store Decision

```mermaid
flowchart TD
    Start([Feature Store<br/>PII Protection]) --> MASK[VPC + Masking<br/>Before Ingestion]

    MASK --> CONFIG{Configuration}
    CONFIG --> VPC[VPC-only<br/>Feature Store access]
    CONFIG --> TRANSFORM[Transform/mask PII<br/>before ingestion]
    CONFIG --> KMS[KMS encryption<br/>for stored features]
    CONFIG --> IAM[Least privilege<br/>IAM roles]

    MASK --> RESULT[Protected feature<br/>storage]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class MASK config
    class VPC,TRANSFORM,KMS,IAM,RESULT note
```

> **Key Decision:** Feature Store PII protection → VPC + mask before ingestion + KMS
> - Transform PII before Feature Store ingestion
> - ❌ NOT store raw PII in Feature Store

## Feature Store Column-Level Security Decision

```mermaid
flowchart TD
    Start([Column-Level<br/>Access Control]) --> LAKEFORM[Lake Formation<br/>Column Permissions]

    LAKEFORM --> CONFIG{Configuration}
    CONFIG --> COLUMNS[Grant access to<br/>specific columns only]
    CONFIG --> ROLES[Role-based<br/>column access]
    CONFIG --> AUDIT[CloudTrail<br/>access logging]
    CONFIG --> SENSITIVE[Hide sensitive<br/>columns from roles]

    LAKEFORM --> USECASE[Data scientists see<br/>features, not PII]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class LAKEFORM config
    class COLUMNS,ROLES,AUDIT,SENSITIVE,USECASE note
```

> **Key Decision:** Column-level Feature Store access → Lake Formation column permissions
> - Role-based column access
> - Hide sensitive columns from certain roles

## Auditable Explainability Decision

```mermaid
flowchart TD
    Start([SHAP Values<br/>Regulatory Audit]) --> AUDIT[S3 Object Lock<br/>+ KMS + CloudTrail]

    AUDIT --> CONFIG{Configuration}
    CONFIG --> LOCK[S3 Object Lock<br/>tamper-proof storage]
    CONFIG --> KMS[KMS encryption<br/>for explanations]
    CONFIG --> TRAIL[CloudTrail<br/>access logging]
    CONFIG --> RETENTION[7+ year<br/>retention policy]

    AUDIT --> RESULT[Immutable SHAP<br/>explanation archive]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class AUDIT config
    class LOCK,KMS,TRAIL,RETENTION,RESULT note
```

> **Key Decision:** Auditable model explanations → S3 Object Lock + KMS + CloudTrail
> - Immutable, tamper-proof storage
> - ❌ NOT standard S3 (can be modified)

## Disaster-Resilient ML Pipeline Decision

```mermaid
flowchart TD
    Start([RPO 1h / RTO 4h<br/>ML Pipeline]) --> DR[AWS Backup + Step Functions<br/>+ Cross-Region Replication]

    DR --> CONFIG{Configuration}
    CONFIG --> BACKUP[AWS Backup<br/>hourly snapshots]
    CONFIG --> CRR[Cross-Region S3<br/>replication]
    CONFIG --> CFN[CloudFormation<br/>StackSets]
    CONFIG --> SF[Step Functions<br/>recovery orchestration]

    DR --> RESULT[Meet RPO/RTO<br/>requirements]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class DR config
    class BACKUP,CRR,CFN,SF,RESULT note
```

> **Key Decision:** RPO 1h / RTO 4h → AWS Backup + Cross-Region + Step Functions
> - Hourly backups meet 1h RPO
> - Step Functions orchestrate 4h recovery

## Pipeline Model Registration Decision

```mermaid
flowchart TD
    Start([SageMaker Pipeline]) --> TRAIN[TrainingStep]
    TRAIN --> EVAL[EvaluationStep]
    EVAL --> COND{Metrics Pass?}

    COND -->|Yes| REGISTER[RegisterModel Step<br/>REQUIRED]
    COND -->|No| FAIL[Pipeline Fails]

    REGISTER --> METADATA{Metadata}
    METADATA --> TECH[ModelMetrics<br/>Technical metrics]
    METADATA --> BIZ[CustomerMetadataProperties<br/>Business tags]

    REGISTER --> REGISTRY[Model Registry<br/>with versioning]

    %% Styling
    classDef step fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class COND,METADATA question
    class TRAIN,EVAL,REGISTER,FAIL step
    class TECH,BIZ,REGISTRY note
```

> **Key Decision:** Auto-register models with custom metadata → RegisterModel step
> - ModelMetrics for technical metrics (accuracy, F1)
> - CustomerMetadataProperties for business tags
> - Required for Model Registry versioning

## Learning Curves Decision

```mermaid
flowchart TD
    Start([Diagnose Model]) --> PLOT[Plot BOTH training<br/>AND validation curves]

    PLOT --> Q1{Curve pattern?}

    Q1 -->|Curves diverge| HIGH_VAR[High Variance<br/>OVERFITTING]
    Q1 -->|Curves plateau together| HIGH_BIAS[High Bias<br/>UNDERFITTING]
    Q1 -->|Curves converge| GOOD[Good fit]

    HIGH_VAR --> FIX_OV{Fix overfitting}
    FIX_OV -->|Neural network| DROPOUT[Apply Dropout<br/>+ L2 regularization]
    FIX_OV -->|Tree-based| TREE_REG[Reduce max_depth<br/>Increase min_samples]

    HIGH_BIAS --> FIX_UN{Fix underfitting}
    FIX_UN -->|More capacity| CAPACITY[Increase model complexity]
    FIX_UN -->|Better features| FEATURES[Engineer better features]

    %% Styling
    classDef diagnosis fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef fix fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,FIX_OV,FIX_UN question
    class PLOT,HIGH_VAR,HIGH_BIAS,GOOD diagnosis
    class DROPOUT,TREE_REG,CAPACITY,FEATURES fix
```

> **Rules:**
> - ALWAYS plot BOTH training AND validation vs dataset size AND epochs
> - Diverging curves = overfitting → Dropout + L2 regularization
> - Plateauing curves = underfitting → Increase capacity / better features
> - Only validation + early stopping is NOT enough (can't distinguish overfit vs underfit)
> - Minimizing gap between curves may select underfitting models

## Heteroscedasticity Decision

```mermaid
flowchart TD
    Start([Regression Evaluation]) --> Q1{Residual pattern?}

    Q1 -->|Funnel-shaped residuals| HETERO[Heteroscedasticity<br/>Variance changes with prediction]
    Q1 -->|Uniform spread| HOMO[Homoscedasticity<br/>Constant variance - OK]

    HETERO --> FIX{Fix approach}
    FIX -->|Transform target| LOG[Log transformation<br/>on target variable]
    FIX -->|Evaluate properly| MAPE[Use MAPE metric<br/>Scale-independent]

    LOG --> VERIFY[Verify homoscedasticity<br/>in residual plots]

    %% Styling
    classDef issue fill:#FFB6C1,stroke:#DC143C,stroke-width:2px,color:#000000
    classDef fix fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,FIX question
    class HETERO issue
    class HOMO,LOG,MAPE,VERIFY fix
```

> **Rules:**
> - Funnel-shaped residuals = heteroscedasticity → Log transform target + MAPE
> - MAPE provides scale-independent, business-interpretable evaluation (%)
> - Removing outliers doesn't fix heteroscedasticity (RMSE is scale-dependent)
> - Adding polynomial features without addressing root cause may cause overfitting
> - Separate models (low/high revenue) = unnecessary complexity

## Class Imbalance Decision

```mermaid
flowchart TD
    Start([Class Imbalance]) --> Q1{Imbalance severity?}

    Q1 -->|Extreme 0.5% minority| WEIGHTS[Class Weights<br/>in Loss Function]
    Q1 -->|Moderate 5-20%| Q2{Approach?}
    Q1 -->|Mild 20-40%| STRATIFIED[Stratified<br/>Sampling]

    Q2 -->|Oversampling| SMOTE[SMOTE<br/>Synthetic samples]
    Q2 -->|Undersampling| UNDER[Random<br/>Undersampling]
    Q2 -->|Cost-sensitive| WEIGHTS

    WEIGHTS --> FORMULA[weight = 1/class_frequency<br/>fraud: 1/0.005 = 200<br/>normal: 1/0.995 = 1]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class WEIGHTS,SMOTE,UNDER,STRATIFIED method
    class FORMULA note
```

> **Key Decision:** Extreme class imbalance (< 1%) → Class weights in loss function
> - Formula: `weight = 1 / class_frequency`
> - ❌ NOT SMOTE to 50-50 (mostly synthetic, overfitting)
> - ❌ NOT stratified + ensemble (loses information)
> - ❌ NOT metric change only (doesn't fix training bias)

## Overfitting Remediation Decision

```mermaid
flowchart TD
    Start([Overfitting]) --> Q1{Model type?}

    Q1 -->|Neural network| NN_OPTS{Technique?}
    Q1 -->|Tree-based| TREE_OPTS{Technique?}
    Q1 -->|Linear model| LINEAR_OPTS{Technique?}

    NN_OPTS -->|Random node dropout| DROPOUT[Increase Dropout<br/>e.g., 0.5]
    NN_OPTS -->|Weight penalty| L2_NN[L2 Regularization]
    NN_OPTS -->|Stop early| EARLY_STOP[Early Stopping<br/>Monitor val_loss]

    TREE_OPTS -->|Limit depth| MAX_DEPTH[Reduce max_depth]
    TREE_OPTS -->|Limit leaves| MIN_SAMPLES[Increase min_samples]
    TREE_OPTS -->|Fewer trees| N_ESTIMATORS[Reduce n_estimators]

    LINEAR_OPTS -->|Feature selection| L1[L1/Lasso<br/>Sparse features]
    LINEAR_OPTS -->|Weight shrinkage| L2[L2/Ridge<br/>All features small]
    LINEAR_OPTS -->|Both| ELASTIC[ElasticNet<br/>L1 + L2]

    L1 --> L1_NOTE[Good for outliers<br/>Robust]

    %% Styling
    classDef technique fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,NN_OPTS,TREE_OPTS,LINEAR_OPTS question
    class DROPOUT,L2_NN,EARLY_STOP,MAX_DEPTH,MIN_SAMPLES,N_ESTIMATORS,L1,L2,ELASTIC technique
    class L1_NOTE note
```

## Container Security Decision

```mermaid
flowchart TD
    Start([Container Security]) --> Q1{Requirement?}

    Q1 -->|Vulnerability scanning| ECR_SCAN[ECR Enhanced Scanning<br/>Amazon Inspector]
    Q1 -->|Block vulnerable images| POLICY[ECR Repository Policies]
    Q1 -->|Auto-update CVE detection| CONTINUOUS[Continuous Scanning<br/>Auto-rescan on new CVEs]

    ECR_SCAN --> FEATURES{Features}
    FEATURES -->|OS packages| OS_SCAN[OS-level vulnerabilities]
    FEATURES -->|Language packages| LANG_SCAN[Programming language<br/>dependencies]

    CONTINUOUS --> ALERT[EventBridge Rules<br/>Alert on critical findings]

    ALERT --> BLOCK[Repository policies<br/>restrict access to vulnerable images]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,FEATURES question
    class ECR_SCAN,POLICY,CONTINUOUS,OS_SCAN,LANG_SCAN,ALERT,BLOCK config
```

> **Rules:**
> - Container vulnerability scanning → ECR Enhanced Scanning (Amazon Inspector)
> - OS + programming language packages (not just OS like basic scanning)
> - Continuous scanning auto-rescans when new CVEs discovered
> - EventBridge + Repository Policies to block vulnerable image deployment
> - NOT GuardDuty (threat detection, not image scanning)
> - NOT basic ECR scanning (OS-level only, no continuous scanning)

## VPC Security Decision

```mermaid
flowchart TD
    Start([Network Security]) --> Q1{Requirement?}

    Q1 -->|Private connectivity| PRIVATELINK[VPC PrivateLink<br/>Interface endpoints]
    Q1 -->|Internet isolation| VPC_ONLY[VPC-only mode<br/>No internet]
    Q1 -->|Data exfiltration prevention| ISOLATION[Network Isolation<br/>+ VPC endpoints]

    PRIVATELINK --> PL_USE[SageMaker API<br/>via private IP]

    ISOLATION --> ISO_CONFIG[EnableNetworkIsolation: true<br/>VPC endpoints for S3]

    Start --> Q2{S3 access control?}
    Q2 -->|VPC-only access| BUCKET_POLICY[S3 bucket policy<br/>+ VPC endpoint condition]
    Q2 -->|Cross-account| RESOURCE_POLICY[Resource policy<br/>+ VPC endpoint]

    BUCKET_POLICY --> DENY[aws:sourceVpce<br/>condition key]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class PRIVATELINK,VPC_ONLY,ISOLATION,BUCKET_POLICY,RESOURCE_POLICY config
    class PL_USE,ISO_CONFIG,DENY note
```

## Encryption Decision

```mermaid
flowchart TD
    Start([Encryption]) --> Q1{What to encrypt?}

    Q1 -->|Training volumes| VOLUME_KMS[VolumeKmsKeyId<br/>EBS encryption]
    Q1 -->|Model artifacts| OUTPUT_KMS[OutputKmsKeyId<br/>S3 encryption]
    Q1 -->|Both| BOTH_KMS[Both KmsKeyIds]
    Q1 -->|Data in transit| TLS[TLS/HTTPS<br/>Default enabled]

    Start --> Q2{Enforce encryption?}
    Q2 -->|IAM policy| IAM_NULL[IAM Null Condition<br/>Deny if key missing]
    Q2 -->|Service policy| SCP[SCP at org level]

    IAM_NULL --> NULL_CONFIG["Condition:\n  Null:\n    sagemaker:VolumeKmsKey: true"]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class VOLUME_KMS,OUTPUT_KMS,BOTH_KMS,TLS,IAM_NULL,SCP config
    class NULL_CONFIG note
```

## Ground Truth Labeling Decision

```mermaid
flowchart TD
    Start([Data Labeling]) --> Q1{Label type?}

    Q1 -->|Image classification| IMG_CLASS[Image Classification<br/>Task]
    Q1 -->|Bounding boxes| BBOX[Bounding Box<br/>Task]
    Q1 -->|Text classification| TEXT[Text Classification<br/>Task]
    Q1 -->|Named entities| NER[Named Entity<br/>Recognition Task]

    Start --> Q2{Workforce?}
    Q2 -->|Internal team| PRIVATE[Private Workforce<br/>Cognito]
    Q2 -->|Crowdsourced| MTURK[Amazon Mechanical<br/>Turk]
    Q2 -->|Professional| VENDOR[Vendor Workforce]

    Start --> Q3{Scale?}
    Q3 -->|< 5000 samples| MANUAL[Manual labeling<br/>only]
    Q3 -->|> 5000 samples| AUTO[Auto-labeling<br/>+ human review]

    AUTO --> AUTO_NOTE[Active learning<br/>Label confident samples]

    %% Styling
    classDef task fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef workforce fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class IMG_CLASS,BBOX,TEXT,NER task
    class PRIVATE,MTURK,VENDOR,MANUAL,AUTO workforce
    class AUTO_NOTE workforce
```

## Keyword -> Configuration Mapping

| Keywords / Signals | Configuration | Reasoning |
|--------------------|---------------|-----------|
| image misclassification explainability | Integrated Gradients / GradCAM | Saliency maps show pixel importance |
| funnel-shaped residuals | Log transform + MAPE | Heteroscedasticity fix |
| learning curve diverging | Dropout + L2 regularization | Overfitting diagnosis |
| learning curve plateauing | Increase capacity / features | Underfitting diagnosis |
| container vulnerability scanning | ECR Enhanced Scanning | OS + language packages |
| block vulnerable container images | ECR Repository Policies | EventBridge alerts |
| binary classification metric | F1 Score | Balanced precision/recall |
| XGBoost binary evaluation | F1 or AUC | Standard metrics |
| regression with outliers | MAE | Robust to extreme values |
| multi-class per-class | Per-class Precision/Recall/F1 | Class-level analysis |
| time series validation | TimeSeriesSplit | Preserve temporal order |
| overfitting neural network | Increase dropout + L1/L2 | Regularization |
| overfitting with outliers | L1/Lasso regularization | Robust to outliers |
| private API access | VPC PrivateLink | Interface endpoints |
| data exfiltration prevention | Network Isolation + VPC endpoints | No internet |
| S3 VPC-only access | Bucket policy + aws:sourceVpce | Deny external |
| enforce encryption | IAM Null Condition | Deny if key missing |
| PII encryption | KMS + Glue ETL | Encrypt sensitive columns |
| large-scale labeling | Ground Truth auto-labeling | Active learning |
| extreme class imbalance 0.5% | Class weights in loss function | weight = 1/frequency |
| feature interactions trained model | SageMaker Clarify PDPs + SHAP | Post-training explainability |
| pre-training bias regulatory | SageMaker Clarify + facet groups | Demographic Parity, Disparate Impact |
| loan denial explanation | Binary classification + SHAP | Regulatory interpretability |
| API audit 7 years tamper-proof | CloudTrail + S3 Object Lock | WORM compliance |
| SageMaker security monitoring | GuardDuty + EventBridge + SNS | SOC integration |
| HIPAA PII masking | Glue DataBrew + KMS + Lake Formation | Built-in PII handling |
| edge cameras no internet | AWS Panorama + Rekognition Custom Labels | Local inference |
| target leakage detection | Data Wrangler Target Leakage Analysis | Identify derived features |
| imbalanced 2% minority | Data Wrangler Balance Transform | Random oversample |
| high-dim 2D visualization | Data Wrangler PCA + Scatter Plot | No code required |
| 500 stores monitoring | S3 + Glue + QuickSight ML Anomaly | Auto-identify underperformers |
| image to description | Rekognition + Bedrock FM | Labels → natural language |
| multi-label features | Binary + Co-occurrence + Label TF-IDF | Label correlations |
| NLP semantic drift | Embedding similarity + Model Monitor | Cosine similarity tracking |
| CV defect pattern drift | Pattern distribution + baseline update | New product line adaptation |
| per-segment model monitoring | Segment-specific quality + drift monitors | Catch segment issues early |
| Feature Store PII | VPC + mask before ingestion + KMS | Transform PII before storing |
| column-level feature access | Lake Formation column permissions | Role-based column access |
| auditable SHAP explanations | S3 Object Lock + KMS + CloudTrail | Tamper-proof storage |
| RPO 1h RTO 4h ML pipeline | AWS Backup + Cross-Region + Step Functions | Meet DR requirements |

## Elimination Rules

| Never Choose | When | Because |
|--------------|------|---------|
| Accuracy | Imbalanced classes | Misleading metric |
| K-Fold | Time series data | Violates temporal order |
| MSE | Outlier-heavy data | Sensitive to extremes |
| L2 only | Need feature selection | L1 zeros out features |
| Internet access | Sensitive data | Use VPC-only mode |
| MTurk | Confidential data | Use private workforce |

## Metric Comparison

### Classification Metrics

| Metric | Formula | Best When |
|--------|---------|-----------|
| Accuracy | (TP+TN)/(TP+TN+FP+FN) | Balanced classes |
| Precision | TP/(TP+FP) | FP cost high (spam) |
| Recall | TP/(TP+FN) | FN cost high (fraud) |
| F1 | 2*(P*R)/(P+R) | Balance P and R |
| AUC-ROC | Area under ROC curve | Overall ranking |

### Regression Metrics

| Metric | Formula | Best When |
|--------|---------|-----------|
| MAE | mean(\|y - ŷ\|) | Outliers present |
| MSE | mean((y - ŷ)²) | Penalize large errors |
| RMSE | sqrt(MSE) | Same scale as target |
| R² | 1 - SS_res/SS_tot | Explained variance |

## Cross-Validation Methods

| Method | Use Case | Data Leakage Risk |
|--------|----------|-------------------|
| K-Fold | Standard tabular | Low |
| Stratified K-Fold | Imbalanced classes | Low |
| TimeSeriesSplit | Time series | None (respects time) |
| Leave-One-Out | Very small datasets | Low |
| Nested CV | Hyperparameter tuning | Prevents leakage |

### TimeSeriesSplit Example

```python
from sklearn.model_selection import TimeSeriesSplit

tscv = TimeSeriesSplit(n_splits=5)
for train_idx, val_idx in tscv.split(X):
    # Train on past, validate on future
    X_train, X_val = X[train_idx], X[val_idx]
```

## Regularization Comparison

| Regularization | Effect | Best For |
|----------------|--------|----------|
| L1 (Lasso) | Sparse weights, feature selection | High dimensions, outliers |
| L2 (Ridge) | Small weights, all features kept | Multicollinearity |
| ElasticNet | Combination L1 + L2 | General purpose |
| Dropout | Random neuron dropping | Neural networks |
| Early Stopping | Stop before overfit | Any iterative model |

## VPC Security Configuration

### Network Isolation

```python
estimator = Estimator(
    ...
    enable_network_isolation=True,  # No internet access
    subnets=['subnet-xxx'],
    security_group_ids=['sg-xxx']
)
```

### VPC Endpoint for S3

```json
{
  "Statement": [{
    "Effect": "Deny",
    "Principal": "*",
    "Action": "s3:*",
    "Resource": ["arn:aws:s3:::bucket/*"],
    "Condition": {
      "StringNotEquals": {
        "aws:sourceVpce": "vpce-xxx"
      }
    }
  }]
}
```

## IAM Encryption Enforcement

### Null Condition for KMS Keys

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Deny",
    "Action": "sagemaker:CreateTrainingJob",
    "Resource": "*",
    "Condition": {
      "Null": {
        "sagemaker:VolumeKmsKey": "true"
      }
    }
  }, {
    "Effect": "Deny",
    "Action": "sagemaker:CreateTrainingJob",
    "Resource": "*",
    "Condition": {
      "Null": {
        "sagemaker:OutputKmsKey": "true"
      }
    }
  }]
}
```

## PII Encryption with Glue

```python
# Glue ETL job for PII encryption
from awsglue.transforms import *
import boto3

kms_client = boto3.client('kms')

def encrypt_pii(record):
    # Encrypt sensitive fields
    record['ssn'] = kms_encrypt(record['ssn'])
    record['email'] = kms_encrypt(record['email'])
    return record

# Apply to DynamicFrame
encrypted_df = Map.apply(frame=source_df, f=encrypt_pii)
```

## Ground Truth Configuration

### Auto-Labeling

```python
labeling_job = {
    "LabelingJobName": "my-labeling-job",
    "LabelAttributeName": "label",
    "InputConfig": {...},
    "OutputConfig": {...},
    "LabelingJobAlgorithmsConfig": {
        "LabelingJobAlgorithmSpecificationArn":
            "arn:aws:sagemaker:region::labeling-job-algorithm-specification/image-classification"
    }
}
# Auto-labeling kicks in after enough human labels
```

## Real-World Scenarios

### Scenario 1: Fraud Detection Metric
**Requirement:** Evaluate fraud detection model where missing fraud is costly
**Decision:** F1 Score or Recall
**Reasoning:** False negatives (missed fraud) are expensive

### Scenario 2: Time Series Forecast Validation
**Requirement:** Validate sales forecasting model
**Decision:** TimeSeriesSplit
**Reasoning:** Must train on past, validate on future

### Scenario 3: Regression with Outliers
**Requirement:** Predict housing prices with outlier properties
**Decision:** MAE (Mean Absolute Error)
**Reasoning:** Robust to extreme values

### Scenario 4: Prevent Data Exfiltration
**Requirement:** Training on sensitive data, no internet allowed
**Decision:** Network Isolation + VPC endpoints
**Configuration:** EnableNetworkIsolation: true, S3 VPC endpoint

### Scenario 5: Enforce Encryption Company-Wide
**Requirement:** All training jobs must use KMS encryption
**Decision:** IAM Null Condition policy
**Configuration:** Deny if VolumeKmsKey or OutputKmsKey is null

### Scenario 6: Multi-Class Evaluation
**Requirement:** Evaluate model on 10 product categories
**Decision:** Per-class Precision, Recall, F1
**Reasoning:** Overall accuracy hides per-class performance

### Scenario 7: Overfitting Deep Learning Model
**Requirement:** Model overfits on training data
**Decision:** Increase dropout + L1/L2 regularization
**Configuration:** Dropout: 0.5, weight_decay: 0.01

## Common Mistakes

1. **Mistake:** Using accuracy for imbalanced classification
   **Correct:** Use F1, Precision, Recall, or AUC

2. **Mistake:** K-Fold for time series data
   **Correct:** Use TimeSeriesSplit to respect temporal order

3. **Mistake:** MSE when outliers are present
   **Correct:** Use MAE for robustness to outliers

4. **Mistake:** L2 regularization when feature selection needed
   **Correct:** Use L1/Lasso for sparse feature weights

5. **Mistake:** VPC endpoint without bucket policy
   **Correct:** Both VPC endpoint AND bucket policy with condition

6. **Mistake:** Manual labeling for 100k+ samples
   **Correct:** Use Ground Truth auto-labeling

7. **Mistake:** No encryption enforcement in IAM
   **Correct:** Use Null Condition to deny unencrypted jobs

## Security Checklist

| Control | Implementation |
|---------|----------------|
| Network isolation | EnableNetworkIsolation: true |
| VPC endpoints | S3, SageMaker API, CloudWatch |
| S3 bucket policy | aws:sourceVpce condition |
| Volume encryption | VolumeKmsKeyId |
| Output encryption | OutputKmsKeyId |
| IAM enforcement | Null Condition policies |
| Inter-container encryption | EnableInterContainerTrafficEncryption |
| Audit logging | CloudTrail + CloudWatch |

---

# Advanced Security & Compliance

## Network Isolation Patterns

| Requirement | Solution | Notes |
|-------------|----------|-------|
| No internet access | VPC Interface Endpoint | Traffic stays in AWS network |
| Training data cannot traverse internet | Network Isolation + VPC Endpoints | Enable on training job |
| Restrict S3 to VPC only | VPC Endpoint + Bucket Policy | DENY statement with sourceVpce |
| Force corporate proxy | SageMaker Studio VPC Only + SAML + PrincipalTags | Full VPC routing |

### VPC Endpoint Configuration

```python
estimator = Estimator(
    ...
    enable_network_isolation=True,
    subnets=['subnet-xxx'],
    security_group_ids=['sg-xxx']
)
# Configure VPC endpoints for S3, KMS, SageMaker API
```

## Disaster Recovery

| RPO/RTO | Solution |
|---------|----------|
| RPO 1 hour | AWS Backup (hourly snapshots) |
| RTO 4 hours | Step Functions (orchestrate recovery) |
| Regional failure | Cross-Region Replication |
| Infrastructure | CloudFormation StackSets |
| Multi-AZ training | Multi-AZ training + S3 checkpoints |

### DR Architecture

```
AWS Backup:          Hourly snapshots (meets 1hr RPO)
Cross-Region Repl:   Regional failure protection
CloudFormation:      Consistent infrastructure deployment
Step Functions:      Orchestrate recovery workflows (meets 4hr RTO)
```

## Access Control Patterns

### Multi-Account Model Sharing

```
Central Account:
├── Model Registry (model groups)
├── AWS RAM (share model packages)
├── EventBridge (cross-account tracking)
└── Automatic lineage + audit trails

Spoke Accounts:
├── Access shared model groups via RAM
├── Deploy to local endpoints
└── EventBridge events for tracking
```

### Fine-Grained IAM Conditions

| Condition Key | Purpose |
|---------------|---------|
| sagemaker:VolumeKmsKey | Enforce volume encryption |
| sagemaker:OutputKmsKey | Enforce output encryption |
| sagemaker:InstanceTypes | Restrict instance types |
| sagemaker:NetworkIsolation | Require network isolation |

### Least Privilege Example

```
Data Scientist Role:
├── Read S3 (training data only)
├── Write S3 (model artifacts only)
├── SageMaker actions (training, experiments)
└── Deny: production deployments (separate role)
```

## Compliance Requirements

### HIPAA

| Requirement | Implementation |
|-------------|----------------|
| Encryption at rest | KMS |
| Encryption in transit | TLS |
| Network isolation | VPC-only mode |
| Audit logging | CloudTrail |
| BAA | Required with AWS |

### PCI DSS

| Additional Requirement | Implementation |
|------------------------|----------------|
| Segmentation | Separate VPCs |
| Strong access control | MFA |
| Security assessments | Regular testing |

### SOC 2

SageMaker is SOC 2 compliant - implement appropriate controls.

## Notebook Instance Security

| Control | Implementation |
|---------|----------------|
| Prevent internet access | Network isolation + VPC |
| Encrypt storage | KMS key for EBS volume |
| Security patching | Lifecycle configuration scripts |
| MFA | IAM + SAML identity provider |

## Encryption Summary

| What | How | IAM Enforcement |
|------|-----|-----------------|
| Training volumes | VolumeKmsKeyId | Null: sagemaker:VolumeKmsKey = false |
| Model artifacts | OutputKmsKeyId | Null: sagemaker:OutputKmsKey = false |
| Data in transit | TLS/HTTPS | Default enabled |
| Inter-container | EnableInterContainerTrafficEncryption | Optional setting |

## Security Architecture Decision

```
START: Security Requirement?
│
├── No internet access?
│   └── VPC Interface Endpoint (PrivateLink)
│
├── Data cannot traverse internet?
│   └── Network Isolation + VPC Endpoints
│
├── Restrict S3 to VPC?
│   └── VPC Endpoint + Bucket Policy (DENY + sourceVpce)
│
├── Enforce encryption?
│   └── IAM Null Condition (deny if key missing)
│
├── PII data?
│   └── KMS + Glue ETL (obfuscate)
│
├── Multi-account sharing?
│   └── AWS RAM + Model Registry
│
└── Disaster recovery?
    └── AWS Backup + Cross-Region + CloudFormation
```

## Related Decisions

- [ML Algorithms Decisions](./ml-algorithms-decisions.md) - Algorithm selection
- [SageMaker Training Decisions](./sagemaker-training-decisions.md) - Training configuration
- [SageMaker Deployment Decisions](./sagemaker-deployment-decisions.md) - Deployment patterns
- [AI & ML Services Overview](./ai-ml-decisions.md) - High-level service selection

---

## Quick Reference

1. **Binary classification** -> F1 Score
2. **Imbalanced classes** -> F1, not Accuracy
3. **Regression with outliers** -> MAE
4. **Multi-class evaluation** -> Per-class Precision/Recall/F1
5. **Time series validation** -> TimeSeriesSplit
6. **Overfitting NN** -> Increase dropout + L1/L2
7. **Feature selection** -> L1/Lasso regularization
8. **Robust to outliers** -> L1 regularization
9. **Private API access** -> VPC PrivateLink
10. **Data exfiltration prevention** -> Network Isolation + VPC endpoints
11. **S3 VPC-only** -> Bucket policy + aws:sourceVpce
12. **Enforce encryption** -> IAM Null Condition
13. **Volume encryption** -> VolumeKmsKeyId
14. **Output encryption** -> OutputKmsKeyId
15. **Large-scale labeling** -> Ground Truth auto-labeling
16. **Image misclassification explainability** -> Integrated Gradients / GradCAM (saliency maps)
17. **Container vulnerability scanning** -> ECR Enhanced Scanning (Amazon Inspector)
18. **Learning curves diverging** -> Overfitting (Dropout + L2)
19. **Learning curves plateauing** -> Underfitting (increase capacity)
20. **Funnel-shaped residuals** -> Heteroscedasticity (Log transform + MAPE)
21. **Extreme class imbalance (0.5%)** -> Class weights (weight = 1/frequency)
22. **Feature interactions (trained model)** -> SageMaker Clarify (PDPs + SHAP)
23. **Pre-training bias** -> SageMaker Clarify (Demographic Parity, Disparate Impact)
24. **Regulatory loan explanation** -> Binary classification + SHAP values
25. **API audit 7 years tamper-proof** -> CloudTrail + S3 Object Lock
26. **SageMaker security monitoring** -> GuardDuty + EventBridge + SNS
27. **HIPAA PII masking** -> Glue DataBrew + KMS + Lake Formation
28. **Edge cameras no internet** -> AWS Panorama + Rekognition Custom Labels
29. **Target leakage detection** -> Data Wrangler Target Leakage Analysis
30. **Imbalanced classification (2%)** -> Data Wrangler Balance Transform + Random Oversample
31. **High-dim 2D visualization** -> Data Wrangler PCA + Scatter Plot (no code)
32. **Multi-store performance monitoring** -> S3 + Glue + QuickSight ML Anomaly
33. **Image to description** -> Rekognition + Bedrock FM
34. **Multi-label classification features** -> Binary + Co-occurrence + Label TF-IDF
35. **NLP response quality drift** -> Embedding similarity monitoring
36. **Manufacturing CV drift** -> Pattern distribution + baseline updates
37. **Per-segment monitoring** -> Segment-specific quality and drift monitors
38. **Feature Store PII protection** -> VPC + mask before ingestion + KMS
39. **Column-level Feature Store access** -> Lake Formation column permissions
40. **Auditable model explanations** -> S3 Object Lock + KMS + CloudTrail
41. **RPO 1h / RTO 4h ML pipeline** -> AWS Backup + Cross-Region + Step Functions
