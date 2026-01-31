# 05 - Terraform 3-Tier AWS Architecture

> Production-grade Infrastructure as Code: VPC, ALB, EC2 Auto Scaling, and RDS PostgreSQL on AWS.

**Tech Stack:** Terraform, AWS (VPC, ALB, EC2, RDS, NAT Gateway), Python Flask, Docker, PostgreSQL

---

## 🎯 Learning Objectives

By building this project, you will learn:

1. **VPC networking** — Design multi-tier networks with public and private subnets across AZs
2. **Security groups** — Implement least-privilege network access between tiers
3. **Load balancing** — Configure an ALB with health checks and target groups
4. **Auto Scaling** — Set up EC2 ASG with CPU-based scaling policies
5. **Managed databases** — Deploy RDS PostgreSQL with encryption, backups, and Multi-AZ
6. **Terraform best practices** — Variables, outputs, lifecycle rules, and state management

## 🏗️ Architecture

```
                        Internet
                           │
                    ┌──────▼──────┐
                    │   Internet  │
                    │   Gateway   │
                    └──────┬──────┘
                           │
            ┌──────────────┼──────────────┐
            │         Public Subnets       │
            │  ┌────────────────────────┐  │
            │  │  Application Load      │  │
            │  │  Balancer (ALB)        │  │
            │  │  Port 80 / 443        │  │
            │  └───────────┬────────────┘  │
            │              │               │
            │    ┌─────────▼──────────┐    │
            │    │   NAT Gateway      │    │
            │    └─────────┬──────────┘    │
            └──────────────┼──────────────┘
                           │
            ┌──────────────┼──────────────┐
            │       Private App Subnets    │
            │  ┌─────────┐  ┌─────────┐   │
            │  │  EC2    │  │  EC2    │   │
            │  │  (AZ-a) │  │  (AZ-b) │   │
            │  └────┬────┘  └────┬────┘   │
            │       │            │         │
            │       └─────┬──────┘         │
            └─────────────┼───────────────┘
                          │
            ┌─────────────┼───────────────┐
            │      Private Data Subnets    │
            │  ┌────────────────────────┐  │
            │  │  RDS PostgreSQL        │  │
            │  │  (Multi-AZ in prod)    │  │
            │  │  Encrypted, Backups    │  │
            │  └────────────────────────┘  │
            └─────────────────────────────┘
```

### Three Tiers Explained

| Tier | Resources | Subnet Type | Purpose |
|------|-----------|-------------|---------|
| **Web** | Application Load Balancer | Public | Accepts internet traffic, distributes to app tier |
| **App** | EC2 Auto Scaling Group | Private | Runs application code, scales with demand |
| **Data** | RDS PostgreSQL | Private | Persistent data storage, encrypted, backed up |

## 🚀 Quick Start

### Option 1: Test Locally with Docker (No AWS needed)

```bash
docker-compose up --build
# Open http://localhost:8080
```

This runs the Flask app + PostgreSQL locally so you can test the application before deploying to AWS.

### Option 2: Deploy to AWS with Terraform

```bash
# 1. Configure AWS credentials
aws configure

# 2. Set up variables
cd terraform
cp variables.tfvars.example terraform.tfvars
# Edit terraform.tfvars with your values (especially db_password!)

# 3. Initialize and deploy
terraform init
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"

# 4. Access your application
# The ALB DNS name is shown in the output
# It takes ~5 minutes for instances to become healthy

# 5. Clean up when done (avoid charges!)
terraform destroy -var-file="terraform.tfvars"
```

## 📁 Project Structure

```
05-terraform-3tier-aws/
├── terraform/
│   ├── main.tf                    # All infrastructure resources
│   ├── outputs.tf                 # Post-deployment information
│   └── variables.tfvars.example   # Example variable values
├── app/
│   ├── main.py                    # Flask application (app tier)
│   └── requirements.txt           # Python dependencies
├── Dockerfile                     # Container for local testing
├── docker-compose.yml             # Local dev with Flask + PostgreSQL
└── README.md                      # This file
```

## 🔧 Infrastructure Resources Created

| Resource | Count | Purpose |
|----------|-------|---------|
| VPC | 1 | Isolated network |
| Public Subnets | 2 | ALB, NAT Gateway |
| Private App Subnets | 2 | EC2 instances |
| Private Data Subnets | 2 | RDS database |
| Internet Gateway | 1 | Public internet access |
| NAT Gateway | 1 | Outbound for private subnets |
| ALB | 1 | Load balancing + health checks |
| Target Group | 1 | Routes traffic to EC2 |
| Launch Template | 1 | EC2 configuration |
| Auto Scaling Group | 1 | 2-4 instances, CPU-based scaling |
| RDS Instance | 1 | PostgreSQL 15, encrypted |
| Security Groups | 3 | ALB, App, Database |
| Route Tables | 2 | Public and private routing |

**Estimated AWS cost:** ~$50-80/month for dev environment (t3.micro instances + db.t3.micro RDS)

## 🔐 Security Features

- **Network isolation** — Each tier in its own subnet type (public/private)
- **Least-privilege security groups** — ALB → App → DB chain, no direct public access to app or DB
- **Encrypted storage** — RDS storage encryption enabled by default
- **NAT Gateway** — Private instances can pull updates without public IPs
- **No SSH access** — Instances managed through user data scripts (immutable infrastructure)
- **Sensitive variables** — Database passwords marked `sensitive` in Terraform

## 🧪 Self-Reflection & Extension Ideas

After completing this project, ask yourself:

- [ ] Can I draw the VPC architecture from memory with all subnets and routing?
- [ ] Why do we need a NAT Gateway if private instances can't be reached from the internet?
- [ ] What's the difference between a security group and a NACL?
- [ ] How does the ALB health check keep bad instances out of rotation?
- [ ] What happens during an Auto Scaling scale-out event?
- [ ] Why is Multi-AZ important for production databases?

### Stretch Goals

1. **Add HTTPS** — Create an ACM certificate and add an HTTPS listener to the ALB
2. **Add bastion host** — Create a bastion in public subnet for SSH debugging
3. **Add S3 + CloudFront** — Serve static assets from S3 with a CDN
4. **Remote state** — Configure S3 + DynamoDB backend for team collaboration
5. **Terraform modules** — Refactor into reusable VPC, ALB, ASG, and RDS modules
6. **Add monitoring** — CloudWatch alarms for CPU, RDS connections, and ALB 5xx errors
7. **Blue-green deployment** — Use weighted target groups for zero-downtime deploys

## 💡 Key Terraform Concepts Used

| Concept | Example in This Project |
|---------|------------------------|
| **Variables** | Parameterized region, instance types, capacity |
| **Data Sources** | Lookup latest AMI, available AZs |
| **count** | Create 2 subnets per tier |
| **cidrsubnet()** | Calculate subnet CIDRs automatically |
| **depends_on** | NAT Gateway depends on IGW |
| **lifecycle** | `create_before_destroy` for zero-downtime updates |
| **sensitive** | Hide DB password from plan output |
| **Conditional** | Multi-AZ only in prod environment |
| **base64encode** | EC2 user data script |

## 📚 Related Concepts

- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [Terraform AWS Provider Docs](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [VPC Networking Best Practices](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-best-practices.html)
- [RDS Multi-AZ Deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html)

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
