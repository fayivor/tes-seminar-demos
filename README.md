# TES Seminar Demo Projects

**Technology Excellence Services** — Cloud, DevOps & GenAI Career Seminar

> Complete seminar toolkit: 10 beginner-friendly live demos for the seminar stage + 6 hands-on projects for learners who want to go deeper. All with comprehensive documentation, Docker support, and career connections.

---

## Live Seminar Demos (Beginner-Friendly)

These are the **10 demos performed live during the seminar**. No prior IT experience needed to follow along.

| # | Demo | Category | What the Audience Sees |
|---|------|----------|----------------------|
| 01 | [Deploy to the Cloud in 60 Seconds](./live-demos/01-deploy-to-cloud/) | Cloud | One command → website is live on the internet |
| 02 | [Automate Everything with CI/CD](./live-demos/02-cicd-automation/) | DevOps | Push code → website auto-updates (no manual work) |
| 03 | [Dockerize Any App in 5 Minutes](./live-demos/03-dockerize-app/) | DevOps | Wrap app in container → runs anywhere in the world |
| 04 | [Build Your Own AI Chatbot](./live-demos/04-ai-chatbot/) | GenAI | Type a question, AI responds in real time |
| 05 | [Professional Portfolio in 3 Minutes](./live-demos/05-portfolio-generator/) | Cloud | Answer 5 questions → get a beautiful portfolio site |
| 06 | [Automate Boring Tasks with Python](./live-demos/06-python-automation/) | Automation | 5 tedious tasks done in under 5 seconds |
| 07 | [Monitor a Live App Like Netflix](./live-demos/07-live-monitoring/) | DevOps | Real-time dashboard with live charts and health data |
| 08 | [Git — Never Lose Your Work Again](./live-demos/08-git-time-travel/) | DevOps | Code gets "destroyed" then recovered with one command |
| 09 | [AI Generates a Professional Resume](./live-demos/09-ai-resume-generator/) | GenAI | Enter basic details → get a polished ATS-friendly resume |
| 10 | [Spin Up a Cloud Server in 30 Seconds](./live-demos/10-cloud-server/) | Cloud | Watch a virtual server appear in Amazon's data center |

Each demo includes: **Watch Me Do It** script, **What Just Happened?** explainer, **Try It Yourself** steps, and **Career Connection** (what job it leads to and what it pays).

---

## Deep-Dive Projects (Intermediate)

### GenAI & AI Engineering

| # | Project | What You'll Build | Key Skills | Port |
|---|---------|-------------------|------------|------|
| 01 | [AI Career Advisor](./01-ai-career-advisor/) | GenAI chatbot with personalized career guidance | LLM APIs, Prompt Engineering, FastAPI, Terraform, ECS | 8000 |
| 02 | [Smart Resume Analyzer](./02-smart-resume-analyzer/) | AI-powered resume scoring and improvement engine | Structured LLM Output, JSON Parsing, SVG Visualization | 8001 |
| 03 | [Cloud Cost Optimizer](./03-cloud-cost-optimizer/) | AI agent that analyzes AWS resources for savings | Agentic AI, Tool-Calling, AWS SDK Patterns, Chart.js | 8002 |

### Cloud & DevOps Engineering

| # | Project | What You'll Build | Key Skills | Port |
|---|---------|-------------------|------------|------|
| 04 | [DevOps AI Dashboard](./04-devops-ai-dashboard/) | Real-time monitoring with AI anomaly detection | Flask, Chart.js, Z-Score Statistics, Kubernetes | 8003 |
| 05 | [Terraform 3-Tier AWS](./05-terraform-3tier-aws/) | Production-grade 3-tier architecture on AWS | Terraform, VPC, ALB, ASG, RDS, Security Groups | 8080 |
| 06 | [K8s Microservices CI/CD](./06-k8s-microservices-cicd/) | Full microservices with automated pipeline | Kubernetes, Docker, GitHub Actions, API Gateway | 5000 |

---

## Quick Start

Every project follows the same pattern — one command to run:

```bash
# Clone the repo
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos

# Pick a project
cd 01-ai-career-advisor

# Run with Docker (all projects support this)
docker-compose up --build

# Open in browser (port varies by project — see table above)
```

### Run Everything at Once

```bash
# Start all 6 projects simultaneously
for dir in 01-* 02-* 03-* 04-* 05-* 06-*; do
  (cd "$dir" && docker-compose up -d --build)
done
```

---

## What You'll Learn

Each project targets skills that employers are actively hiring for:

### AI Engineering Skills
- **LLM API Integration** — Connecting to OpenAI/Claude APIs
- **Prompt Engineering** — Designing system prompts for consistent output
- **Structured Output** — Forcing LLMs to return valid JSON
- **Agentic AI** — Tool-calling patterns (observe → reason → act)
- **Fallback Patterns** — Graceful degradation without API keys

### Cloud Engineering Skills
- **AWS VPC Networking** — Subnets, route tables, NAT, IGW
- **Load Balancing** — ALB with target groups and health checks
- **Auto Scaling** — CPU-based scaling policies
- **RDS** — Managed PostgreSQL with encryption and backups
- **ECS Fargate** — Serverless container deployment
- **Cost Optimization** — Rightsizing, lifecycle policies, unused resource cleanup

### DevOps Skills
- **Docker** — Containerization with multi-service architectures
- **Kubernetes** — Deployments, Services, Namespaces, Ingress, health probes
- **CI/CD** — GitHub Actions with lint → test → build → deploy pipelines
- **Terraform IaC** — Infrastructure as Code with variables, outputs, and state
- **Monitoring** — Real-time metrics collection and visualization
- **Microservices** — API Gateway pattern with service discovery

---

## Prerequisites

| Tool | Version | Used By |
|------|---------|---------|
| Docker & Docker Compose | Latest | All projects |
| Python | 3.11+ | All projects |
| AWS CLI | v2 | Projects 03, 05 (optional) |
| Terraform | 1.5+ | Projects 01, 05 |
| kubectl | Latest | Projects 04, 06 |
| Minikube or Kind | Latest | Project 06 (optional) |
| OpenAI API Key | - | Projects 01, 02 (optional — demo mode works without it) |

---

## Project Difficulty Map

```
        AI/ML ──────────────────────────────►
        │
        │   01-Career     02-Resume     03-Cost
        │   Advisor       Analyzer      Optimizer
        │   (Beginner)    (Beginner)    (Intermediate)
        │
Cloud   │                               04-DevOps
& DevOps│                               Dashboard
        │                               (Intermediate)
        │
        │   05-Terraform                06-K8s
        │   3-Tier AWS                  Microservices
        │   (Intermediate)              (Advanced)
        │
        ▼
```

### Recommended Learning Path

1. **Start with 01** — Learn LLM integration fundamentals
2. **Then 02** — Master structured AI output
3. **Then 05** — Learn cloud infrastructure with Terraform
4. **Then 03** — Combine AI + Cloud (agentic cost analysis)
5. **Then 04** — Add monitoring and anomaly detection
6. **Finish with 06** — Full DevOps with K8s and CI/CD

---

## About TES

**Technology Excellence Services** trains professionals for high-paying Cloud, DevOps & AI careers globally. Our graduates work at Amazon, Microsoft, Google, Deloitte, and top companies worldwide.

- Website: [elevatehub.guru](https://elevatehub.guru)
- Seminar: [elevatehub.guru/seminar](https://elevatehub.guru/seminar)
- LinkedIn: [Dr. Fredrick Ayivor](https://www.linkedin.com/in/dr-fredrick-ayivor-ph-d-4347a491/)

---

## License

MIT License — feel free to learn from and build upon these projects.
