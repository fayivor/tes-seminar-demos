"""Cloud Cost Optimizer - AI agent that analyzes AWS resources and suggests savings."""

import os
import random
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader

load_dotenv()

app = FastAPI(title="Cloud Cost Optimizer", version="1.0.0")
TEMPLATES_DIR = Path(__file__).parent / "templates"
jinja_env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))

MOCK_MODE = os.getenv("MOCK_MODE", "true").lower() == "true"


def get_mock_data():
    """Simulated AWS resource data for demo mode."""
    return {
        "ec2_instances": [
            {"id": "i-0a1b2c3d4e", "type": "m5.xlarge", "name": "web-server-1", "state": "running", "monthly_cost": 140.16, "avg_cpu": 12},
            {"id": "i-0f5e6d7c8b", "type": "m5.2xlarge", "name": "api-server-1", "state": "running", "monthly_cost": 280.32, "avg_cpu": 8},
            {"id": "i-0x9y8z7w6v", "type": "t3.large", "name": "dev-staging", "state": "running", "monthly_cost": 60.74, "avg_cpu": 3},
            {"id": "i-0p1q2r3s4t", "type": "c5.xlarge", "name": "batch-processor", "state": "stopped", "monthly_cost": 0, "avg_cpu": 0},
            {"id": "i-0k5l6m7n8o", "type": "r5.xlarge", "name": "analytics-db", "state": "running", "monthly_cost": 182.50, "avg_cpu": 22},
        ],
        "rds_instances": [
            {"id": "db-prod-main", "engine": "PostgreSQL", "type": "db.r5.large", "multi_az": True, "monthly_cost": 350.40, "avg_connections": 15},
            {"id": "db-staging", "engine": "MySQL", "type": "db.m5.large", "multi_az": True, "monthly_cost": 280.00, "avg_connections": 2},
        ],
        "s3_buckets": [
            {"name": "app-logs-2024", "size_gb": 450, "monthly_cost": 10.35, "access_frequency": "rare"},
            {"name": "prod-assets", "size_gb": 25, "monthly_cost": 0.58, "access_frequency": "frequent"},
            {"name": "old-backups", "size_gb": 1200, "monthly_cost": 27.60, "access_frequency": "never"},
        ],
        "unused_eips": [
            {"ip": "52.14.123.45", "monthly_cost": 3.60},
            {"ip": "52.14.123.89", "monthly_cost": 3.60},
        ],
    }


def generate_recommendations(data):
    """Generate cost optimization recommendations from resource data."""
    recs = []
    total_cost = 0
    total_savings = 0

    # EC2 analysis
    for inst in data["ec2_instances"]:
        total_cost += inst["monthly_cost"]
        if inst["state"] == "running" and inst["avg_cpu"] < 10:
            saving = inst["monthly_cost"] * 0.5
            total_savings += saving
            recs.append({
                "priority": "High",
                "category": "EC2",
                "resource": f"{inst['name']} ({inst['id']})",
                "current_cost": f"${inst['monthly_cost']:.2f}/mo",
                "action": f"Rightsize from {inst['type']} — avg CPU is only {inst['avg_cpu']}%",
                "estimated_savings": f"${saving:.2f}/mo",
            })
        if inst["state"] == "stopped" and inst["monthly_cost"] == 0:
            recs.append({
                "priority": "Low",
                "category": "EC2",
                "resource": f"{inst['name']} ({inst['id']})",
                "current_cost": "$0 (stopped)",
                "action": "Terminate or create AMI and delete — still paying for EBS volumes",
                "estimated_savings": "$15.00/mo",
            })
            total_savings += 15

    # RDS analysis
    for db in data["rds_instances"]:
        total_cost += db["monthly_cost"]
        if db["avg_connections"] < 5 and db["multi_az"]:
            saving = db["monthly_cost"] * 0.45
            total_savings += saving
            recs.append({
                "priority": "High",
                "category": "RDS",
                "resource": db["id"],
                "current_cost": f"${db['monthly_cost']:.2f}/mo",
                "action": f"Disable Multi-AZ for non-prod — only {db['avg_connections']} avg connections",
                "estimated_savings": f"${saving:.2f}/mo",
            })

    # S3 analysis
    for bucket in data["s3_buckets"]:
        total_cost += bucket["monthly_cost"]
        if bucket["access_frequency"] in ("rare", "never") and bucket["size_gb"] > 100:
            saving = bucket["monthly_cost"] * 0.7
            total_savings += saving
            recs.append({
                "priority": "Medium",
                "category": "S3",
                "resource": bucket["name"],
                "current_cost": f"${bucket['monthly_cost']:.2f}/mo",
                "action": f"Move {bucket['size_gb']}GB to Glacier — access frequency: {bucket['access_frequency']}",
                "estimated_savings": f"${saving:.2f}/mo",
            })

    # Unused EIPs
    for eip in data["unused_eips"]:
        total_cost += eip["monthly_cost"]
        total_savings += eip["monthly_cost"]
        recs.append({
            "priority": "Low",
            "category": "EIP",
            "resource": eip["ip"],
            "current_cost": f"${eip['monthly_cost']:.2f}/mo",
            "action": "Release unused Elastic IP",
            "estimated_savings": f"${eip['monthly_cost']:.2f}/mo",
        })

    return {
        "total_monthly_cost": round(total_cost, 2),
        "potential_savings": round(total_savings, 2),
        "savings_percentage": round((total_savings / total_cost * 100) if total_cost > 0 else 0, 1),
        "recommendations": sorted(recs, key=lambda r: {"High": 0, "Medium": 1, "Low": 2}[r["priority"]]),
        "resource_breakdown": {
            "EC2": round(sum(i["monthly_cost"] for i in data["ec2_instances"]), 2),
            "RDS": round(sum(d["monthly_cost"] for d in data["rds_instances"]), 2),
            "S3": round(sum(b["monthly_cost"] for b in data["s3_buckets"]), 2),
            "Other": round(sum(e["monthly_cost"] for e in data["unused_eips"]), 2),
        },
    }


@app.get("/", response_class=HTMLResponse)
async def index():
    template = jinja_env.get_template("index.html")
    return template.render()


@app.post("/api/analyze-costs")
async def analyze_costs(request: Request):
    data = get_mock_data()
    result = generate_recommendations(data)
    return result


@app.get("/health")
async def health():
    return {"status": "healthy", "mock_mode": MOCK_MODE}
