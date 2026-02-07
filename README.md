<h1 align="center">AWS Architecture Decisions</h1>

<p align="center">
  <strong>The decision framework AWS doesn't give you.</strong>
</p>

<p align="center">
  <a href="./aws-architecture-decisions"><img src="https://img.shields.io/badge/Decision%20Trees-18-blue?style=for-the-badge" alt="Decision Trees"></a>
  <a href="."><img src="https://img.shields.io/badge/Reference%20Architectures-16-green?style=for-the-badge" alt="Projects"></a>
  <a href="./aws-architecture-decisions"><img src="https://img.shields.io/badge/Elimination%20Rules-500%2B-purple?style=for-the-badge" alt="Rules"></a>
  <a href="https://aws.amazon.com"><img src="https://img.shields.io/badge/AWS-Certified-FF9900?style=for-the-badge&logo=amazon-aws" alt="AWS"></a>
</p>

<p align="center">
  <a href="./aws-architecture-decisions/README.md"><strong>Explore the Decision Library »</strong></a>
</p>

---

## The Problem

You're designing an AWS architecture. You need to choose between:

- **SQS vs SNS vs Kinesis vs EventBridge** for messaging
- **Lambda vs Fargate vs EC2** for compute
- **DynamoDB vs RDS vs Aurora** for database
- **S3 vs EFS vs EBS vs FSx** for storage

AWS documentation tells you *what* each service does. It never tells you **when to choose one over another**.

## The Solution

**18 decision trees** that give you the exact logic AWS Solutions Architects use:

```
Requirement: "Real-time streaming with ordering"
├── Need replay capability?
│   ├── Yes → Kinesis Data Streams
│   └── No → Is throughput > 3000 msg/sec?
│       ├── Yes → Kinesis Data Streams
│       └── No → SQS FIFO
```

Plus **500+ elimination rules** like:

| When you see... | Eliminate | Choose |
|-----------------|-----------|--------|
| "Multiple EC2 need shared access" | EBS | EFS or S3 |
| "Exactly-once processing" | Standard SQS | FIFO SQS |
| "Execution > 15 minutes" | Lambda | Fargate |
| "Windows file shares + Active Directory" | EFS | FSx for Windows |
| "Pod-level AWS permissions in EKS" | Node IAM role | IRSA |

---

<h2 align="center">What's Inside</h2>

<table>
<tr>
<td width="50%" valign="top">

### Decision Trees (18)

**Core Infrastructure**
- [Storage](./aws-architecture-decisions/diagrams/storage-decisions.md) - S3 vs EFS vs EBS vs FSx
- [Compute](./aws-architecture-decisions/diagrams/compute-decisions.md) - Lambda vs Fargate vs EC2
- [Database](./aws-architecture-decisions/diagrams/database-decisions.md) - DynamoDB vs RDS vs Aurora
- [Messaging](./aws-architecture-decisions/diagrams/messaging-decisions.md) - SQS vs SNS vs Kinesis
- [Containers](./aws-architecture-decisions/diagrams/containers-decisions.md) - ECS vs EKS vs Fargate
- [Caching](./aws-architecture-decisions/diagrams/caching-decisions.md) - DAX vs ElastiCache
- [Networking](./aws-architecture-decisions/diagrams/networking-decisions.md) - ALB vs NLB vs CloudFront
- [Security](./aws-architecture-decisions/diagrams/security-decisions.md) - IAM, encryption, WAF
- [Scaling](./aws-architecture-decisions/diagrams/scaling-decisions.md) - Auto Scaling strategies
- [Analytics](./aws-architecture-decisions/diagrams/analytics-decisions.md) - Athena vs Redshift vs EMR
- [Migration](./aws-architecture-decisions/diagrams/migration-decisions.md) - DMS, hybrid patterns
- [High Availability](./aws-architecture-decisions/diagrams/high-availability-decisions.md) - DR patterns

**ML/AI Deep Dive**
- [AI/ML Services](./aws-architecture-decisions/diagrams/ai-ml-decisions.md) - Bedrock vs SageMaker
- [ML Algorithms](./aws-architecture-decisions/diagrams/ml-algorithms-decisions.md) - 15+ algorithms
- [SageMaker Training](./aws-architecture-decisions/diagrams/sagemaker-training-decisions.md) - HPO, Warm Pools
- [SageMaker Deployment](./aws-architecture-decisions/diagrams/sagemaker-deployment-decisions.md) - A/B, Multi-model
- [ML Data Engineering](./aws-architecture-decisions/diagrams/ml-data-engineering-decisions.md) - Feature Store
- [ML Security](./aws-architecture-decisions/diagrams/ml-evaluation-security-decisions.md) - VPC, encryption

</td>
<td width="50%" valign="top">

### Reference Architectures (16)

**Serverless & Event-Driven**
- [serverless-api](./serverless-api) - Lambda + Step Functions
- [banking-transactions](./banking-transactions) - SQS Auto Scaling
- [fleet-tracking](./fleet-tracking) - Kinesis streaming
- [messaging-platform](./messaging-platform) - Pinpoint SMS

**AI/ML & GenAI**
- [document-processing](./document-processing) - Textract + Bedrock
- [genai-knowledge-assistant](./genai-knowledge-assistant) - RAG + Bedrock
- [call-center-analytics](./call-center-analytics) - Comprehend NLP
- [conversational-ai](./conversational-ai) - Lex chatbot
- [emr-fraud-detection](./emr-fraud-detection) - Spark MLlib
- [ml-canary-deployment](./ml-canary-deployment) - SageMaker A/B
- [social-media-dashboard](./social-media-dashboard) - Sentiment analysis

**Data & Analytics**
- [data-lake-analytics](./data-lake-analytics) - Glue + Athena
- [healthcare-imaging-lake](./healthcare-imaging-lake) - HIPAA compliant
- [secure-ml-transformation](./secure-ml-transformation) - VPC isolated

**Enterprise & Hybrid**
- [multi-tenant-saas](./multi-tenant-saas) - Cognito + WAF
- [hybrid-enterprise-app](./hybrid-enterprise-app) - Elastic Beanstalk

</td>
</tr>
</table>

---

## Why Star This Repo?

| What You Get | vs. AWS Docs | vs. Tutorials |
|--------------|--------------|---------------|
| **Decision logic** - *why* to choose a service | Just describes services | "Use X" without alternatives |
| **Elimination rules** - what to rule out first | Buried in FAQs | Never mentioned |
| **Trade-off matrices** - cost vs performance vs ops | Scattered across pages | Ignored |
| **Dual IaC** - Terraform + CloudFormation | Pick one | Often neither |
| **Cost estimates** - monthly projections | Pricing calculator only | Rarely discussed |
| **Production patterns** - DLQs, idempotency, observability | Reference only | Happy path only |

---

## Quick Start

```bash
# Get the decision framework
git clone https://github.com/TheodorosMess/aws-examples.git

# Read a decision tree
cat aws-examples/aws-architecture-decisions/diagrams/compute-decisions.md

# Deploy a reference architecture
cd aws-examples/serverless-api/terraform
terraform init && terraform apply
```

---

## Perfect For

- **Production Architecture** - Real decision patterns, not toy examples
- **Team Standards** - Shareable decision framework
- **Learning AWS** - Understand *why*, not just *how*

---

## Author

<a href="https://www.linkedin.com/in/messinis/">
  <img src="https://images.credly.com/size/110x110/images/0e284c3f-5164-4b21-8660-0d84737941bc/image.png" alt="AWS Certified" align="left" style="margin-right: 15px;">
</a>

**Theodoros Messinis**
AWS Certified Solutions Architect

[LinkedIn](https://www.linkedin.com/in/messinis/) · [AWS Certifications](https://www.credly.com/users/theodoros-messinis/badges)

<br clear="left">

---

## Contributing

Decision trees follow a [standard template](./aws-architecture-decisions/diagrams/TEMPLATE.md). PRs welcome for new decision trees or reference architectures.

---

<p align="center">
  <strong>If this saves you time choosing AWS services, give it a ⭐</strong>
</p>

<p align="center">
  <sub>Not affiliated with Amazon Web Services. Personal interpretations of AWS best practices.</sub>
</p>
