#!/bin/bash
# =============================================================================
# Deploy to AWS S3 — One Command Cloud Deployment
# Technology Excellence Services — Seminar Live Demo
#
# Usage:
#   ./deploy.sh my-unique-website-name
#
# What it does:
#   1. Creates an S3 bucket
#   2. Configures it as a public website
#   3. Uploads your files
#   4. Gives you a live URL
# =============================================================================

set -e

# Colors for pretty output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color
BOLD='\033[1m'

# Check if bucket name provided
if [ -z "$1" ]; then
    echo -e "${RED}Usage: ./deploy.sh <your-unique-website-name>${NC}"
    echo -e "Example: ./deploy.sh my-first-cloud-site"
    exit 1
fi

BUCKET_NAME="$1"
REGION="us-east-1"

echo ""
echo -e "${BLUE}${BOLD}============================================${NC}"
echo -e "${BLUE}${BOLD}  Deploying Your Website to the Cloud! ☁️${NC}"
echo -e "${BLUE}${BOLD}============================================${NC}"
echo ""

# Step 1: Create the bucket
echo -e "${YELLOW}Step 1/4:${NC} Creating cloud storage bucket..."
aws s3 mb "s3://${BUCKET_NAME}" --region "${REGION}" 2>/dev/null || true
echo -e "  ${GREEN}✓${NC} Bucket '${BUCKET_NAME}' ready"

# Step 2: Configure as website
echo -e "${YELLOW}Step 2/4:${NC} Configuring as a website..."
aws s3 website "s3://${BUCKET_NAME}" --index-document index.html
echo -e "  ${GREEN}✓${NC} Website hosting enabled"

# Step 3: Set public access
echo -e "${YELLOW}Step 3/4:${NC} Making it publicly accessible..."
aws s3api put-public-access-block \
    --bucket "${BUCKET_NAME}" \
    --public-access-block-configuration "BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=false,RestrictPublicBuckets=false" 2>/dev/null || true

aws s3api put-bucket-policy --bucket "${BUCKET_NAME}" --policy "{
    \"Version\": \"2012-10-17\",
    \"Statement\": [{
        \"Sid\": \"PublicRead\",
        \"Effect\": \"Allow\",
        \"Principal\": \"*\",
        \"Action\": \"s3:GetObject\",
        \"Resource\": \"arn:aws:s3:::${BUCKET_NAME}/*\"
    }]
}"
echo -e "  ${GREEN}✓${NC} Public access configured"

# Step 4: Upload files
echo -e "${YELLOW}Step 4/4:${NC} Uploading your website files..."
aws s3 sync ./website/ "s3://${BUCKET_NAME}/" --delete
echo -e "  ${GREEN}✓${NC} Files uploaded"

# Done!
WEBSITE_URL="http://${BUCKET_NAME}.s3-website-${REGION}.amazonaws.com"

echo ""
echo -e "${GREEN}${BOLD}============================================${NC}"
echo -e "${GREEN}${BOLD}  Your website is LIVE on the cloud! 🎉${NC}"
echo -e "${GREEN}${BOLD}============================================${NC}"
echo ""
echo -e "  ${BOLD}URL:${NC} ${BLUE}${WEBSITE_URL}${NC}"
echo ""
echo -e "  Share this link with anyone in the world."
echo -e "  It's running on Amazon Web Services (AWS)."
echo ""
echo -e "${YELLOW}To remove it later:${NC}"
echo -e "  aws s3 rb s3://${BUCKET_NAME} --force"
echo ""
