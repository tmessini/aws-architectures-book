#!/bin/bash
# Social Media Dashboard - Deployment Script
# Deploys infrastructure using Terraform

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
TERRAFORM_DIR="${PROJECT_ROOT}/terraform"

# Default values
ENVIRONMENT="${ENVIRONMENT:-dev}"
AUTO_APPROVE="${AUTO_APPROVE:-false}"

echo "=== Social Media Dashboard Deployment ==="
echo "Environment: ${ENVIRONMENT}"
echo "Terraform directory: ${TERRAFORM_DIR}"

# Build Lambda package first
echo ""
echo "Building Lambda package..."
"${SCRIPT_DIR}/build.sh"

# Navigate to Terraform directory
cd "${TERRAFORM_DIR}"

# Initialize Terraform
echo ""
echo "Initializing Terraform..."
terraform init -upgrade

# Validate configuration
echo ""
echo "Validating Terraform configuration..."
terraform validate

# Plan deployment
echo ""
echo "Planning deployment..."
terraform plan \
    -var="environment=${ENVIRONMENT}" \
    -var-file="terraform.tfvars" \
    -out=tfplan

# Apply if auto-approve or user confirms
if [ "${AUTO_APPROVE}" = "true" ]; then
    echo ""
    echo "Applying changes (auto-approved)..."
    terraform apply tfplan
else
    echo ""
    read -p "Apply these changes? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        terraform apply tfplan
    else
        echo "Deployment cancelled."
        rm -f tfplan
        exit 0
    fi
fi

# Clean up plan file
rm -f tfplan

# Show outputs
echo ""
echo "=== Deployment Complete ==="
echo ""
echo "Outputs:"
terraform output

echo ""
echo "Useful commands:"
echo "  - Test ingestion: curl -X POST \$(terraform output -raw api_endpoint)/ingest -d '{\"posts\":[...]}'"
echo "  - Query sentiment: curl \$(terraform output -raw api_endpoint)/query?type=summary"
echo "  - View Firehose: aws firehose describe-delivery-stream --delivery-stream-name \$(terraform output -raw firehose_stream_name)"
