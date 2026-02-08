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

## SageMaker Autopilot Decision

```mermaid
flowchart TD
    Start([AutoML Need]) --> Q1{Problem type?}

    Q1 -->|Classification| CLASS[Autopilot<br/>Classification]
    Q1 -->|Regression| REG[Autopilot<br/>Regression]

    REG --> REG_METRIC[Regression Metric:<br/>MSE ONLY]
    CLASS --> CLASS_METRIC[Classification Metrics:<br/>Accuracy, F1, AUC]

    Start --> Q2{Data type?}
    Q2 -->|Tabular| AUTO[Use Autopilot]
    Q2 -->|Images/Text| MANUAL[Manual training<br/>required]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000
    classDef warning fill:#FFB6C1,stroke:#DC143C,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class CLASS,REG,AUTO,MANUAL service
    class REG_METRIC warning
    class CLASS_METRIC note
```

> **Rule:** SageMaker Autopilot: Regression → MSE metric ONLY. Classification has more options (Accuracy, F1, AUC).

## K-Fold Cross-Validation Decision

```mermaid
flowchart TD
    Start([Validation Strategy]) --> Q1{Data type?}

    Q1 -->|Time series| TIME_SPLIT[TimeSeriesSplit<br/>NEVER K-Fold]
    Q1 -->|Non-temporal| Q2{Split strategy?}

    Q2 -->|K parts| KFOLD[K-Fold Cross-Validation<br/>K parts = K folds]
    Q2 -->|Simple split| HOLDOUT[Holdout<br/>Train/Val/Test]

    KFOLD --> K_RULE[Split into K parts<br/>means K-fold NOT holdout]

    TIME_SPLIT --> TS_NOTE[Preserves temporal order<br/>Past to Future]

    %% Styling
    classDef strategy fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class KFOLD,HOLDOUT,TIME_SPLIT strategy
    class K_RULE,TS_NOTE note
```

> **Rule:** "Split into 10 parts" → K-fold cross-validation with K=10 (NOT holdout).

## Time Series Cross-Validation Decision

```mermaid
flowchart TD
    Start([Time Series CV]) --> Q1{Window type?}

    Q1 -->|Growing training set| EXPANDING[Expanding Window<br/>TimeSeriesSplit]
    Q1 -->|Fixed training window| SLIDING[Sliding Window<br/>Custom split]

    EXPANDING --> EX_DESC[Split 1: Train 0:100, Test 100:150<br/>Split 2: Train 0:150, Test 150:200<br/>Training grows each fold]

    SLIDING --> SL_DESC[Split 1: Train 0:100, Test 100:150<br/>Split 2: Train 50:150, Test 150:200<br/>Fixed window slides forward]

    Start --> Q2{Seasonal data?}
    Q2 -->|Yes| COHORT[Cohort Grouping<br/>Same season train/test]
    Q2 -->|No| STANDARD[Standard<br/>TimeSeriesSplit]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class EXPANDING,SLIDING,COHORT,STANDARD method
    class EX_DESC,SL_DESC note
```

> **Rules:**
> - Expanding window: Training set grows with each fold (sklearn TimeSeriesSplit)
> - Sliding window: Fixed-size training window moves forward
> - Seasonal data: Use cohort grouping (same season in train/test)
> - NEVER use K-Fold for time series (breaks temporal order)

## Training Job Paths Decision

```mermaid
flowchart TD
    Start([Training Resources]) --> Q1{Resource type?}

    Q1 -->|Training code| ECR[Amazon ECR<br/>Container Registry]
    Q1 -->|Training data| S3[Amazon S3<br/>Data Storage]
    Q1 -->|Model artifacts| S3

    ECR --> ECR_NOTE[Code in ECR<br/>NOT ECS, NOT S3]

    S3 --> S3_NOTE[Data/models in S3<br/>NOT EFS for training]

    %% Styling
    classDef storage fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1 question
    class ECR,S3 storage
    class ECR_NOTE,S3_NOTE note
```

> **Rule:** Training job paths: Code → ECR (NOT ECS, NOT S3). Data → S3.

## Processing Jobs Decision

```mermaid
flowchart TD
    Start([Data Processing]) --> Q1{Framework?}

    Q1 -->|Scikit-learn| SKLEARN[SKLearnProcessor<br/>Data sanitization]
    Q1 -->|PySpark| PYSPARK[PySparkProcessor<br/>Large-scale processing]
    Q1 -->|Custom| SCRIPT[ScriptProcessor<br/>Any container]

    SKLEARN --> USE_SKLEARN[Data sanitization<br/>Feature engineering]
    PYSPARK --> USE_PYSPARK[Distributed processing<br/>Big data]

    %% Styling
    classDef processor fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1 question
    class SKLEARN,PYSPARK,SCRIPT processor
    class USE_SKLEARN,USE_PYSPARK note
```

> **Rule:** Data sanitization → Processing Jobs (SKLearnProcessor OR PySparkProcessor).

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
| Autopilot regression | MSE metric only | Only regression metric available |
| split into K parts | K-fold cross-validation | K parts = K folds |
| training code storage | ECR | NOT ECS, NOT S3 |
| data sanitization | Processing Jobs | SKLearnProcessor or PySparkProcessor |
| cost optimization, notebook | Lifecycle Configuration | Stop/start (not terminate) |
| hyperparameter ranges | Set RANGES not values | Tuning explores range |
| XGBoost tuning | MAXIMIZE auc | Common objective |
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
| multicollinearity fix | VIF + Polynomial + Ridge + RFE | Complete approach |
| feature analysis | Data Wrangler VIF + PCA + Lasso | Comprehensive analysis |
| logarithmic scaling HPO | ScalingType: Logarithmic | Orders of magnitude |
| early stopping HPO | BestObjectiveNotImproving | Cost savings |
| time series expanding window | TimeSeriesSplit | Growing training set |
| time series sliding window | Custom split | Fixed window size |
| seasonal time series | Cohort grouping | Same season train/test |
| warm start HPO valid | Same metric + same total HP count | Can swap static/tunable |
| underperforming HPO jobs | Automatic early stopping | TrainingJobEarlyStoppingType: Auto |
| 50M+ unique categorical | Feature hashing | Fixed buckets, reduced memory |
| temporal churn validation | Time Series Split + cohort grouping | Prevents cohort leakage |
| overfitting diagnosis | Learning curves (train + val) | Identify diverging patterns |
| high train, low val accuracy | Dropout + L2 regularization | Regularize overfitting |
| multi-order range 0.0001-0.1 | Logarithmic ScalingType | Efficient wide range search |
| expensive training + intermediate | Hyperband + Early Stopping + Spot | Resource reallocation |
| no intermediate metrics + budget | Random/Bayesian + Spot + Checkpointing | Resume from interrupts |
| multiple architectures HPO | Separate tuning jobs + MaxParallel | Per-architecture optimization |
| custom libraries + 500GB | Extend DL Container + Pipe Mode | No download delay |
| medical imaging imbalance | Transfer Learning + Class Weights | Prioritize recall |
| reduce 6h to 2h training | Distributed Data Parallel + FSx Lustre | High-throughput I/O |
| custom algorithm metrics | MetricDefinitions + regex | Extract from stdout logs |
| reproducible training | RandomSeed + deterministic ops | Set framework seeds |
| insurance fraud leakage | Target leakage investigation | Outcome-derived features |
| rare event 0.1% features | Aggregated + velocity + interaction | Time-window patterns |
| quick data exploration | Athena + Data Wrangler | Serverless SQL on S3 |
| 500 SKU forecasting | Global DeepAR + hierarchical | Cross-category patterns |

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
| Single HPO job | Multi-algorithm comparison + warm start | Create separate tuning jobs per algorithm |

## Multi-Algorithm HPO Strategy

| Scenario | Approach |
|----------|----------|
| Compare XGBoost vs Linear Learner | Create separate HPO jobs for each algorithm |
| Expand hyperparameter range | Use `TRANSFER_LEARNING` warm start type |
| Same algorithm, new data | Use `IDENTICAL_DATA_AND_ALGORITHM` warm start |
| Multi-algorithm with warm start | NOT supported - run separate tuning jobs, then compare best models |

> **Rule:** Multi-algorithm comparison + warm start → Create separate tuning jobs per algorithm, compare best models from each.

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

### XGBoost Hyperparameter Tuning

> **Rule:** Set hyperparameter RANGES (not fixed values) for tuning, MAXIMIZE auc for classification.

```json
{
  "HyperParameterTuningJobObjective": {
    "Type": "Maximize",
    "MetricName": "validation:auc"
  },
  "ParameterRanges": {
    "ContinuousParameterRanges": [
      {"Name": "eta", "MinValue": "0.01", "MaxValue": "0.3"},
      {"Name": "gamma", "MinValue": "0", "MaxValue": "5"}
    ],
    "IntegerParameterRanges": [
      {"Name": "max_depth", "MinValue": "3", "MaxValue": "10"}
    ]
  }
}
```

| Parameter | Common Range | Notes |
|-----------|--------------|-------|
| eta (learning_rate) | 0.01 - 0.3 | Lower = slower, more accurate |
| max_depth | 3 - 10 | Deeper = more complex |
| gamma | 0 - 5 | Regularization |
| min_child_weight | 1 - 10 | Overfitting control |

### Logarithmic Scaling for HPO

> **Rule:** Use logarithmic scaling for continuous parameters that span orders of magnitude.

```json
{
  "ContinuousParameterRanges": [
    {
      "Name": "learning_rate",
      "MinValue": "0.0001",
      "MaxValue": "0.1",
      "ScalingType": "Logarithmic"
    }
  ]
}
```

| Scaling Type | Use When |
|--------------|----------|
| Linear | Small, uniform range (e.g., 1-10) |
| Logarithmic | Orders of magnitude (e.g., 0.0001-0.1) |
| ReverseLogarithmic | Values close to max matter more |

### Early Stopping Configuration

| Completion Criteria | Use Case |
|---------------------|----------|
| `MaxNumberOfTrainingJobs` | Fixed budget of training jobs |
| `BestObjectiveNotImproving` | Stop when no improvement for N jobs |
| `TargetObjectiveMetricValue` | Stop when target metric reached |

> **Rule:** Always configure early stopping rule to save costs. Use `BestObjectiveNotImproving` with appropriate threshold.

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

## Warm Start HPO Rules (CRITICAL)

| Requirement | Valid | Invalid |
|-------------|-------|---------|
| Objective metric | SAME as parent | Changed from parent |
| Total hyperparameters (static + tunable) | SAME count | Added or removed |
| Swap static ↔ tunable | Allowed | - |
| Max parent jobs | Up to 5 | - |

> **Warm Start Validity:**
> - ✅ SAME objective metric (required)
> - ✅ SAME total HP count (static + tunable)
> - ✅ CAN swap static ↔ tunable
> - ❌ INVALID: Add/remove HPs, change metric, multi-algorithm
> - **TIP:** Add future tunable params as static first

## Automatic Early Stopping in HPO

```mermaid
flowchart TD
    Start([HPO Running]) --> Q1{Jobs underperforming?}

    Q1 -->|Yes, clearly bad| AUTO_STOP[Enable Automatic<br/>Early Stopping]
    Q1 -->|No, all promising| CONTINUE[Let jobs complete]

    AUTO_STOP --> CONFIG[TrainingJobEarlyStoppingType:<br/>Auto]

    AUTO_STOP --> BENEFIT[Benefits:<br/>- Terminates bad jobs<br/>- Reduces compute costs<br/>- No manual monitoring<br/>- Works with any strategy]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1 question
    class AUTO_STOP,CONTINUE config
    class CONFIG,BENEFIT note
```

> **Key Decision:** Underperforming HPO jobs → `TrainingJobEarlyStoppingType: Auto`
> - Terminates jobs performing worse than others
> - Works with Bayesian and Random search
> - ❌ NOT random search (doesn't stop bad jobs)
> - ❌ NOT reduce parallel jobs (increases wall time)
> - ❌ NOT manual monitoring (not scalable)

## Training Data Distribution

| Distribution | S3DataDistributionType | Use Case |
|--------------|------------------------|----------|
| Full copy | `FullyReplicated` | Small data, all instances need full dataset |
| Sharded | `ShardedByS3Key` | Large data, parallel processing |

> **Rule:** Default distribution is `FullyReplicated` (entire dataset on each instance).

## SageMaker Serialization Formats

| Algorithm | Supported Formats |
|-----------|-------------------|
| XGBoost | text/csv, recordio-protobuf, text/libsvm |
| Random Cut Forest | CSV, recordio-protobuf |
| Linear Learner | recordio-protobuf, text/csv |
| Image Classification | recordio, image files (jpg, png) |

> **Rules:**
> - XGBoost does NOT support text/tsv
> - RCF supports CSV and recordio-protobuf ONLY

## Metrics Tracking & Visualization

| Task | Tool |
|------|------|
| Training metrics visualization | CloudWatch OR SageMaker Console |
| K-Means training analytics | `sagemaker.analytics.TrainingJobAnalytics` |
| Specify metrics to track | AWS Console OR Python SDK (NOT Javascript SDK) |
| Real-time training graphs | SageMaker Console |

> **Rule:** Metrics flow: Training → CloudWatch → Visualize in Console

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
| Lifecycle Configuration | Variable | Notebook management |

### Lifecycle Configuration for Cost Optimization

> **Rule:** Use Lifecycle Configuration to stop/start notebooks (NOT terminate).
> - Stop idle notebooks to reduce costs
> - Start when needed
> - Customizations persist with Lifecycle Config

```python
# Lifecycle config script to auto-stop idle notebooks
lifecycle_config = """
#!/bin/bash
IDLE_TIME=3600  # 1 hour
# Auto-stop script
"""
```

## GPU Distributed Training

| Requirement | Instance | Configuration |
|-------------|----------|---------------|
| GPU-intensive distributed training | ml.p4d.24xlarge | Enable EFA (Elastic Fabric Adapter) |
| Large model training | ml.p4d.24xlarge | 8x A100 GPUs, 400 Gbps networking |
| Cost-effective GPU | ml.g4dn.xlarge | Single T4 GPU |

### EFA Configuration for Distributed Training

```python
estimator = Estimator(
    ...
    instance_type='ml.p4d.24xlarge',
    instance_count=4,
    distribution={
        'smdistributed': {
            'dataparallel': {'enabled': True}
        }
    }
)
# EFA automatically enabled on p4d instances for distributed training
```

> **Rule:** GPU-intensive distributed training → `ml.p4d.24xlarge` + EFA for optimal performance.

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
| Multicollinearity in regression | Reduces dimensionality, solves multicollinearity |
| Curse of dimensionality | Focus on high-variance components |

> **CRITICAL:** Multicollinearity → Use PCA → Drop **LOW** variance components (keep high variance!)
> - High variance = meaningful signal
> - Low variance = noise, drop these

## Multicollinearity Advanced Approach

```mermaid
flowchart TD
    Start([Multicollinearity]) --> VIF[Calculate VIF<br/>Variance Inflation Factor]

    VIF --> Q1{VIF > 10?}
    Q1 -->|Yes, high correlation| FIX{Fix approach}
    Q1 -->|No| OK[No multicollinearity]

    FIX -->|Capture interactions| POLY[Polynomial Features]
    POLY --> RIDGE[Ridge Regression<br/>L2 regularization]
    RIDGE --> RFE[Recursive Feature<br/>Elimination]

    RFE --> RESULT[Reduced feature set<br/>No collinearity]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,FIX question
    class VIF,POLY,RIDGE,RFE,RESULT,OK method
```

> **Rule:** Multicollinearity fix: VIF (detect) → Polynomial (interactions) → Ridge (shrinkage) → RFE (eliminate)

## Data Wrangler Feature Analysis

```mermaid
flowchart TD
    Start([Feature Analysis]) --> WRANGLER[Data Wrangler]

    WRANGLER --> VIF_CALC[VIF Analysis<br/>Detect collinearity]
    WRANGLER --> PCA_ANALYZE[PCA Analysis<br/>Reduce dimensions]
    WRANGLER --> LASSO[Lasso<br/>Feature selection]

    VIF_CALC --> IDENTIFY[Identify correlated<br/>features]
    PCA_ANALYZE --> TRANSFORM[Transform to<br/>independent components]
    LASSO --> SELECT[Select important<br/>features]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class WRANGLER method
    class VIF_CALC,PCA_ANALYZE,LASSO method
    class IDENTIFY,TRANSFORM,SELECT note
```

> **Rule:** Data Wrangler provides VIF + PCA + Lasso for comprehensive feature analysis.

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

## Feature Hashing Decision

```mermaid
flowchart TD
    Start([High Cardinality<br/>Categorical]) --> Q1{Unique Values?}

    Q1 -->|2-30| ONEHOT[One-Hot Encoding]
    Q1 -->|30-1000| TARGET[Target Encoding<br/>+ smoothing]
    Q1 -->|50M+| HASH[Feature Hashing]

    HASH --> CONFIG[Fixed bucket size<br/>100K for 50M IDs]
    HASH --> BENEFIT[Dramatically<br/>reduces memory]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1 question
    class ONEHOT,TARGET,HASH method
    class CONFIG,BENEFIT note
```

> **Key Decision:** 50M+ unique categorical values → Feature Hashing
> - Fixed bucket size (e.g., 100K buckets for 50M IDs)
> - ❌ NOT One-Hot (dimensionality explosion)
> - ❌ NOT embedding (requires training)

## Temporal Validation with Cohort Grouping Decision

```mermaid
flowchart TD
    Start([Temporal Churn<br/>Prediction]) --> SPLIT[Time Series Split<br/>Expanding Windows]

    SPLIT --> COHORT[Group by customer<br/>acquisition cohort]
    COHORT --> GAP[Gap periods<br/>simulate production lag]
    GAP --> STRAT[Stratify by churn<br/>within temporal constraints]

    SPLIT --> CRITICAL[Train on PAST<br/>Evaluate on FUTURE]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class SPLIT,COHORT,GAP,STRAT method
    class CRITICAL note
```

> **Key Decision:** Temporal data + customer cohorts → Time Series Split + Cohort Grouping
> - Prevents cohort leakage
> - Gap periods simulate production lag
> - ❌ NOT random splits (causes data leakage)
> - ❌ NOT k-fold (breaks temporal order)

## Hyperparameter ScalingType Decision

```mermaid
flowchart TD
    Start([HPO Parameter<br/>Ranges]) --> Q1{Range Span?}

    Q1 -->|Multi-order magnitude<br/>0.0001-0.1| LOG[Logarithmic<br/>ScalingType]
    Q1 -->|Single order<br/>1-10| LINEAR[Linear<br/>ScalingType]
    Q1 -->|Let SM decide| AUTO[Auto<br/>ScalingType]

    LOG --> CONFIG[learning_rate<br/>MinValue: 0.0001<br/>MaxValue: 0.1<br/>ScalingType: Logarithmic]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1 question
    class LOG,LINEAR,AUTO config
    class CONFIG note
```

> **Key Decision:** Multi-order magnitude ranges (0.0001-0.1) → Logarithmic ScalingType
> - ❌ NOT linear (slow convergence for wide ranges)
> - ❌ NOT grid search (not a SageMaker AMT strategy)

## Hyperband with Cost Reduction Decision

```mermaid
flowchart TD
    Start([Expensive Training<br/>+ Intermediate Metrics]) --> HYPERBAND[Hyperband Strategy<br/>+ Early Stopping + Spot]

    HYPERBAND --> FEATURES{Features}
    FEATURES --> REALLOC[Reallocates resources<br/>to promising configs]
    FEATURES --> EARLY[Early stopping<br/>kills underperformers]
    FEATURES --> SPOT[Managed Spot<br/>up to 90% savings]
    FEATURES --> REQUIRE[Requires intermediate<br/>metrics per epoch]

    HYPERBAND --> CONFIG[max_runtime +<br/>max_wait_time for Spot]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class HYPERBAND config
    class REALLOC,EARLY,SPOT,REQUIRE,CONFIG note
```

> **Key Decision:** Expensive training + intermediate metrics → Hyperband + Early Stopping + Spot
> - ❌ NOT Hyperband without intermediate metrics (won't work)
> - ❌ NOT random search alone (no resource reallocation)

## Cost Reduction Without Intermediate Metrics Decision

```mermaid
flowchart TD
    Start([Custom Algo<br/>No Intermediate Metrics]) --> STRATEGY[Random/Bayesian<br/>+ Spot + Checkpointing]

    STRATEGY --> FEATURES{Features}
    FEATURES --> NO_HYPER[No Hyperband<br/>no intermediate metrics]
    FEATURES --> SEARCH[Random or Bayesian<br/>optimization]
    FEATURES --> SPOT[Managed Spot<br/>cost savings]
    FEATURES --> CHECKPOINT[Checkpointing<br/>resume from interrupts]
    FEATURES --> LIMIT[Limit MaxTrainingJobs<br/>for budget]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class STRATEGY config
    class NO_HYPER,SEARCH,SPOT,CHECKPOINT,LIMIT note
```

> **Key Decision:** No intermediate metrics + limited budget → Random/Bayesian + Spot + Checkpointing
> - Checkpointing handles Spot interruptions
> - Limit max training jobs for budget control

## Multiple Architecture HPO Decision

```mermaid
flowchart TD
    Start([20 Configs x<br/>5 Architectures]) --> MULTI[Multiple HPO Jobs<br/>+ MaxParallelTrainingJobs]

    MULTI --> APPROACH{Approach}
    APPROACH --> SEPARATE[Separate tuning job<br/>per architecture]
    APPROACH --> PARALLEL[MaxParallelTrainingJobs<br/>per account]
    APPROACH --> LIMITS[Respect region/account<br/>limits]

    MULTI --> BUILTIN[SageMaker built-in<br/>parallelization]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class APPROACH question
    class MULTI config
    class SEPARATE,PARALLEL,LIMITS,BUILTIN note
```

> **Key Decision:** Multiple architectures → Separate HPO jobs + MaxParallelTrainingJobs
> - One tuning job per architecture
> - ❌ NOT single multi-algorithm HPO with warm start

## Custom Container with Pipe Mode Decision

```mermaid
flowchart TD
    Start([Custom Libraries<br/>+ 500GB Sequential]) --> CONTAINER[Extend DL Container<br/>+ Pipe Mode]

    CONTAINER --> CONFIG{Configuration}
    CONFIG --> EXTEND[Extend pre-built<br/>keeps SM integration]
    CONFIG --> LIBRARIES[Add system libraries<br/>via Dockerfile]
    CONFIG --> PIPE[Pipe mode<br/>stream from S3]
    CONFIG --> ENTRYPOINT[Train entrypoint<br/>proper execution]

    CONTAINER --> BENEFIT[No download delay<br/>for 500GB]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class CONTAINER config
    class EXTEND,LIBRARIES,PIPE,ENTRYPOINT,BENEFIT note
```

> **Key Decision:** Custom libraries + large sequential data → Extend DL Container + Pipe Mode
> - ❌ NOT File mode (500GB download delay)
> - ❌ NOT Lambda (15-min timeout, 10GB memory)

## Medical Imaging with Class Imbalance Decision

```mermaid
flowchart TD
    Start([X-ray Classification<br/>Recall Priority]) --> APPROACH[Image Classification<br/>+ Transfer Learning<br/>+ Class Weights]

    APPROACH --> FEATURES{Features}
    FEATURES --> TRANSFER[Transfer learning<br/>pre-trained weights]
    FEATURES --> WEIGHTS[Class weights<br/>for imbalance]
    FEATURES --> RECALL[Prioritize recall<br/>for abnormal]
    FEATURES --> EXPLAIN[GradCAM for<br/>visual explanations]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class FEATURES question
    class APPROACH config
    class TRANSFER,WEIGHTS,RECALL,EXPLAIN note
```

> **Key Decision:** Medical imaging + class imbalance → Image Classification + Transfer Learning + Class Weights
> - Prioritize recall for abnormal cases
> - GradCAM for explainability

## Distributed Training with FSx Decision

```mermaid
flowchart TD
    Start([6h Training<br/>→ less than 2h]) --> DISTRIBUTED[Distributed Data Parallel<br/>+ FSx for Lustre]

    DISTRIBUTED --> CONFIG{Configuration}
    CONFIG --> INSTANCES[4x instances<br/>near-linear scaling]
    CONFIG --> FSX[FSx for Lustre<br/>high-throughput I/O]
    CONFIG --> TIME[~1.5h training<br/>75% reduction]

    DISTRIBUTED --> PREVENT[Prevents data loading<br/>bottlenecks]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class DISTRIBUTED config
    class INSTANCES,FSX,TIME,PREVENT note
```

> **Key Decision:** Reduce 6h to less than 2h + 500GB → Distributed Data Parallel + FSx Lustre
> - Near-linear scaling with 4x instances
> - ❌ NOT single large instance (I/O bottleneck)

## MetricDefinitions Regex Decision

```mermaid
flowchart TD
    Start([Custom Training<br/>Metric Extraction]) --> REGEX[MetricDefinitions<br/>with Regex Patterns]

    REGEX --> CONFIG{Configuration}
    CONFIG --> NAME[Name: metric identifier]
    CONFIG --> PATTERN[Regex: pattern to<br/>extract from logs]
    CONFIG --> STDOUT[Algorithm prints<br/>metrics to stdout]
    CONFIG --> CAPTURE[Capture group<br/>extracts value]

    REGEX --> EXAMPLE["Regex: 'loss = ([0-9.]+)'<br/>Matches: 'loss = 0.123'"]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class REGEX config
    class NAME,PATTERN,STDOUT,CAPTURE,EXAMPLE note
```

> **Key Decision:** Custom algorithm metric tracking → MetricDefinitions with regex
> - Algorithm prints metrics to stdout
> - Regex captures values for CloudWatch
> - Required for HPO with custom algorithms

## RandomSeed Reproducibility Decision

```mermaid
flowchart TD
    Start([Reproducible<br/>Training Results]) --> SEED[RandomSeed +<br/>Controlled Environment]

    SEED --> CONFIG{Configuration}
    CONFIG --> SETSEED[Set RandomSeed<br/>hyperparameter]
    CONFIG --> FRAMEWORK[Framework-specific<br/>seed setting]
    CONFIG --> DETERMINISTIC[Enable deterministic<br/>operations where available]
    CONFIG --> DOCUMENT[Document seed<br/>values used]

    SEED --> BENEFIT[Reproducible experiments<br/>for comparison]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class SEED config
    class SETSEED,FRAMEWORK,DETERMINISTIC,DOCUMENT,BENEFIT note
```

> **Key Decision:** Reproducible training → RandomSeed + deterministic operations
> - Set both SageMaker and framework seeds
> - ❌ NOT reproducible without explicit seeds

## Insurance Fraud Target Leakage Decision

```mermaid
flowchart TD
    Start([Fraud Model<br/>Suspicious Performance]) --> LEAKAGE[Target Leakage<br/>Investigation]

    LEAKAGE --> CHECK{Check for}
    CHECK --> OUTCOME[Outcome-derived<br/>features]
    CHECK --> FUTURE[Future information<br/>in features]
    CHECK --> DERIVED[Settlement amount<br/>known only after fraud]
    CHECK --> TIMING[Check feature<br/>availability at prediction]

    LEAKAGE --> FIX[Remove leaked<br/>features, retrain]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CHECK question
    class LEAKAGE method
    class OUTCOME,FUTURE,DERIVED,TIMING,FIX note
```

> **Key Decision:** Suspiciously high performance → Check for target leakage
> - Features derived from outcome variable
> - ❌ NOT available at prediction time

## Rare Event Feature Engineering Decision

```mermaid
flowchart TD
    Start([0.1% Event Rate<br/>Feature Engineering]) --> FEATURES[Aggregated + Time<br/>+ Interaction Features]

    FEATURES --> CONFIG{Features}
    CONFIG --> AGG[Aggregated features<br/>over time windows]
    CONFIG --> VELOCITY[Velocity features<br/>rate of change]
    CONFIG --> INTERACT[Interaction features<br/>between variables]
    CONFIG --> IMBALANCE[Handle class imbalance<br/>in training]

    FEATURES --> APPROACH[Feature Store +<br/>Processing job]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class FEATURES method
    class AGG,VELOCITY,INTERACT,IMBALANCE,APPROACH note
```

> **Key Decision:** Rare event detection features → Aggregated + velocity + interaction
> - Time-window aggregations capture patterns
> - Velocity features detect abnormal rates

## Exploratory Analysis with Athena Decision

```mermaid
flowchart TD
    Start([Quick Exploratory<br/>Data Analysis]) --> ATHENA[Athena +<br/>Data Wrangler]

    ATHENA --> CONFIG{Configuration}
    CONFIG --> QUERY[SQL queries<br/>on S3 data]
    CONFIG --> NOINFRA[No infrastructure<br/>to manage]
    CONFIG --> VISUAL[Data Wrangler<br/>for visualization]
    CONFIG --> SAMPLE[Sample data<br/>for quick insights]

    ATHENA --> RESULT[Rapid data<br/>exploration]

    %% Styling
    classDef service fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class ATHENA service
    class QUERY,NOINFRA,VISUAL,SAMPLE,RESULT note
```

> **Key Decision:** Quick data exploration → Athena + Data Wrangler
> - Serverless SQL on S3
> - ❌ NOT spin up EMR for simple exploration

## Retail Forecasting Global Model Decision

```mermaid
flowchart TD
    Start([500 SKUs<br/>Category Forecasting]) --> GLOBAL[Global Model +<br/>Hierarchical Reconciliation]

    GLOBAL --> CONFIG{Configuration}
    CONFIG --> SINGLE[Single DeepAR<br/>across all SKUs]
    CONFIG --> CATEGORY[Category as<br/>categorical feature]
    CONFIG --> HIERARCHY[Hierarchical<br/>reconciliation]
    CONFIG --> CROSS[Cross-category<br/>pattern learning]

    GLOBAL --> BENEFIT[Better than 500<br/>separate models]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class CONFIG question
    class GLOBAL method
    class SINGLE,CATEGORY,HIERARCHY,CROSS,BENEFIT note
```

> **Key Decision:** Multi-SKU forecasting → Global DeepAR + hierarchical reconciliation
> - Single model learns cross-category patterns
> - ❌ NOT separate model per SKU (loses shared patterns)

## Overfitting Diagnosis Decision

```mermaid
flowchart TD
    Start([High Train<br/>Low Validation]) --> CURVES[Learning Curves<br/>Plot BOTH metrics]

    CURVES --> ANALYZE{Curve Pattern?}
    ANALYZE -->|Diverging| OVERFIT[Overfitting<br/>Regularize]
    ANALYZE -->|Plateauing| UNDERFIT[Underfitting<br/>More capacity]

    OVERFIT --> FIX1[Dropout<br/>L2 Regularization]
    UNDERFIT --> FIX2[More features<br/>Deeper model]

    CURVES --> NOTE[Plot train + val vs<br/>dataset size + epochs]

    %% Styling
    classDef method fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class ANALYZE question
    class CURVES,OVERFIT,UNDERFIT,FIX1,FIX2 method
    class NOTE note
```

> **Key Decision:** 95% train / 76% validation accuracy → Learning Curves
> - Plot BOTH train and validation metrics
> - Diverging = overfitting → regularization
> - ❌ NOT validation-only plot (misses diagnosis)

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
16. **Multi-algorithm comparison** -> Separate tuning jobs per algorithm
17. **GPU distributed training** -> ml.p4d.24xlarge + EFA
18. **Expand hyperparameter range** -> TRANSFER_LEARNING warm start type
19. **Autopilot regression** -> MSE metric ONLY
20. **Split into K parts** -> K-fold cross-validation (NOT holdout)
21. **Training code storage** -> ECR (NOT ECS, NOT S3)
22. **Data sanitization** -> Processing Jobs (SKLearnProcessor or PySparkProcessor)
23. **Notebook cost optimization** -> Lifecycle Configuration (stop/start, not terminate)
24. **XGBoost tuning** -> Set RANGES (not values), MAXIMIZE auc
25. **Multicollinearity** -> PCA (drop LOW variance components)
26. **Multicollinearity advanced** -> VIF + Polynomial + Ridge + RFE
27. **Feature analysis** -> Data Wrangler (VIF + PCA + Lasso)
28. **Logarithmic scaling HPO** -> For parameters spanning orders of magnitude
29. **Early stopping HPO** -> BestObjectiveNotImproving (cost savings)
30. **Time series expanding window** -> sklearn TimeSeriesSplit (growing training)
31. **Time series sliding window** -> Custom fixed-size window
32. **Seasonal time series** -> Cohort grouping (same season in train/test)
33. **Warm start HPO valid** -> Same objective metric + same total HP count
34. **Underperforming HPO jobs** -> Automatic early stopping (TrainingJobEarlyStoppingType: Auto)
35. **50M+ categorical values** -> Feature Hashing (fixed buckets, reduced memory)
36. **Temporal churn validation** -> Time Series Split + Cohort Grouping
37. **Overfitting diagnosis** -> Learning Curves (plot BOTH train + validation)
38. **High train / low val accuracy** -> Dropout + L2 regularization
39. **Multi-order ranges (0.0001-0.1)** -> Logarithmic ScalingType
40. **Expensive training + intermediate metrics** -> Hyperband + Early Stopping + Spot
41. **No intermediate metrics + budget** -> Random/Bayesian + Spot + Checkpointing
42. **Multiple architectures HPO** -> Separate tuning jobs + MaxParallelTrainingJobs
43. **Custom libraries + 500GB sequential** -> Extend DL Container + Pipe Mode
44. **Medical imaging + class imbalance** -> Transfer Learning + Class Weights + GradCAM
45. **Reduce 6h to 2h training** -> Distributed Data Parallel + FSx Lustre
46. **Custom algorithm metric tracking** -> MetricDefinitions with regex patterns
47. **Reproducible training results** -> RandomSeed + deterministic operations
48. **Insurance fraud suspicious performance** -> Target leakage investigation
49. **Rare event (0.1%) feature engineering** -> Aggregated + velocity + interaction features
50. **Quick exploratory analysis** -> Athena + Data Wrangler (serverless)
51. **Multi-SKU retail forecasting** -> Global DeepAR + hierarchical reconciliation
