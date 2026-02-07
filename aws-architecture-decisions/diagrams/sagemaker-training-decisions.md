# SageMaker Training Decision Tree

> **Purpose:** Choose the right training configuration, hyperparameter tuning strategy, and optimization settings for SageMaker training jobs.

## Hyperparameter Tuning Strategy Decision

```mermaid
flowchart TD
    Start([HPO Strategy]) --> Q1{Priority?}

    Q1 -->|Minimize training jobs| BAYESIAN[Bayesian Search]
    Q1 -->|Maximize parallelism| Q2{Parameter space?}
    Q1 -->|Explore broadly| RANDOM[Random Search]

    Q2 -->|Continuous parameters| LOG_RANDOM[Logarithmic Scaling<br/>+ Random Search]
    Q2 -->|Categorical heavy| RANDOM

    BAYESIAN --> B_NOTE[Sequential optimization<br/>Learns from previous runs]
    RANDOM --> R_NOTE[Independent trials<br/>MaxParallelTrainingJobs]
    LOG_RANDOM --> L_NOTE[ContinuousParameterRange<br/>ScalingType: Logarithmic]

    Start --> Q3{Have prior tuning job?}
    Q3 -->|Yes, same algorithm| WARM_START[Warm Start<br/>IDENTICAL_DATA_AND_ALGORITHM]
    Q3 -->|Yes, similar job| TRANSFER[Transfer Learning<br/>TRANSFER_LEARNING type]
    Q3 -->|No| COLD[Start fresh]

    WARM_START --> WS_NOTE[Reuse knowledge<br/>from parent jobs]

    %% Styling
    classDef strategy fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class BAYESIAN,RANDOM,LOG_RANDOM,WARM_START,TRANSFER,COLD strategy
    class B_NOTE,R_NOTE,L_NOTE,WS_NOTE note
```

## Training Data Distribution Decision

```mermaid
flowchart TD
    Start([Data Distribution]) --> Q1{Training mode?}

    Q1 -->|Single instance| FULLY[FullyReplicated<br/>All data on instance]
    Q1 -->|Distributed| Q2{Algorithm support?}

    Q2 -->|Supports sharding| SHARDED[ShardedByS3Key<br/>Data split across instances]
    Q2 -->|Needs all data| FULLY

    FULLY --> F_USE[Small datasets<br/>All algorithms]
    SHARDED --> S_USE[Large datasets<br/>Parallel processing]

    Q1 --> Q3{Data size?}
    Q3 -->|Large files| PIPE[Pipe Input Mode<br/>Stream from S3]
    Q3 -->|Small files| FILE[File Input Mode<br/>Download first]

    PIPE --> P_NOTE[No local storage<br/>Faster startup]
    FILE --> F_NOTE[Cached locally<br/>Random access]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class FULLY,SHARDED,PIPE,FILE config
    class F_USE,S_USE,P_NOTE,F_NOTE note
```

## Training Job Frequency Decision

```mermaid
flowchart TD
    Start([Training Frequency]) --> Q1{Jobs per day?}

    Q1 -->|50-100+ short jobs| WARM_POOL[Managed Warm Pools<br/>KeepAlivePeriodInSeconds]
    Q1 -->|Few long jobs| STANDARD[Standard Training<br/>On-demand instances]
    Q1 -->|Scheduled batch| SPOT[Spot Instances<br/>+ Checkpointing]

    WARM_POOL --> WP_NOTE[Reuse instances<br/>Reduce startup time]
    STANDARD --> ST_NOTE[Full instance lifecycle<br/>per job]
    SPOT --> SP_NOTE[Up to 90% savings<br/>Handle interruptions]

    WARM_POOL --> Q2{Instance reuse?}
    Q2 -->|Same config| REUSE[KeepAlivePeriod: 3600]
    Q2 -->|Variable| SHORTER[KeepAlivePeriod: 300]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class WARM_POOL,STANDARD,SPOT,REUSE,SHORTER config
    class WP_NOTE,ST_NOTE,SP_NOTE note
```

## Training Optimization Decision

```mermaid
flowchart TD
    Start([Training Optimization]) --> Q1{Framework?}

    Q1 -->|PyTorch/TensorFlow| COMPILER[SageMaker Training Compiler<br/>compiler_config]
    Q1 -->|XGBoost/Built-in| NATIVE[Native optimization]
    Q1 -->|Custom container| MANUAL[Manual optimization]

    COMPILER --> C_BENEFIT[Up to 50% faster<br/>Graph optimization]

    Start --> Q2{GPU utilization low?}
    Q2 -->|Yes| Q3{Bottleneck?}
    Q2 -->|No| OPTIMAL[Configuration optimal]

    Q3 -->|Data loading| PIPE_MODE[Use Pipe mode<br/>Prefetch data]
    Q3 -->|Small batches| BATCH[Increase batch size]
    Q3 -->|I/O bound| EBS[Faster EBS volume<br/>or instance storage]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class COMPILER,NATIVE,MANUAL,PIPE_MODE,BATCH,EBS,OPTIMAL config
    class C_BENEFIT note
```

## Experiment Tracking Decision

```mermaid
flowchart TD
    Start([Experiment Tracking]) --> Q1{Scope?}

    Q1 -->|Single project| EXPERIMENT[SageMaker Experiment<br/>Single experiment]
    Q1 -->|Multiple projects| MULTI_EXP[Multiple Experiments<br/>Project-based organization]
    Q1 -->|Cross-team| REGISTRY[Model Registry<br/>+ Experiments]

    EXPERIMENT --> TRIAL[Trials for each run<br/>TrialComponent for steps]
    MULTI_EXP --> ORG[Experiment per project<br/>Shared metrics comparison]

    Start --> Q2{Track what?}
    Q2 -->|Hyperparameters| HP_LOG[Log hyperparameters<br/>to TrialComponent]
    Q2 -->|Metrics| METRIC_LOG[Log metrics<br/>with timestamps]
    Q2 -->|Artifacts| ARTIFACT[Track input/output<br/>artifacts]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class EXPERIMENT,MULTI_EXP,REGISTRY,TRIAL,ORG,HP_LOG,METRIC_LOG,ARTIFACT config
```

## Keyword -> Configuration Mapping

| Keywords / Signals | Configuration | Reasoning |
|--------------------|---------------|-----------|
| minimize training jobs | Bayesian Search | Sequential learning from results |
| maximize parallelism | Random Search + MaxParallelTrainingJobs | Independent trials |
| continuous parameters, wide range | Logarithmic scaling | Efficient search across orders of magnitude |
| reuse previous tuning | Warm Start | Transfer knowledge from parent jobs |
| 50-100 jobs/day | Managed Warm Pools | Reduce instance startup overhead |
| large dataset, slow startup | Pipe Input Mode | Stream data, skip download |
| random access needed | File Input Mode | Local caching |
| distributed training | ShardedByS3Key | Split data across instances |
| PyTorch/TensorFlow slow | Training Compiler | Graph-level optimization |
| experiment comparison | SageMaker Experiments | Organized tracking |
| multi-project tracking | Multiple Experiments | Project isolation |

## Elimination Rules

| Never Choose | When | Because |
|--------------|------|---------|
| Warm Start | Multi-algorithm HPO | Not supported for multiple algorithms |
| Bayesian Search | Need 100+ parallel jobs | Bayesian is sequential by nature |
| ShardedByS3Key | Algorithm requires full dataset | Some algorithms need all data |
| Pipe Mode | Random data access needed | Pipe is sequential streaming |
| Warm Pools | Infrequent training (< 5/day) | Cost of keeping instances alive |
| Training Compiler | XGBoost/Built-in algorithms | Only for PyTorch/TensorFlow |
| GPU instances | Random Cut Forest | RCF is CPU-only |

## Hyperparameter Tuning Configuration

### HyperParameterTuningJobConfig Structure

```json
{
  "Strategy": "Bayesian|Random",
  "HyperParameterTuningJobObjective": {
    "Type": "Maximize|Minimize",
    "MetricName": "validation:accuracy"
  },
  "ResourceLimits": {
    "MaxNumberOfTrainingJobs": 50,
    "MaxParallelTrainingJobs": 10
  },
  "ParameterRanges": {
    "ContinuousParameterRanges": [...],
    "IntegerParameterRanges": [...],
    "CategoricalParameterRanges": [...]
  }
}
```

### Early Stopping Configuration

| Completion Criteria | Use Case |
|---------------------|----------|
| `MaxNumberOfTrainingJobs` | Fixed budget of training jobs |
| `BestObjectiveNotImproving` | Stop when no improvement for N jobs |
| `TargetObjectiveMetricValue` | Stop when target metric reached |

```json
{
  "TuningJobCompletionCriteria": {
    "BestObjectiveNotImproving": {
      "MaxNumberOfTrainingJobsNotImproving": 10
    }
  }
}
```

## Input Mode Comparison

| Aspect | File Mode | Pipe Mode |
|--------|-----------|-----------|
| Data access | Random | Sequential |
| Startup time | Slower (download) | Faster (streaming) |
| Storage | Requires local disk | No local storage |
| Large datasets | Limited by disk | Handles any size |
| Epoch restart | Fast (cached) | Re-stream required |
| Best for | Small-medium datasets | Large datasets, single pass |

## Instance Selection Guidelines

| Algorithm Type | Recommended Instance | Notes |
|----------------|---------------------|-------|
| XGBoost | ml.m5.xlarge - ml.m5.24xlarge | CPU, memory-bound |
| Linear Learner | ml.c5.xlarge - ml.c5.9xlarge | CPU compute |
| Image Classification | ml.p3.2xlarge - ml.p3.16xlarge | GPU required |
| Object Detection | ml.p3.2xlarge+ | GPU, more memory |
| Random Cut Forest | ml.m5 or ml.c5 | **CPU only** |
| BlazingText | ml.c5 (Word2Vec), ml.p3 (supervised) | Depends on mode |
| DeepAR | ml.c5 or ml.p3 | GPU optional |

## Warm Start Types

| Type | Use Case | Constraints |
|------|----------|-------------|
| `IDENTICAL_DATA_AND_ALGORITHM` | Same dataset, same algorithm | Must match exactly |
| `TRANSFER_LEARNING` | Similar data or hyperparameters | More flexible |

```python
warm_start_config = WarmStartConfig(
    warm_start_type=WarmStartTypes.IDENTICAL_DATA_AND_ALGORITHM,
    parents=[{"HyperParameterTuningJobName": "parent-job-name"}]
)
```

## Training Data Distribution

| Distribution | S3DataDistributionType | Use Case |
|--------------|------------------------|----------|
| Full copy | `FullyReplicated` | Small data, all instances need full dataset |
| Sharded | `ShardedByS3Key` | Large data, parallel processing |

## Debugging Training Failures

| Error | Likely Cause | Solution |
|-------|--------------|----------|
| `AlgorithmError` | Invalid hyperparameter | Check parameter ranges |
| `ClientError` | Permission or config issue | Check IAM role, S3 paths |
| `InternalServerError` | AWS infrastructure | Retry the job |
| Job stuck at 0% | Data loading issue | Check S3 permissions, data format |
| OOM (Out of Memory) | Instance too small | Increase instance size or use distributed |

### Invalid Hyperparameter Debugging

1. Check parameter names match algorithm expectations
2. Verify value is within valid range
3. Check data type (string vs number)
4. Review CloudWatch logs for specific error

## Real-World Scenarios

### Scenario 1: Efficient Hyperparameter Search
**Requirement:** Find optimal hyperparameters with minimal training jobs
**Decision:** Bayesian Search
**Configuration:** Strategy: Bayesian, MaxNumberOfTrainingJobs: 20

### Scenario 2: Large-Scale Parallel Tuning
**Requirement:** Run 100 parallel training jobs for broad exploration
**Decision:** Random Search with logarithmic scaling
**Configuration:** Strategy: Random, MaxParallelTrainingJobs: 100

### Scenario 3: High-Frequency Training Pipeline
**Requirement:** 50-100 short training jobs per day
**Decision:** Managed Warm Pools
**Configuration:** KeepAlivePeriodInSeconds: 3600

### Scenario 4: Large Dataset Training
**Requirement:** 500GB training dataset, minimize startup time
**Decision:** Pipe Input Mode
**Configuration:** InputMode: Pipe, S3DataDistributionType: ShardedByS3Key

### Scenario 5: Continue Previous Tuning
**Requirement:** Resume hyperparameter search from previous job
**Decision:** Warm Start (if same algorithm)
**Note:** Warm Start NOT available for multi-algorithm HPO

### Scenario 6: PyTorch Training Optimization
**Requirement:** Speed up PyTorch model training
**Decision:** SageMaker Training Compiler
**Configuration:** compiler_config enabled in estimator

### Scenario 7: Multi-Project Experiment Tracking
**Requirement:** Track experiments across multiple ML projects
**Decision:** SageMaker Experiments with project-based organization
**Configuration:** One Experiment per project, Trials per run

## Common Mistakes

1. **Mistake:** Using Warm Start with multiple algorithms
   **Correct:** Warm Start only works with single algorithm HPO

2. **Mistake:** GPU instances for Random Cut Forest
   **Correct:** RCF is CPU-only, use ml.m5 or ml.c5

3. **Mistake:** File mode for 1TB dataset
   **Correct:** Use Pipe mode to avoid download time and storage

4. **Mistake:** Bayesian search with 50 parallel jobs
   **Correct:** Bayesian is sequential; use Random for high parallelism

5. **Mistake:** FullyReplicated for distributed training on huge data
   **Correct:** Use ShardedByS3Key to split data across instances

6. **Mistake:** Not using early stopping in HPO
   **Correct:** Enable BestObjectiveNotImproving to save costs

7. **Mistake:** Warm Pools for occasional training
   **Correct:** Warm Pools cost money when idle; use for high-frequency jobs

## Cost Optimization Strategies

| Strategy | Savings | Trade-off |
|----------|---------|-----------|
| Spot Instances | Up to 90% | Possible interruption |
| Managed Warm Pools | 40-60% startup time | Instance idle cost |
| Training Compiler | 30-50% faster | PyTorch/TensorFlow only |
| Early Stopping | Variable | May miss optimal |
| Right-sizing instances | Variable | May slow training |

## Notebook Instance Lifecycle

```python
# Cost optimization: Auto-stop idle notebooks
lifecycle_config = {
    "OnStart": [{
        "Content": base64.encode("""
            #!/bin/bash
            # Auto-shutdown after 1 hour idle
            echo "Starting idle checker..."
        """)
    }]
}
```

---

# Feature Engineering & Preprocessing

## Categorical Variables

| Scenario | Technique | Notes |
|----------|-----------|-------|
| Few unique values (2-10) | One-Hot Encoding | Creates binary column per category |
| Many unique values (30-75+) | Target Encoding + smoothing | Encodes by target variable mean |
| High cardinality (1000s) | Target Encoding + cross-validation | Or hash encoding |
| Ordinal categories (low/medium/high) | Label Encoding | Preserves order (0, 1, 2) |
| Binary categories | Label Encoding (0/1) | Simple binary |

## Numerical Variables

### Missing Value Handling

| Scenario | Technique |
|----------|-----------|
| Have labeled data | KNN Imputation (most accurate) |
| Simple approach | Mean/Median imputation |
| Outliers present | Use median (not mean) |
| Time series | Forward fill or backward fill |

### Outlier Handling

| Scenario | Technique |
|----------|-----------|
| Regression model | Use MAE loss (robust) |
| Feature engineering | Capping (winsorization) |
| Regularization | Lasso (L1) handles outliers better |

### Scaling

| Technique | Use When |
|-----------|----------|
| StandardScaler | Normally distributed data |
| MinMaxScaler | Scale to [0,1] |
| RobustScaler | Outliers present (uses median/IQR) |
| Log/Box-Cox | Skewed distribution |

## Feature Reduction

### PCA (Principal Component Analysis)

| Use Case | Notes |
|----------|-------|
| Many correlated features | Replace with independent components |
| Multicollinearity in regression | Reduces dimensionality |
| Curse of dimensionality | Focus on high-variance components |

**Critical:** Drop components with **LOW** variance (not high!)

### Feature Importance

```python
# XGBoost feature importance
xgb_model.get_score(importance_type='total_gain')
```

## Text Feature Engineering

| Technique | Use When |
|-----------|----------|
| TF-IDF | Word importance (document classification) |
| Bag-of-Words | Word counts (baseline models) |
| N-Gram | Phrase patterns (phishing, legal) |
| Word embeddings | Semantic relationships (BlazingText) |

## Time-Based Features

Extract from timestamps:
- Hour, day of week, month, year
- Is weekend? Is holiday?
- Time since last event
- Cyclical encoding (sin/cos for hour/month)

## Preprocessing Sequence (CRITICAL ORDER)

1. Handle missing values
2. Remove duplicates
3. Handle outliers (if needed)
4. Feature engineering (create/transform/encode)
5. Feature scaling/normalization
6. Feature selection/reduction
7. **SHUFFLE DATA** (critical before training!)
8. Split into train/validation/test
9. Train model

## Critical Don'ts

| Mistake | Why |
|---------|-----|
| Normalize before handling outliers | Outliers affect mean/std |
| One-Hot for high-cardinality | Dimensionality explosion |
| K-Fold for time series | Use TimeSeriesSplit |
| PCA before simpler selection | Try feature selection first |
| Forget to shuffle after engineering | Data order bias |
| Mean imputation for time series | Use forward/backward fill |

## Scikit-Learn Preprocessing Toolkit

| Class | Purpose |
|-------|---------|
| SimpleImputer | Missing values |
| OneHotEncoder | Categorical (few categories) |
| StandardScaler | Z-score normalization |
| MinMaxScaler | Scale to [0, 1] |
| RobustScaler | Robust to outliers |
| PCA | Dimensionality reduction |

## Related Decisions

- [ML Algorithms Decisions](./ml-algorithms-decisions.md) - Algorithm selection
- [SageMaker Deployment Decisions](./sagemaker-deployment-decisions.md) - Model deployment
- [ML Evaluation & Security](./ml-evaluation-security-decisions.md) - Metrics and validation
- [AI & ML Services Overview](./ai-ml-decisions.md) - High-level service selection

---

## Quick Reference

1. **Minimize training jobs** -> Bayesian Search
2. **Maximize parallelism** -> Random Search + high MaxParallelTrainingJobs
3. **Continuous parameters, wide range** -> Logarithmic scaling
4. **Resume tuning** -> Warm Start (single algorithm only)
5. **50-100 jobs/day** -> Managed Warm Pools
6. **Large dataset** -> Pipe Input Mode
7. **Distributed training** -> ShardedByS3Key distribution
8. **Random Cut Forest** -> CPU instances only (ml.m5, ml.c5)
9. **Early stopping HPO** -> BestObjectiveNotImproving criteria
10. **PyTorch optimization** -> SageMaker Training Compiler
11. **Track experiments** -> SageMaker Experiments
12. **Multi-project tracking** -> Separate Experiment per project
13. **Invalid hyperparameter** -> Check ranges and data types
14. **Cost savings** -> Spot Instances + Checkpointing
15. **Multi-algorithm HPO** -> Cannot use Warm Start
