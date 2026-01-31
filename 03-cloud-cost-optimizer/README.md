# 03 - Cloud Cost Optimizer

> AI agent that analyzes AWS resources and recommends cost savings using agentic tool-calling patterns.

**Tech Stack:** Python, FastAPI, AWS SDK Patterns (boto3), Chart.js, Docker

---

## 🎯 Learning Objectives

By building this project, you will learn:

1. **Agentic AI patterns** — How AI agents use tools (functions) to gather data and make decisions
2. **AWS cost analysis** — Identify common cost waste: oversized EC2, unused EIPs, missing S3 lifecycles
3. **Data visualization** — Build interactive dashboards with Chart.js doughnut charts and summary cards
4. **Mock mode design** — Create realistic simulated AWS data for safe demos without real credentials
5. **FastAPI REST APIs** — Serve analysis results and recommendations via JSON endpoints
6. **Priority-based recommendations** — Rank cost savings by impact (high/medium/low)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│                    Browser                           │
│  ┌───────────────────────────────────────────────┐  │
│  │  Cloud Cost Dashboard                          │  │
│  │  • Total spend summary card                    │  │
│  │  • Potential savings card                      │  │
│  │  • Cost breakdown doughnut chart (Chart.js)    │  │
│  │  • Recommendation cards with priority badges   │  │
│  └──────────────────┬────────────────────────────┘  │
└─────────────────────┼───────────────────────────────┘
                      │ GET /api/analyze
┌─────────────────────▼───────────────────────────────┐
│              FastAPI Backend                          │
│                                                       │
│  ┌─────────────────────────────────────────────────┐ │
│  │          AI Cost Analysis Agent                   │ │
│  │                                                   │ │
│  │  Tools:                                           │ │
│  │  ├── analyze_ec2()  → Rightsizing checks         │ │
│  │  ├── analyze_rds()  → Multi-AZ / over-provisioned│ │
│  │  ├── analyze_s3()   → Lifecycle policy missing   │ │
│  │  └── analyze_eip()  → Unused Elastic IPs         │ │
│  │                                                   │ │
│  │  Reasoning:                                       │ │
│  │  "EC2 i-abc has 5% avg CPU → recommend t3.small" │ │
│  │  "EIP not attached → release to save $3.60/mo"   │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  Data source: Mock AWS data (MOCK_MODE=true)         │
│  OR real boto3 calls (with AWS credentials)           │
└───────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Option 1: Docker with Demo Data (Recommended)

```bash
docker-compose up --build
# Open http://localhost:8002
```

Runs with `MOCK_MODE=true` — no AWS credentials needed. Simulates:
- 5 EC2 instances (some over-provisioned)
- 2 RDS databases (one over-provisioned)
- 3 S3 buckets (some missing lifecycle policies)
- 2 Elastic IPs (one unused)

### Option 2: Run Locally

```bash
python -m venv venv
source venv/bin/activate

pip install -r app/requirements.txt
python app/main.py
# Open http://localhost:8002
```

### Option 3: With Real AWS Data

```bash
# Configure AWS credentials
aws configure

# Set mock mode to false
echo "MOCK_MODE=false" > .env
echo "AWS_REGION=us-east-1" >> .env

docker-compose up --build
```

## 📊 What the Agent Analyzes

| Resource | Check | Example Saving |
|----------|-------|---------------|
| **EC2** | CPU utilization < 20% → recommend smaller instance | $50-200/mo per instance |
| **RDS** | Over-provisioned or dev using Multi-AZ | $100-500/mo |
| **S3** | Missing lifecycle policies on large buckets | $20-100/mo |
| **EIP** | Unattached Elastic IPs (charged when idle) | $3.60/mo each |

## 🤖 How the Agentic Pattern Works

This project demonstrates the **tool-calling** pattern used in modern AI agents:

```
Agent Loop:
  1. OBSERVE  → Gather data from AWS resources (EC2, RDS, S3, EIPs)
  2. REASON   → Compare metrics against thresholds
  3. RECOMMEND → Generate prioritized savings recommendations
  4. REPORT   → Present findings with visualizations
```

Unlike simple LLM chat, an agent:
- **Has tools** it can call to gather real-time data
- **Makes decisions** based on data (not just text patterns)
- **Takes structured action** (produces recommendations with dollar amounts)

This is the same pattern used by AWS Trusted Advisor, Spot.io, and CloudHealth.

## 📁 Project Structure

```
03-cloud-cost-optimizer/
├── app/
│   ├── main.py              # FastAPI with mock AWS data + analysis engine
│   ├── requirements.txt     # Python dependencies
│   └── templates/
│       └── index.html       # Dashboard with Chart.js + recommendation cards
├── Dockerfile               # Python 3.11 container
├── docker-compose.yml       # One-command setup (MOCK_MODE=true)
├── .env.example             # Environment variable template
└── README.md                # This file
```

## 🔧 Key Skills Demonstrated

| Skill | How It's Used |
|-------|---------------|
| **Agentic AI** | Tool-calling pattern with observe → reason → recommend |
| **AWS Cost Optimization** | EC2 rightsizing, RDS review, S3 lifecycle, EIP cleanup |
| **Chart.js** | Interactive doughnut chart for cost breakdown |
| **FastAPI** | REST API serving analysis results |
| **Mock Mode** | Realistic simulated AWS data for safe demos |
| **Docker** | Containerized on port 8002 |
| **Priority System** | High/medium/low recommendations with savings estimates |

## 🧪 Self-Reflection & Extension Ideas

After completing this project, ask yourself:

- [ ] Can I explain the difference between a chatbot and an AI agent?
- [ ] What are the top 5 AWS cost optimization strategies?
- [ ] How would I add real boto3 calls to replace mock data?
- [ ] Could I add Lambda function analysis (identifying unused functions)?
- [ ] How would I schedule this to run weekly and email a report?

### Stretch Goals

1. **Real AWS integration** — Replace mock data with boto3 calls using IAM roles
2. **Multi-account** — Analyze costs across multiple AWS accounts
3. **Reserved Instance advisor** — Compare on-demand vs. RI vs. Savings Plans
4. **Lambda analysis** — Identify unused or over-provisioned Lambda functions
5. **Weekly reports** — Schedule analysis and email PDF reports
6. **Historical tracking** — Store analyses and show cost trends over time
7. **Slack integration** — Post recommendations to a Slack channel

## 📚 Related Concepts

- [AWS Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html)
- [boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [AI Agents (LangChain)](https://python.langchain.com/docs/concepts/agents/)
- [Chart.js Documentation](https://www.chartjs.org/docs/latest/)

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
