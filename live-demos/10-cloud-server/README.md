# Demo 10 — Spin Up a Cloud Server in 30 Seconds

> **What the audience sees:** A dramatic terminal sequence showing a virtual server being created from nothing — network configuration, firewall rules, server launch, SSH connection, and a live website deployment. The server appears in Amazon's data center and serves a website accessible from anywhere in the world.

---

## Watch Me Do It (Live Demo Script)

```bash
# Run the simulation (no cloud account needed)
python simulate.py
```

The script runs through 6 phases with animated output:

1. **Choose server type** — Shows available instance types and costs
2. **Set up networking** — Creates VPC, subnet, and firewall rules
3. **Launch the server** — Animated boot sequence with progress bars
4. **Connect via SSH** — Simulates logging into the remote server
5. **Deploy a website** — Installs Nginx and serves a web page
6. **Clean up** — Terminates the server to stop charges

**During the demo, point out:**
- "This server lives in Amazon's data center in Virginia — we just created it from our laptop"
- "See the public IP? Anyone in the world could visit that URL right now"
- "The t3.micro costs about $8.50/month — less than a Netflix subscription"
- "We terminated the server at the end — Cloud Engineers always clean up to avoid surprise bills"
- "Companies pay $110K-$160K/year for people who do this professionally"

---

## What Just Happened? (Plain English)

### What is "The Cloud"?

When people say "the cloud," they mean **someone else's computer**. Specifically:

| Cloud Provider | What They Are | Think of It Like |
|---------------|--------------|-----------------|
| **AWS (Amazon)** | Amazon's massive data centers | Renting an apartment instead of buying a house |
| **Azure (Microsoft)** | Microsoft's cloud platform | Same idea, different landlord |
| **GCP (Google)** | Google's cloud infrastructure | Same idea, Google's the landlord |

Instead of buying a $2,000 physical server, you rent a virtual one for $8.50/month. Turn it on when you need it, turn it off when you don't.

### The Server We Created

| Component | What It Is | Real-World Analogy |
|-----------|-----------|-------------------|
| **VPC** | Virtual Private Cloud — your own private network | Your own gated community |
| **Subnet** | A section of your network | A specific street in the community |
| **Security Group** | Firewall rules (who can access what) | The guard at the gate |
| **EC2 Instance** | The virtual server itself | An apartment in the building |
| **Public IP** | The server's internet address | Your mailing address |
| **SSH** | Secure Shell — remote login | Using a key to enter your apartment |
| **Nginx** | Web server software | A receptionist that serves web pages |

### How Much Does Cloud Cost?

| Instance Type | CPU | RAM | Monthly Cost | Good For |
|--------------|-----|-----|-------------|----------|
| t3.micro | 2 vCPU | 1 GB | ~$8.50 | Learning, small apps |
| t3.small | 2 vCPU | 2 GB | ~$17 | Small websites |
| t3.medium | 2 vCPU | 4 GB | ~$34 | Medium apps |
| m5.large | 2 vCPU | 8 GB | ~$70 | Production workloads |
| m5.xlarge | 4 vCPU | 16 GB | ~$140 | Databases, heavy apps |

**Important:** AWS has a **Free Tier** — you can run a t2.micro instance for **750 hours/month FREE** for your first 12 months!

---

## Try It Yourself (Step-by-Step)

### Option 1: Run the Simulation (No Cloud Account)

```bash
# Clone the project
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/10-cloud-server

# Run the simulation
python simulate.py
```

No cloud account, no costs, no risk. The simulation shows exactly what happens when you launch a real server.

### Option 2: Launch a Real Server on AWS

**Prerequisites:**
1. An AWS account (free to create: [aws.amazon.com](https://aws.amazon.com))
2. AWS CLI installed and configured
3. Terraform installed ([terraform.io](https://www.terraform.io/downloads))

```bash
# Navigate to the Terraform directory
cd terraform

# Step 1: Initialize Terraform (downloads AWS provider)
terraform init

# Step 2: Preview what will be created
terraform plan

# Step 3: Create the server (type "yes" when prompted)
terraform apply

# Step 4: Visit your website!
# Terraform will output the URL — open it in your browser

# Step 5: IMPORTANT — Destroy when done (stop charges!)
terraform destroy
```

### What to Notice

1. **terraform plan** shows you EXACTLY what will be created before anything happens — no surprises
2. **terraform apply** creates everything in about 2 minutes — VPC, firewall, server, web page
3. **The output** gives you the public IP — anyone in the world can visit your website
4. **terraform destroy** removes EVERYTHING — no resources left, no charges

---

## Career Connection

Cloud computing is the **fastest-growing sector in tech**. Every company is moving to the cloud, and they need people who know how to manage it.

### The Cloud Market

| Statistic | Number |
|-----------|--------|
| **Global cloud market size (2024)** | $679 billion |
| **Expected by 2028** | $1.2 trillion |
| **AWS market share** | ~31% |
| **Azure market share** | ~25% |
| **GCP market share** | ~11% |
| **Cloud job growth rate** | 20%+ per year |

### Cloud Career Paths

| Role | Average Salary | What They Do |
|------|---------------|-------------|
| **Cloud Engineer** | $110K - $160K | Build and manage cloud infrastructure |
| **Cloud Architect** | $140K - $200K | Design cloud systems for enterprises |
| **DevOps Engineer** | $120K - $170K | Automate cloud deployments |
| **SRE** | $135K - $190K | Keep cloud systems running 24/7 |
| **Cloud Security** | $120K - $175K | Protect cloud resources from threats |

### Top Cloud Certifications

| Certification | Provider | Entry Level |
|--------------|----------|-------------|
| **AWS Cloud Practitioner** | Amazon | Yes — great first cert |
| **AWS Solutions Architect** | Amazon | Intermediate |
| **Azure Fundamentals (AZ-900)** | Microsoft | Yes — great first cert |
| **Google Cloud Digital Leader** | Google | Yes — great first cert |
| **Terraform Associate** | HashiCorp | Intermediate |

### Skills Demonstrated in This Demo

| Skill | Where You See It |
|-------|-----------------|
| **Cloud Computing** | Creating virtual infrastructure on demand |
| **Networking** | VPCs, subnets, security groups, IP addresses |
| **Infrastructure as Code** | Terraform configuration files |
| **Linux Administration** | SSH, package installation, service management |
| **Security** | Firewall rules, access control |
| **Cost Management** | Understanding pricing, terminating unused resources |

---

## Files in This Project

```
10-cloud-server/
├── simulate.py              # Cloud server simulation (no account needed)
├── terraform/
│   └── main.tf              # Real AWS infrastructure config
│                             # Creates: VPC, Security Group, EC2, Web Server
└── README.md                # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
