#!/bin/bash
# =============================================================================
# Cleanup — Remove your cloud website
# Run this after the demo to avoid any charges
# =============================================================================

set -e

if [ -z "$1" ]; then
    echo "Usage: ./cleanup.sh <your-bucket-name>"
    exit 1
fi

BUCKET_NAME="$1"

echo "Removing website: ${BUCKET_NAME}..."
aws s3 rb "s3://${BUCKET_NAME}" --force
echo "✓ Done! Cloud resources cleaned up."
