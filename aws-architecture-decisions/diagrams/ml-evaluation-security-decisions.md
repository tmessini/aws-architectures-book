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
