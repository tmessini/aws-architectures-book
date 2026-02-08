# ML Algorithm Selection Decision Tree

> **Purpose:** Choose the right ML algorithm based on problem type, data characteristics, and business requirements.

## Algorithm Selection by Problem Type

```mermaid
flowchart TD
    Start([ML Problem]) --> Q1{Problem Type?}

    Q1 -->|Classification| Q2{Binary or<br/>Multi-class?}
    Q1 -->|Regression| Q3{Data Size?}
    Q1 -->|Clustering| KMEANS[K-Means]
    Q1 -->|Anomaly Detection| RCF[Random Cut<br/>Forest]
    Q1 -->|Recommendations| Q4{Type?}
    Q1 -->|Time Series| DEEPAR[DeepAR]
    Q1 -->|Computer Vision| Q5{Task?}
    Q1 -->|NLP| Q6{Task?}

    Q2 -->|Binary| Q7{Interpretability?}
    Q2 -->|Multi-class| Q8{Data Type?}

    Q7 -->|High| LINEAR[Linear Learner]
    Q7 -->|Low, accuracy priority| XGBOOST[XGBoost]

    Q8 -->|Tabular| XGBOOST
    Q8 -->|Images| IMAGE_CLASS[Image<br/>Classification]

    Q3 -->|Small-Medium| LINEAR
    Q3 -->|Large/Complex| XGBOOST

    Q4 -->|Item similarity| KNN[K-Nearest<br/>Neighbors]
    Q4 -->|User-item| FM[Factorization<br/>Machines]
    Q4 -->|Collaborative filtering| FM

    Q5 -->|Single label| IMAGE_CLASS
    Q5 -->|Multiple objects| OBJ_DET[Object<br/>Detection]
    Q5 -->|Segmentation| SEMANTIC[Semantic<br/>Segmentation]

    Q6 -->|Sentiment/Entities| COMPREHEND[Amazon<br/>Comprehend]
    Q6 -->|Word embeddings| BLAZING[BlazingText]
    Q6 -->|Topic modeling| NTM[Neural Topic<br/>Model]
    Q6 -->|Translation| SEQ2SEQ[Sequence-to-<br/>Sequence]

    %% Styling
    classDef algorithm fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3,Q4,Q5,Q6,Q7,Q8 question
    class KMEANS,RCF,DEEPAR,LINEAR,XGBOOST,KNN,FM,IMAGE_CLASS,OBJ_DET,SEMANTIC,COMPREHEND,BLAZING,NTM,SEQ2SEQ algorithm
```

## Classification Algorithm Decision

```mermaid
flowchart TD
    Start([Classification]) --> Q1{Data Type?}

    Q1 -->|Tabular| Q2{Priority?}
    Q1 -->|Images| Q3{Task?}
    Q1 -->|Text| COMPREHEND[Amazon Comprehend]

    Q2 -->|Interpretability| LINEAR[Linear Learner<br/>predictor_type: binary_classifier]
    Q2 -->|Accuracy| XGBOOST[XGBoost<br/>objective: binary:logistic]
    Q2 -->|Speed + Accuracy| XGBOOST

    Q3 -->|Single label per image| IMAGE_CLASS[Image Classification]
    Q3 -->|Multiple objects + location| OBJ_DET[Object Detection]

    LINEAR --> L_USE[Logistic regression<br/>Feature importance visible]
    LINEAR --> L_METRICS[Classification metrics:<br/>F1, Precision, Recall<br/>DISCRETE values]
    XGBOOST --> X_USE[Gradient boosting<br/>Handles missing values]

    %% Styling
    classDef algorithm fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef use fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class LINEAR,XGBOOST,IMAGE_CLASS,OBJ_DET,COMPREHEND algorithm
    class L_USE,X_USE use
```

## Anomaly Detection Decision

```mermaid
flowchart TD
    Start([Anomaly Detection]) --> Q1{Data Type?}

    Q1 -->|Streaming| Q2{Real-time?}
    Q1 -->|Batch| RCF_BATCH[Random Cut Forest<br/>SageMaker]
    Q1 -->|Multidimensional| RCF_MULTI[Random Cut Forest<br/>Multiple features]

    Q2 -->|Yes| KDA_RCF[Kinesis Data Analytics<br/>+ Random Cut Forest]
    Q2 -->|Near real-time| RCF_STREAM[Random Cut Forest<br/>with streaming input]

    RCF_BATCH --> NOTE1[Unsupervised<br/>CPU-only instances]
    RCF_MULTI --> NOTE2[Handles high dimensions<br/>No labels required]
    KDA_RCF --> NOTE3[SQL RANDOM_CUT_FOREST<br/>function]

    %% Styling
    classDef algorithm fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef note fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class RCF_BATCH,RCF_MULTI,KDA_RCF,RCF_STREAM algorithm
    class NOTE1,NOTE2,NOTE3 note
```

## Computer Vision Decision

```mermaid
flowchart TD
    Start([Computer Vision]) --> Q1{Task?}

    Q1 -->|What is in image?| IMAGE_CLASS[Image Classification]
    Q1 -->|Where are objects?| OBJ_DET[Object Detection]
    Q1 -->|Pixel-level labels| SEMANTIC[Semantic Segmentation]
    Q1 -->|Pre-built API| REKOGNITION[Amazon Rekognition]

    IMAGE_CLASS --> IC_OUT[Single label<br/>per image]
    OBJ_DET --> OD_OUT[Bounding boxes<br/>+ labels]
    SEMANTIC --> SS_OUT[Per-pixel<br/>classification]

    OBJ_DET --> Q2{Small dataset?}
    Q2 -->|Yes| AUGMENT[Enable data<br/>augmentation]
    Q2 -->|No| TRAIN[Standard training]

    %% Styling
    classDef algorithm fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef output fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000
    classDef config fill:#FFFACD,stroke:#DAA520,stroke-width:1px,color:#000000

    class Start start
    class Q1,Q2 question
    class IMAGE_CLASS,OBJ_DET,SEMANTIC,REKOGNITION algorithm
    class IC_OUT,OD_OUT,SS_OUT output
    class AUGMENT,TRAIN config
```

## Recommendation System Decision

```mermaid
flowchart TD
    Start([Recommendations]) --> Q1{Type?}

    Q1 -->|Item-to-item similarity| KNN[K-Nearest Neighbors<br/>index_type: faiss.IVFFlat]
    Q1 -->|User-item interactions| FM[Factorization Machines]
    Q1 -->|Collaborative filtering| FM
    Q1 -->|Content-based| BLAZING[BlazingText<br/>Word2Vec mode]

    KNN --> KNN_USE[Similar items<br/>Customers also viewed]
    FM --> FM_USE[Personalized recs<br/>For you sections]

    FM --> Q2{Data sparsity?}
    Q2 -->|High| FM_SPARSE[FM handles sparse<br/>matrices well]
    Q2 -->|Low| FM_DENSE[FM with dense<br/>features]

    %% Styling
    classDef algorithm fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef use fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2 question
    class KNN,FM,BLAZING algorithm
    class KNN_USE,FM_USE,FM_SPARSE,FM_DENSE use
```

## NLP Algorithm Decision

```mermaid
flowchart TD
    Start([NLP Task]) --> Q1{Task Type?}

    Q1 -->|Sentiment analysis| COMPREHEND[Amazon Comprehend]
    Q1 -->|Entity extraction| Q2{Custom entities?}
    Q1 -->|Text classification| Q3{Pre-built or custom?}
    Q1 -->|Topic modeling| NTM[Neural Topic Model]
    Q1 -->|Word embeddings| BLAZING[BlazingText<br/>Word2Vec mode]
    Q1 -->|Translation/Seq| SEQ2SEQ[Sequence-to-Sequence]
    Q1 -->|Multi-language| COMPREHEND_ML[Comprehend<br/>Multi-language]

    Q2 -->|Standard entities| COMPREHEND
    Q2 -->|Domain-specific| COMP_CUSTOM[Comprehend<br/>Custom Entity]

    Q3 -->|Pre-built| COMPREHEND
    Q3 -->|Custom categories| BLAZING_CLASS[BlazingText<br/>Supervised mode]

    SEQ2SEQ --> SEQ_USE[Voice recognition<br/>Machine translation]

    %% Styling
    classDef algorithm fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef use fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1,Q2,Q3 question
    class COMPREHEND,NTM,BLAZING,SEQ2SEQ,COMP_CUSTOM,BLAZING_CLASS,COMPREHEND_ML algorithm
    class SEQ_USE use
```

## Classification Type Decision

```mermaid
flowchart TD
    Start([Classification Type]) --> Q1{Classes?}

    Q1 -->|2 classes, yes/no| BINARY[Binary Classification<br/>XGBoost binary:logistic]
    Q1 -->|3+ categories| MULTI[Multiclass Classification<br/>XGBoost multi:softmax]

    BINARY --> BIN_EX[Product success: yes/no<br/>Spam: yes/no]
    MULTI --> MULTI_EX[Benign/Malignant/Normal<br/>3+ categories = MULTICLASS]

    BINARY --> BIN_METRIC[Metrics: AUC, F1]
    MULTI --> MULTI_METRIC[Metrics: Accuracy, macro F1]

    %% Styling
    classDef algorithm fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000000
    classDef example fill:#E6E6FA,stroke:#9370DB,stroke-width:1px,color:#000000
    classDef question fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,color:#000000
    classDef start fill:#ADD8E6,stroke:#4169E1,stroke-width:2px,color:#000000

    class Start start
    class Q1 question
    class BINARY,MULTI algorithm
    class BIN_EX,MULTI_EX,BIN_METRIC,MULTI_METRIC example
```

> **Rules:**
> - Benign/Malignant classification: If 3+ categories (benign/malignant/normal) → MULTICLASS (NOT binary)
> - Product success (yes/no): Binary → XGBoost `binary:logistic`
> - Linear Learner classification: Returns DISCRETE metrics (F1, Precision, Recall)

## Keyword -> Algorithm Mapping

| Keywords / Signals | Algorithm | Reasoning |
|--------------------|-----------|-----------|
| product success, yes/no | XGBoost binary:logistic | Binary classification |
| benign/malignant (3+ classes) | Multiclass (NOT binary) | 3+ categories = multiclass |
| high/low classification | Linear Learner | Classification → discrete metrics |
| binary classification, yes/no | Linear Learner or XGBoost | binary:logistic objective |
| customer segmentation, grouping | K-Means | Unsupervised clustering |
| similar items, "also viewed" | KNN | Item-to-item similarity |
| personalized recommendations | Factorization Machines | User-item collaborative filtering |
| fraud detection, outliers | Random Cut Forest | Unsupervised anomaly detection |
| time series forecasting | DeepAR | Handles multiple related series |
| image categorization | Image Classification | Single label per image |
| object localization, bounding boxes | Object Detection | Multiple objects + positions |
| sentiment, entities, key phrases | Comprehend | Pre-built NLP APIs |
| word vectors, embeddings | BlazingText Word2Vec | Semantic word representations |
| topic discovery | Neural Topic Model | Unsupervised topic extraction |
| voice recognition, translation | Sequence-to-Sequence | Encoder-decoder architecture |
| content moderation | Comprehend or Rekognition | Text or image moderation |
| multi-language entity recognition | Comprehend | Supports 12+ languages |

## Elimination Rules

| Never Choose | When | Because |
|--------------|------|---------|
| Image Classification | Multiple objects per image | Use Object Detection instead |
| Object Detection | Single label needed | Overkill, use Image Classification |
| KNN | User personalization needed | Use Factorization Machines |
| Factorization Machines | Item-to-item only | Use KNN for pure similarity |
| Random Cut Forest | Labeled anomaly data exists | Use supervised classification |
| SageMaker built-in | Pre-built API exists | Over-engineered for simple tasks |
| DeepAR | Single time series | Standard forecasting methods work |
| Comprehend | Custom entity types | Use Comprehend Custom Entity |
| XGBoost | Need to explain predictions | Use Linear Learner for interpretability |
| Semantic Segmentation | Text problems | Semantic Segmentation is for images |
| Comprehend DetectSyntax | Understanding intent | Too granular - use DetectSentiment + DetectEntities + DetectKeyPhrases |
| Supervised Learning | No labeled data | Use unsupervised (K-Means, RCF) |
| Regression metrics | Classification problems | Use F1, AUC, Precision, Recall |
| Classification metrics | Regression problems | Use MAE, MSE, RMSE |

## Algorithm Comparison Matrix

| Algorithm | Problem Type | Supervised | GPU Support | Interpretability |
|-----------|--------------|------------|-------------|------------------|
| Linear Learner | Classification/Regression | Yes | Yes | High |
| XGBoost | Classification/Regression | Yes | Yes | Medium |
| K-Means | Clustering | No | Yes | Medium |
| KNN | Similarity/Classification | Yes | Yes | High |
| Factorization Machines | Recommendations | Yes | Yes | Low |
| Random Cut Forest | Anomaly Detection | No | **No (CPU only)** | Medium |
| DeepAR | Time Series | Yes | Yes | Low |
| Image Classification | Computer Vision | Yes | Yes | Low |
| Object Detection | Computer Vision | Yes | Yes | Low |
| BlazingText | NLP | Yes/No | Yes | Medium |
| Neural Topic Model | NLP | No | Yes | Medium |
| Seq2Seq | NLP/Translation | Yes | Yes | Low |

## SageMaker Built-in vs Comprehend/Rekognition

| Use Case | SageMaker Built-in | Pre-built API |
|----------|-------------------|---------------|
| Sentiment analysis | BlazingText (custom) | **Comprehend** (recommended) |
| Entity extraction | Custom NER | **Comprehend** (recommended) |
| Image labels | Image Classification | **Rekognition** (quick start) |
| Face detection | - | **Rekognition** (only option) |
| Custom image classes | **Image Classification** | Rekognition Custom Labels |
| Object detection | **Object Detection** | Rekognition (limited) |

## Data Size Recommendations

| Data Size | Classification | Regression | Recommendation |
|-----------|---------------|------------|----------------|
| < 1,000 rows | Linear Learner | Linear Learner | KNN |
| 1,000 - 100,000 | XGBoost | XGBoost | Factorization Machines |
| > 100,000 | XGBoost (distributed) | XGBoost (distributed) | FM (distributed) |
| Images < 1,000 | Image Classification + augmentation | - | - |
| Images > 10,000 | Image Classification | - | - |

## Real-World Scenarios

### Scenario 1: E-commerce Product Recommendations
**Requirement:** "Customers who viewed X also viewed Y"
**Decision:** K-Nearest Neighbors (KNN)
**Reasoning:** Item-to-item similarity, not user personalization

### Scenario 2: Customer Churn Prediction
**Requirement:** Predict if customer will cancel subscription (yes/no)
**Decision:** XGBoost with `objective: binary:logistic`
**Reasoning:** Binary classification with high accuracy priority

### Scenario 3: Customer Segmentation for Marketing
**Requirement:** Group customers by behavior for targeted campaigns
**Decision:** K-Means
**Reasoning:** Unsupervised clustering, no labels needed

### Scenario 4: Real-time Fraud Detection in Transactions
**Requirement:** Detect anomalous transactions in streaming data
**Decision:** Kinesis Data Analytics + Random Cut Forest
**Reasoning:** Streaming anomaly detection, no labeled fraud data

### Scenario 5: Product Image Categorization
**Requirement:** Classify product images into categories (clothing, electronics, etc.)
**Decision:** Image Classification
**Reasoning:** Single label per image

### Scenario 6: Warehouse Object Counting
**Requirement:** Count and locate boxes in warehouse images
**Decision:** Object Detection with data augmentation
**Reasoning:** Multiple objects + bounding boxes needed, augmentation for small dataset

### Scenario 7: Multi-language Customer Feedback Analysis
**Requirement:** Extract entities from feedback in 10 languages
**Decision:** Amazon Comprehend (multi-language support)
**Reasoning:** Supports 12+ languages for entity recognition

### Scenario 8: Call Center Voice Transcription
**Requirement:** Convert customer call audio to text with speaker labels
**Decision:** Amazon Transcribe + Sequence-to-Sequence for custom vocab
**Reasoning:** Pre-built transcription with optional custom vocabulary

## Common Mistakes

1. **Mistake:** Using SageMaker Image Classification for object counting
   **Correct:** Use Object Detection for bounding boxes and counting

2. **Mistake:** Building custom sentiment analysis model
   **Correct:** Use Amazon Comprehend for standard sentiment

3. **Mistake:** Using KNN for personalized user recommendations
   **Correct:** Use Factorization Machines for user-item collaborative filtering

4. **Mistake:** Running Random Cut Forest on GPU instances
   **Correct:** RCF is CPU-only; use ml.m5 or ml.c5 instances

5. **Mistake:** Using XGBoost when model explanation is critical
   **Correct:** Use Linear Learner for feature importance and interpretability

6. **Mistake:** Training Object Detection without augmentation on small dataset
   **Correct:** Enable data augmentation for datasets < 1,000 images

7. **Mistake:** Using Rekognition for document text extraction
   **Correct:** Use Textract for document OCR and form extraction

## XGBoost Hyperparameters Quick Reference

| Objective | Use Case |
|-----------|----------|
| `binary:logistic` | Binary classification (probability output) |
| `multi:softmax` | Multi-class classification (class labels) |
| `multi:softprob` | Multi-class classification (probabilities) |
| `reg:squarederror` | Regression |
| `reg:logistic` | Logistic regression for regression |

## Random Cut Forest Constraints

- **CPU Only:** Cannot use GPU instances (ml.p2, ml.p3, ml.g4)
- **Unsupervised:** No labeled data required
- **Anomaly Scores:** Returns anomaly score per data point
- **Streaming:** Can integrate with Kinesis Data Analytics via SQL

## K-Means Training Metrics

| Metric | Direction | Purpose |
|--------|-----------|---------|
| `test:msd` | MINIMIZE | Mean squared distance to cluster center (convergence) |
| `test:ssd` | MINIMIZE | Sum of squared distances |

> **Rule:** Monitor K-Means convergence with `test:msd` metric set to MINIMIZE objective.

## Reinforcement Learning

| Keywords | Use Case |
|----------|----------|
| Ongoing optimization | Reinforcement Learning |
| Learn from environment | Reinforcement Learning |
| Real-time feedback loop | Reinforcement Learning |
| Data center cooling | Reinforcement Learning |
| Robotics navigation | Reinforcement Learning |

> **Rule:** Reinforcement Learning learns from ACTIONS and REWARDS through continuous interaction with environment.

## Learning Modes Comparison

| Mode | Description | Speed | Use Case |
|------|-------------|-------|----------|
| Transfer Learning | Borrow pre-trained knowledge | FASTEST | Limited labeled data, proprietary images |
| Incremental Learning | Add to YOUR existing model | Medium | Evolving data, model updates |
| Online Learning | One sample at a time | SLOW | Streaming data, memory constraints |
| Out-of-core Learning | Data too big for memory | Slow | Very large datasets |

> **Rule:** Transfer Learning = FASTEST approach for limited data (borrow ImageNet, etc.)

## Visualization for Feature Analysis

| Variables | Chart Type | Use Case |
|-----------|------------|----------|
| 3 variables (x, y, size) | Bubble Chart | Show 3-dimensional relationships |
| Feature pairs | Pairs Plot | Pairwise feature relationships |
| Feature correlation | Covariance Matrix | Identify correlated features |

> **Rules:**
> - 3 variables → Bubble chart (x, y, size)
> - Feature pairs → Pairs plot
> - Correlation analysis → Covariance matrix

---

# Domain-Specific Decision Maps

## NLP Decision Map

### Entity Extraction & Recognition

| Requirement | Solution | Notes |
|-------------|----------|-------|
| Pre-built content moderation | Comprehend (DetectSentiment + DetectEntities) | Simplest approach |
| Multi-language (12+ languages) | Comprehend | Built-in support |
| Custom entities (legal, medical) | Comprehend Custom Entity Recognition | Train on domain terms |
| Scanned PDFs with entities | Textract -> Comprehend Custom -> Kendra | Full pipeline |
| Handwritten annotations | Textract | Handles handwriting |

### Sentiment Analysis

| Requirement | Solution |
|-------------|----------|
| Standard sentiment (pos/neg/neutral/mixed) | Comprehend DetectSentiment |
| Multi-faceted intent understanding | DetectSentiment + DetectEntities + DetectKeyPhrases |
| Sentiment enrichment pipeline | S3 -> Glue ETL -> Comprehend -> S3 -> SageMaker |

### Text Classification

| Requirement | Solution | Reasoning |
|-------------|----------|-----------|
| Phishing detection (multi-word phrases) | N-Gram + Binary Classifier | Analyzes phrase patterns |
| Spam/not spam | BlazingText OR Comprehend | Binary classification |
| Multi-class categories | BlazingText (supervised mode) | Custom categories |
| High-cardinality text features | Target Encoding + cross-validation | Handles many unique values |

### Speech & Translation

| Task | Algorithm |
|------|-----------|
| Voice recognition / speech-to-text | Sequence-to-Sequence |
| Language translation | Sequence-to-Sequence |
| Text summarization | Sequence-to-Sequence |
| Question answering | Sequence-to-Sequence |

### Text Feature Engineering

| Technique | Use When |
|-----------|----------|
| N-Gram | Phrase patterns matter (phishing, legal clauses) |
| TF-IDF | Rare/important words matter (document classification) |
| Bag-of-Words | Simple word frequency (baseline models) |
| Word2Vec (BlazingText) | Semantic word embeddings |

### NLP Preprocessing Sequence

1. Lowercase conversion
2. Remove special characters/punctuation
3. Tokenization
4. Remove stop words (optional)
5. Stemming/Lemmatization (optional)
6. Vectorization (N-Gram/TF-IDF/Word2Vec)

---

## Computer Vision Decision Map

### Task Selection

```
IF "What is this image?" (single label) -> Image Classification
IF "Where are objects?" (bounding boxes) -> Object Detection
IF "Pixel-level classification" -> Semantic Segmentation
IF "Pre-built API needed" -> Amazon Rekognition
```

### Image Classification Details

| Scenario | Approach |
|----------|----------|
| Single label categorization | Image Classification (CNN) |
| Multiple simultaneous labels | Image Classification (multi-label config) |
| Limited labeled data + proprietary images | Transfer Learning (FASTEST) |
| Medical imaging (high accuracy) | Image Classification + optimize for recall |
| Probability scores per class | Image Classification with softmax output |

### Object Detection Details

| Scenario | Approach |
|----------|----------|
| Multiple objects with locations | Object Detection (bounding boxes) |
| Multiple defects + localization | Object Detection + Data Augmentation |
| Real-time object tracking | Object Detection on video frames |
| Small objects in large images | Object Detection with anchor box tuning |
| Rare defects (< 0.1%) | Augment heavily + multi-label |

### Ground Truth Labeling Workflow

1. Ground Truth (human labeling)
2. Lambda functions (annotation consolidation + pre-labeling)
3. Image Classification (auto-annotation)
4. Active Learning loop (select hardest examples -> human -> retrain)

> **Rule:** Auto-annotation in Ground Truth uses Lambda + Image Classification for automated labeling.

### Ground Truth Annotation Consolidation

| Task Type | Consolidation Method |
|-----------|---------------------|
| Bounding Box | Finds most similar boxes across workers, uses majority voting |
| Semantic Segmentation | Applies smoothing function to pixel annotations |
| Image Classification | Majority voting across worker labels |
| Text Classification | Confidence-weighted aggregation |

> Lambda functions handle automated annotation consolidation for all task types.

### CV Training Optimization

| Issue | Solution |
|-------|----------|
| Overfitting (95% train, 85% test) | Increase dropout at flatten layer |
| Large datasets > EBS volume | Pipe input mode |
| Distributed image processing | SageMaker Processing + ShardedByS3Key |
| Need faster training | SageMaker Training Compiler |

### CV Preprocessing

- **Normalization:** Subtract mean, divide by std; scale to [0,1] or [-1,1]
- **Augmentation:** Rotation, flipping, scaling, color jittering, cropping
- **Sizing:** Resize all to consistent dimensions (224x224, 299x299, 512x512)

### CV Common Pitfalls

| Mistake | Correction |
|---------|------------|
| Object Detection for "What is this?" | Use Image Classification |
| Semantic Segmentation for classification | Overkill, use Image Classification |
| K-Means for image classification | K-Means is clustering, not supervised |
| Not using Transfer Learning with limited data | Speeds up training significantly |

---

## Time Series Decision Map

### Univariate vs Multivariate

| Type | Solution |
|------|----------|
| Single variable (stock price, single product sales) | DeepAR |
| Multiple related variables (multi-department) | DeepAR with dynamic features |
| Multiple correlated sensors | DeepAR with all sensor readings |

### Time Series Cross-Validation (CRITICAL)

```
ALWAYS use TimeSeriesSplit for time series data
NEVER use K-Fold (breaks temporal order, causes data leakage)

TimeSeriesSplit preserves temporal order:
- Split 1: Train[0:100], Test[100:200]
- Split 2: Train[0:200], Test[200:300]
- Always: past -> future
```

### Time Series Anomaly Detection

| Scenario | Solution |
|----------|----------|
| Real-time streaming anomalies | Kinesis Data Analytics + Random Cut Forest |
| Batch anomaly detection | Random Cut Forest on historical data |
| IoT sensor anomalies | Kinesis Streams -> Kinesis Analytics (RCF) -> OpenSearch + alerts |

### DeepAR Hyperparameters

| Parameter | Purpose |
|-----------|---------|
| context_length | How much history to use |
| prediction_length | Forecast horizon |
| num_cells | LSTM units |
| epochs | Training iterations |

### Time Series Preprocessing

| Issue | Solution |
|-------|----------|
| Missing timestamps | Forward fill, backward fill, linear interpolation |
| Outliers | Use MAE loss (robust), or outlier removal |
| Different scales across series | Z-score normalization per series |
| Non-stationary data | Apply differencing |

---

## Anomaly Detection Decision Map

### Streaming vs Batch

| Scenario | Solution |
|----------|----------|
| IoT sensor streams | Kinesis Data Analytics + RCF |
| Real-time IoT with alerting | Kinesis Streams -> Flink -> RCF -> OpenSearch + alerts |
| Batch historical analysis | SageMaker Random Cut Forest |
| Multidimensional data (GPS, delivery) | Random Cut Forest (handles correlations) |

### Fraud Detection

| Scenario | Solution |
|----------|----------|
| Duplicate accounts | Glue FindMatches (precision='recall') |
| Imbalanced fraud (0.1% rate) | XGBoost + scale_pos_weight + threshold tuning |
| Transaction anomalies | Random Cut Forest on transaction features |

### Quality Control / Defects

| Scenario | Solution |
|----------|----------|
| Manufacturing defects (multiple types) | Object Detection + augmentation |
| Continuous monitoring | Real-time: Kinesis -> RCF -> Alerts |
| Pixel-level defects | Semantic Segmentation |

### Anomaly Detection Decisions

| Question | Answer |
|----------|--------|
| Have labeled anomalies? | Supervised (XGBoost, classification) |
| No labels? | Unsupervised (RCF, autoencoders) |
| Need immediate alerts? | Kinesis + RCF |
| Periodic analysis? | SageMaker RCF + Batch Transform |
| Single metric? | Simple threshold or DeepAR |
| Multiple correlated features? | RCF (handles correlations) |

---

## Recommendation Systems Decision Map

### Algorithm Selection

| Scenario | Algorithm |
|----------|-----------|
| User-item interactions (clicks, purchases) | Collaborative Filtering |
| Sparse user-item matrix | Factorization Machines |
| Similar items based on features | KNN (item-to-item) |
| Text-based similarity | Neural Topic Model |
| Cold start (new users/items) | Hybrid: content-based + collaborative |

### Feature Engineering for Recommendations

**User Features:**
- Demographics (age, location)
- Behavioral (click rate, purchase frequency)
- Temporal (time of day, day of week)
- Recency (days since last purchase)

**Item Features:**
- Category, brand, price
- Popularity (view count, purchase count)
- Seasonality
- Text features (from descriptions using NLP)

### Evaluation Metrics

| Metric | Use Case |
|--------|----------|
| NDCG | Ranking quality |
| MAP | Mean Average Precision |
| Precision@K, Recall@K | Top-K recommendations |
| CTR | Click-through rate |

### Deployment Patterns

| Pattern | Solution |
|---------|----------|
| Batch recommendations (daily email) | SageMaker Batch Transform |
| Real-time website | SageMaker endpoint + Feature Store |
| A/B testing recommendations | Production Variants (90%/10% split) |

---

## Domain Quick Rules

### NLP Quick Rules
```
IF offensive content scanning -> THEN Comprehend
IF scanned PDFs + entities -> THEN Textract + Comprehend Custom + Kendra
IF voice recognition -> THEN Sequence-to-Sequence
IF phishing detection -> THEN N-Gram + Binary Classifier
IF high-cardinality text -> THEN Target Encoding + cross-validation
```

### Computer Vision Quick Rules
```
IF "What is this?" -> THEN Image Classification
IF "Where are things?" -> THEN Object Detection
IF pixel-level precision -> THEN Semantic Segmentation
IF limited data + proprietary images -> THEN Transfer Learning
IF multiple defects + rare classes -> THEN Object Detection + augmentation
IF overfitting (95% train, 85% test) -> THEN increase dropout at flatten layer
```

### Time Series Quick Rules
```
IF time series cross-validation -> THEN TimeSeriesSplit (NEVER K-Fold)
IF multi-department forecast -> THEN DeepAR with dynamic features
IF streaming anomalies -> THEN Kinesis Analytics + Random Cut Forest
```

## Related Decisions

- [SageMaker Training Decisions](./sagemaker-training-decisions.md) - Training configuration
- [SageMaker Deployment Decisions](./sagemaker-deployment-decisions.md) - Model deployment
- [ML Evaluation & Security](./ml-evaluation-security-decisions.md) - Metrics selection
- [AI & ML Services Overview](./ai-ml-decisions.md) - High-level service selection

---

## Quick Reference

1. **Binary classification** -> XGBoost `binary:logistic` or Linear Learner
2. **Customer segmentation** -> K-Means
3. **Item similarity (also viewed)** -> KNN
4. **User recommendations (for you)** -> Factorization Machines
5. **Anomaly detection (streaming)** -> Kinesis Data Analytics + Random Cut Forest
6. **Anomaly detection (batch)** -> SageMaker Random Cut Forest (CPU only)
7. **Image single label** -> Image Classification
8. **Image multiple objects** -> Object Detection
9. **Small image dataset** -> Object Detection + data augmentation
10. **Sentiment/entities** -> Amazon Comprehend
11. **Custom entity types** -> Comprehend Custom Entity
12. **Word embeddings** -> BlazingText Word2Vec mode
13. **Topic discovery** -> Neural Topic Model
14. **Time series forecast** -> DeepAR
15. **Voice recognition** -> Sequence-to-Sequence
16. **K-Means convergence** -> test:msd or test:ssd metric, MINIMIZE
17. **Ground Truth consolidation** -> Lambda functions (bounding box majority, segmentation smoothing)
18. **Ground Truth auto-annotation** -> Lambda + Image Classification
19. **Product success (yes/no)** -> XGBoost binary:logistic
20. **Benign/malignant (3+ classes)** -> Multiclass (NOT binary)
21. **High/low classification** -> Linear Learner (discrete metrics: F1, Precision, Recall)
