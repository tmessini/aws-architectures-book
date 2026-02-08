# SageMaker Deployment Decision Tree

> **Purpose:** Choose the right deployment pattern, endpoint configuration, and scaling strategy for SageMaker model hosting.

## Inference Type Decision

```mermaid
flowchart TD
    Start([Inference Need]) --> Q1{Latency requirement?}

    Q1 -->|Real-time < 100ms| REALTIME[Real-time Endpoint<br/>Hosting Services]
    Q1 -->|Near real-time| ASYNC[Async Inference<br/>Queue-based]
    Q1 -->|Batch, no latency SLA| BATCH[Batch Transform<br/>No endpoint needed]

    REALTIME --> Q2{Traffic pattern?}
    Q2 -->|Steady| PROVISIONED[Provisioned<br/>Concurrency]
    Q2 -->|Spiky/Variable| AUTOSCALE[Application<br/>Auto Scaling]
    Q2 -->|Unpredictable| SERVERLESS[Serverless<br/>Inference]

    BATCH --> B_NOTE[Offline processing<br/>S3 input/output<br/>No persistent endpoint]
    ASYNC --> A_NOTE[Large payloads<br/>Long processing]

    BATCH --> TRANSFORMER[Use Transformer<br/>from Estimator]

    %% Styling
    classDef endpoint fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class REALTIME,ASYNC,BATCH,PROVISIONED,AUTOSCALE,SERVERLESS endpoint
    class B_NOTE,A_NOTE note
```

## A/B Testing and Traffic Splitting Decision

```mermaid
flowchart TD
    Start([Model Comparison]) --> Q1{Test type?}

    Q1 -->|A/B testing| VARIANTS[ProductionVariants<br/>Same endpoint]
    Q1 -->|Shadow testing| SHADOW[Shadow Mode<br/>Duplicate traffic]
    Q1 -->|Canary deployment| CANARY[Gradual traffic<br/>shift]

    VARIANTS --> V_CONFIG[InitialVariantWeight<br/>per variant]
    V_CONFIG --> V_EXAMPLE["ModelA: 90%<br/>ModelB: 10%"]

    SHADOW --> S_NOTE[Risk-free validation<br/>No user impact]
    CANARY --> C_NOTE[Progressive rollout<br/>Monitor metrics]

    Start --> Q2{Multiple models?}
    Q2 -->|2 models, compare| VARIANTS
    Q2 -->|New model, validate| SHADOW
    Q2 -->|Gradual rollout| CANARY

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000
    classDef example fill:#FFFACD,stroke:#DAA520,stroke-width:1px,color:#000000

    class Start start
    class Q1,Q2 question
    class VARIANTS,SHADOW,CANARY config
    class S_NOTE,C_NOTE note
    class V_CONFIG,V_EXAMPLE example
```

## Multi-Model Endpoint Decision

```mermaid
flowchart TD
    Start([Hosting Models]) --> Q1{Number of models?}

    Q1 -->|1-10 models| SINGLE[Single-Model<br/>Endpoints]
    Q1 -->|10-100 models| Q2{Model sizes?}
    Q1 -->|100-1000+ models| MULTI[Multi-Model<br/>Endpoint]

    Q2 -->|Large models| SINGLE
    Q2 -->|Small models| MULTI

    MULTI --> M_NOTE[Share instance<br/>Dynamic loading]
    SINGLE --> S_NOTE[Dedicated resources<br/>Consistent latency]

    MULTI --> Q3{Access pattern?}
    Q3 -->|Frequent all| WARM[Preload models]
    Q3 -->|Long tail| COLD[On-demand loading]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class SINGLE,MULTI,WARM,COLD config
    class M_NOTE,S_NOTE note
```

## Auto Scaling Decision

```mermaid
flowchart TD
    Start([Scaling Strategy]) --> Q1{Scaling metric?}

    Q1 -->|Invocations| TARGET[Target Tracking<br/>InvocationsPerInstance]
    Q1 -->|CPU/Memory| TARGET_UTIL[Target Tracking<br/>CPUUtilization]
    Q1 -->|Custom metric| STEP[Step Scaling<br/>CloudWatch Alarms]
    Q1 -->|Scheduled| SCHEDULED[Scheduled Scaling<br/>Time-based]

    TARGET --> T_RECOMMEND[RECOMMENDED<br/>Simpler, automatic]
    STEP --> ST_NOTE[More control<br/>Complex setup]

    TARGET --> CONFIG["TargetValue: 750<br/>ScaleOutCooldown: 300"]

    Start --> Q2{Scaling speed?}
    Q2 -->|Fast scale-out| AGGRESSIVE[Lower cooldown<br/>Higher target]
    Q2 -->|Stable| CONSERVATIVE[Higher cooldown<br/>Lower target]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000
    classDef recommend fill:#98FB98,stroke:#228B22,stroke-width:3px,color:#000000

    class Start start
    class Q1,Q2 question
    class TARGET,TARGET_UTIL,STEP,SCHEDULED,AGGRESSIVE,CONSERVATIVE config
    class ST_NOTE note
    class T_RECOMMEND recommend
    class CONFIG note
```

## MLOps Deployment Pipeline Decision

```mermaid
flowchart TD
    Start([MLOps Pipeline]) --> Q1{Environment?}

    Q1 -->|Full pipeline| STUDIO[SageMaker Studio<br/>+ CodePipeline]
    Q1 -->|Simple deployment| SDK[SageMaker SDK<br/>direct deploy]

    STUDIO --> STAGES{Deployment Stages}
    STAGES --> DEV[Development<br/>Auto-deploy]
    DEV --> STAGING[Staging<br/>Integration tests]
    STAGING --> APPROVAL{Manual Approval<br/>Gate}
    APPROVAL -->|Approved| PROD[Production<br/>Deploy]
    APPROVAL -->|Rejected| DEV

    PROD --> MONITOR[Model Monitor<br/>+ CloudWatch]

    %% Styling
    classDef pipeline fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef stage fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000
    classDef approval fill:#FFB6C1,stroke:#DC143C,stroke-width:2px,color:#000000

    class Start start
    class Q1,STAGES question
    class STUDIO,SDK,PROD,MONITOR pipeline
    class DEV,STAGING stage
    class APPROVAL approval
```

> **Rule:** MLOps deployment MUST follow: Staging → Manual Approval → Production. Never deploy directly to production.

## Model Registry Decision

```mermaid
flowchart TD
    Start([Model Management]) --> Q1{Scope?}

    Q1 -->|Single account| REGISTRY[Model Registry<br/>Model Groups]
    Q1 -->|Cross-account| RAM[AWS RAM<br/>+ Model Registry]
    Q1 -->|Cross-region| MULTI_REG[Multi-region<br/>Registry sync]

    REGISTRY --> VERSIONS[Model Versions<br/>Approval workflow]
    RAM --> RAM_NOTE[Share model packages<br/>across accounts]

    VERSIONS --> APPROVAL{Approval?}
    APPROVAL -->|Manual| PENDING[PendingManualApproval]
    APPROVAL -->|Auto| APPROVED[Approved status]

    %% Styling
    classDef config fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,APPROVAL question
    class REGISTRY,RAM,MULTI_REG,VERSIONS,PENDING,APPROVED config
    class RAM_NOTE note
```

## Keyword -> Configuration Mapping

| Keywords / Signals | Configuration | Reasoning |
|--------------------|---------------|-----------|
| MLOps pipeline | SageMaker Studio + CodePipeline | End-to-end automation |
| staging → production | Manual approval gate | Governance requirement |
| reuse training transforms | Spark ML Serving | Inference pipeline consistency |
| A/B testing | ProductionVariants on same endpoint | Traffic splitting |
| traffic splitting | InitialVariantWeight | Percentage-based routing |
| real-time, low latency | Real-time endpoint | Synchronous inference |
| batch processing, offline | Batch Transform | No endpoint needed |
| large datasets, periodic scoring | Batch Transform | No persistent endpoint |
| batch predictions from estimator | Transformer | Extend estimator to Transformer |
| large payload, async | Async Inference | Queue-based processing |
| 500+ small models | Multi-Model Endpoint | Cost optimization |
| horizontal scaling | Application Auto Scaling | Handle traffic spikes |
| target tracking | SageMakerVariantInvocationsPerInstance | Recommended scaling |
| shadow testing | Shadow mode deployment | Risk-free validation |
| zero downtime update | UpdateEndpoint | Rolling update |
| cross-account models | AWS RAM + Model Registry | Share model packages |
| model approval workflow | Model Registry + approval status | Governance |

## Elimination Rules

| Never Choose | When | Because |
|--------------|------|---------|
| Multi-Model Endpoint | Large models (>5GB) | Memory constraints |
| Batch Transform | Real-time latency required | No endpoint = no real-time |
| Step Scaling | Simple invocation-based scaling | Target tracking is simpler |
| Serverless | Consistent high traffic | Provisioned is more cost-effective |
| Single endpoint per model | 500+ similar small models | Cost prohibitive |
| Manual approval | CI/CD automation needed | Blocks pipeline |

## Deployment Workflow

### Three-Step Deployment Process

```
1. CreateModel        -> Model artifact + container
2. CreateEndpointConfig -> Instance type + variants
3. CreateEndpoint      -> Deploy and start serving
```

### Zero-Downtime Update

```python
# UpdateEndpoint for rolling update
sagemaker_client.update_endpoint(
    EndpointName='my-endpoint',
    EndpointConfigName='new-config'
)
# Automatically handles blue-green deployment
```

## Production Variants Configuration

```python
production_variants = [
    {
        'VariantName': 'ModelA',
        'ModelName': 'model-a',
        'InitialInstanceCount': 2,
        'InstanceType': 'ml.m5.xlarge',
        'InitialVariantWeight': 0.9  # 90% traffic
    },
    {
        'VariantName': 'ModelB',
        'ModelName': 'model-b',
        'InitialInstanceCount': 1,
        'InstanceType': 'ml.m5.xlarge',
        'InitialVariantWeight': 0.1  # 10% traffic
    }
]
```

## Auto Scaling Configuration

### Target Tracking (Recommended)

```python
scaling_policy = {
    'TargetTrackingScalingPolicyConfiguration': {
        'TargetValue': 750,  # Invocations per instance
        'PredefinedMetricSpecification': {
            'PredefinedMetricType': 'SageMakerVariantInvocationsPerInstance'
        },
        'ScaleOutCooldown': 300,
        'ScaleInCooldown': 300
    }
}
```

### Step Scaling (Complex scenarios)

```python
step_adjustments = [
    {'MetricIntervalLowerBound': 0, 'ScalingAdjustment': 1},
    {'MetricIntervalLowerBound': 500, 'ScalingAdjustment': 2},
    {'MetricIntervalLowerBound': 1000, 'ScalingAdjustment': 4}
]
```

## Batch Transform Configuration

```python
# Create Transformer from Estimator for batch predictions
transformer = estimator.transformer(
    instance_count=1,
    instance_type='ml.m5.xlarge',
    output_path='s3://bucket/output/'
)

# Run batch transform
transformer.transform(
    data='s3://bucket/input/',
    content_type='text/csv',
    split_type='Line'
)
```

> **Rules:**
> - Large datasets, periodic scoring → Batch Transform (no persistent endpoint)
> - Batch predictions → Extend Estimator to Transformer
> - No need to maintain always-on endpoint for batch workloads

## Endpoint Type Comparison

| Type | Latency | Cost Model | Best For |
|------|---------|------------|----------|
| Real-time | Low (<100ms) | Per instance-hour | Interactive applications |
| Async | Variable | Per instance-hour | Large payloads, long inference |
| Batch Transform | High (minutes) | Per job | Bulk processing, no endpoint |
| Serverless | Variable | Per request + compute | Unpredictable traffic |
| Multi-Model | Variable | Shared instance | Many small models |

## Multi-Model Endpoint Details

| Aspect | Single-Model | Multi-Model |
|--------|--------------|-------------|
| Models per endpoint | 1 | 1000+ |
| Memory sharing | No | Yes |
| Cold start | No | Yes (first load) |
| Cost at scale | High | Low |
| Latency consistency | High | Variable |

### Multi-Model Invocation

```python
response = runtime_client.invoke_endpoint(
    EndpointName='multi-model-endpoint',
    TargetModel='model-a.tar.gz',  # Specify which model
    Body=payload
)
```

## Shadow Testing Configuration

```python
# Shadow variant receives copy of traffic but responses discarded
shadow_variant = {
    'VariantName': 'ShadowModel',
    'ModelName': 'new-model',
    'InitialInstanceCount': 1,
    'InstanceType': 'ml.m5.xlarge',
    'InitialVariantWeight': 0  # No production traffic
}
# Configure shadow mode in endpoint config
```

## Inference Pipeline

```mermaid
flowchart LR
    INPUT[Input Data] --> PREPROCESS[Preprocessing<br/>Container]
    PREPROCESS --> MODEL[Model<br/>Container]
    MODEL --> POSTPROCESS[Postprocessing<br/>Container]
    POSTPROCESS --> OUTPUT[Output]

    %% Styling
    classDef container fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    class PREPROCESS,MODEL,POSTPROCESS container
```

## Real-World Scenarios

### Scenario 1: A/B Testing New Model
**Requirement:** Test new model with 10% of traffic
**Decision:** ProductionVariants on same endpoint
**Configuration:** ModelA: 90%, ModelB: 10%

### Scenario 2: Validate Model Without Risk
**Requirement:** Validate new model without affecting users
**Decision:** Shadow Testing
**Configuration:** Shadow variant with 0 weight, receives traffic copy

### Scenario 3: Cost-Effective Multi-Tenant
**Requirement:** Host 500 customer-specific models
**Decision:** Multi-Model Endpoint
**Reasoning:** Share instance resources, dynamic loading

### Scenario 4: Handle Traffic Spikes
**Requirement:** Scale endpoint for variable traffic
**Decision:** Target Tracking Auto Scaling
**Configuration:** SageMakerVariantInvocationsPerInstance: 750

### Scenario 5: Offline Batch Scoring
**Requirement:** Score 1M records weekly
**Decision:** Batch Transform
**Reasoning:** No endpoint needed, S3-to-S3 processing

### Scenario 6: Cross-Account Model Sharing
**Requirement:** Share models across dev/prod accounts
**Decision:** AWS RAM + Model Registry
**Configuration:** Share model package group via RAM

### Scenario 7: Zero-Downtime Model Update
**Requirement:** Update model without service interruption
**Decision:** UpdateEndpoint with new EndpointConfig
**Reasoning:** Automatic blue-green deployment

## Common Mistakes

1. **Mistake:** Creating separate endpoints for A/B testing
   **Correct:** Use ProductionVariants on single endpoint

2. **Mistake:** Using step scaling for simple scenarios
   **Correct:** Target tracking is recommended for most cases

3. **Mistake:** Multi-Model Endpoint for large models
   **Correct:** Use single-model endpoints for models >5GB

4. **Mistake:** Real-time endpoint for batch processing
   **Correct:** Use Batch Transform for offline scoring

5. **Mistake:** Manual endpoint updates for deployments
   **Correct:** Use UpdateEndpoint for zero-downtime rolling updates

6. **Mistake:** Separate endpoint per small model (500+)
   **Correct:** Multi-Model Endpoint for cost optimization

7. **Mistake:** REST endpoint terminology
   **Correct:** SageMaker endpoints are HTTPS endpoints

## Endpoint Invocation

```python
# Real-time endpoint (HTTPS)
runtime_client = boto3.client('sagemaker-runtime')
response = runtime_client.invoke_endpoint(
    EndpointName='my-endpoint',
    ContentType='application/json',
    Body=json.dumps(payload)
)
```

## Model Registry Workflow

```mermaid
flowchart TD
    TRAIN[Train Model] --> REGISTER[Register Model<br/>Version]
    REGISTER --> PENDING[PendingManualApproval]
    PENDING --> REVIEW{Review}
    REVIEW -->|Approve| APPROVED[Approved]
    REVIEW -->|Reject| REJECTED[Rejected]
    APPROVED --> DEPLOY[Deploy to<br/>Endpoint]

    %% Styling
    classDef action fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef status fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000

    class TRAIN,REGISTER,DEPLOY action
    class PENDING,APPROVED,REJECTED status
    class REVIEW question
```

---

# Advanced Deployment Patterns

## Inference Optimization

| Technique | Use Case |
|-----------|----------|
| SageMaker Neo | Compile model for target platform (reduces latency) |
| Inference Pipeline | Preprocessing + inference in sequence |
| Spark ML Serving | Reuse training transforms in inference (ensures consistency) |
| Lambda serialization | IoT inference request serialization |

> **Rule:** Spark ML Serving reuses training transforms in inference pipeline. Use to ensure preprocessing consistency between training and inference.

### Inference Pipeline Configuration

```python
# Multiple containers in sequence
create_model(
    Containers=[
        {"Image": "sklearn-container"},  # Preprocessing
        {"Image": "xgboost-container"}   # Inference
    ]
)
# Note: Use Containers parameter, NOT PrimaryContainer
```

## Testing Strategies

| Strategy | Use Case | User Impact |
|----------|----------|-------------|
| A/B Testing | Compare models in production | Yes (split traffic) |
| Shadow Testing | Validate without user impact | No |
| Online Testing | Live production data | Yes |
| Offline Testing | Historical/test data | No |

### Shadow Testing Details

- Deploy new model as shadow variant
- Route 100% traffic to BOTH models
- Only current model's responses returned to users
- Log both responses for offline comparison
- Catches config errors before user impact

## Scaling Strategies

| Traffic Pattern | Recommendation |
|-----------------|----------------|
| Consistent, predictable | Standard endpoint + fixed instances |
| Variable spikes | Production Variant + autoscaling |
| Sporadic/unpredictable | Serverless inference |
| Batch (daily/hourly) | Batch Transform |
| 500+ models, moderate traffic | Multi-model endpoint |

### Elastic Inference

- Attach fractional GPU to CPU instances
- Cost optimization for GPU inference
- NOT for traffic splitting (use Production Variants)

## Monitoring & Debugging

| Need | Solution |
|------|----------|
| Track training experiments | SageMaker Experiments (log_parameter, log_metric) |
| Model performance degradation | SageMaker Model Monitor |
| Data drift detection | Model Monitor |
| Bias drift detection | Model Monitor |
| Visualize metrics | CloudWatch Dashboard |

## Multi-Account Governance

### Central Model Registry Pattern

```
Central Account:
├── Model Registry (model groups)
├── AWS RAM (share model packages)
├── EventBridge (cross-account tracking)
└── Automatic lineage tracking + audit trails

Spoke Accounts:
├── Access shared model groups via RAM
├── Deploy models to local endpoints
└── EventBridge events for tracking
```

### Model Lifecycle Stages

```
Pending -> Approved -> Production
```

## Deployment Decision Matrix

| Scenario | Solution |
|----------|----------|
| Compare models (with users) | Production Variants (A/B test) |
| Test without user impact | Shadow Testing |
| Offline validation | Alpha endpoints + test data |
| Performance benchmarking | Load testing + CloudWatch |

## Cost Optimization

| Strategy | Solution |
|----------|----------|
| Many small models | Multi-model endpoint |
| Periodic batch | Batch Transform (no endpoint) |
| Variable traffic | Autoscaling + Serverless |
| GPU inference on budget | Elastic Inference |

## Related Decisions

- [ML Algorithms Decisions](./ml-algorithms-decisions.md) - Algorithm selection
- [SageMaker Training Decisions](./sagemaker-training-decisions.md) - Training configuration
- [ML Evaluation & Security](./ml-evaluation-security-decisions.md) - Security and monitoring
- [AI & ML Services Overview](./ai-ml-decisions.md) - High-level service selection

---

## Quick Reference

1. **A/B testing** -> ProductionVariants on same endpoint (single endpoint, multiple variants)
2. **Traffic splitting** -> InitialVariantWeight per variant
3. **Shadow testing** -> Variant with weight=0, receives traffic copy
4. **Real-time inference** -> Real-time endpoint (HTTPS)
5. **Batch scoring** -> Batch Transform (no endpoint)
6. **Async large payloads** -> Async Inference
7. **500+ small models** -> Multi-Model Endpoint
8. **Auto scaling spiky traffic** -> Target Tracking (RECOMMENDED over step scaling)
9. **Zero-downtime update** -> UpdateEndpoint (modify without taking offline)
10. **Cross-account sharing** -> AWS RAM + Model Registry
11. **Model approval** -> Model Registry with approval workflow
12. **Deployment steps** -> Model -> EndpointConfig -> Endpoint
13. **Endpoint type** -> HTTPS (not REST)
14. **Scaling metric** -> SageMakerVariantInvocationsPerInstance
15. **Canary deployment** -> Gradual weight shift between variants
16. **MLOps pipeline** -> SageMaker Studio + CodePipeline (staging → approval → production)
17. **Reuse training transforms** -> Spark ML Serving (inference pipeline consistency)
18. **Large datasets, periodic** -> Batch Transform (no persistent endpoint)
19. **Batch predictions** -> Transformer (extend Estimator to Transformer)
