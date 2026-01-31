# Demo 01 — Deploy a Website to the Cloud in 60 Seconds

> **What the audience sees:** You type one command, and a website appears live on the internet for anyone in the world to visit.

---

## Watch Me Do It (Live Demo Script)

```bash
# This is everything you type during the demo:

./deploy.sh tes-demo-2026

# That's it. Your website is now live at:
# http://tes-demo-2026.s3-website-us-east-1.amazonaws.com
```

**Total time:** Under 60 seconds.

---

## What Just Happened? (Plain English)

When you hear "the cloud", it just means **someone else's computer** — a very powerful one owned by Amazon (AWS), Microsoft (Azure), or Google (GCP).

Here's what that one command did:

1. **Created a storage space** on Amazon's servers (called an "S3 bucket")
2. **Told Amazon** "this storage space is a website, show it to anyone who visits"
3. **Uploaded your files** (the HTML, CSS, images) to that storage space
4. **Gave you a URL** — a web address anyone on Earth can visit

Your website is now running on the same infrastructure that powers Netflix, Airbnb, and NASA. That's cloud computing.

### Why Does This Matter?

| Traditional Way | Cloud Way |
|----------------|-----------|
| Buy a physical server ($500-2000) | Pay only for what you use (~$0.50/month) |
| Set it up yourself (hours/days) | One command (60 seconds) |
| Only works if your server is on | Available 24/7, 99.99% uptime |
| Limited to one location | Available globally, loads fast everywhere |
| You handle security, updates, backups | Amazon handles it for you |

---

## Try It Yourself (Step-by-Step)

### What You Need First

1. **A computer** (Windows, Mac, or Linux)
2. **AWS account** — Create one free at [aws.amazon.com](https://aws.amazon.com/free/)
   - AWS gives you 12 months of free services
   - You need a credit card to sign up, but you won't be charged for this demo
3. **AWS CLI** — A tool that lets you talk to Amazon's cloud from your terminal

### Install AWS CLI

**Windows:**
Download and run the installer from [aws.amazon.com/cli](https://aws.amazon.com/cli/)

**Mac:**
```bash
brew install awscli
```

**Linux:**
```bash
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

### Connect to Your AWS Account

```bash
aws configure
# It will ask you 4 things:
# AWS Access Key ID: (get this from your AWS account → Security Credentials)
# AWS Secret Access Key: (same place)
# Default region: us-east-1
# Default output format: json
```

### Deploy Your Website

```bash
# 1. Download this project
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/01-deploy-to-cloud

# 2. Make the script executable
chmod +x deploy.sh

# 3. Deploy! (pick a unique name — like your-name-website)
./deploy.sh your-name-website

# 4. Open the URL it gives you in your browser 🎉
```

### Customize Your Website

Open `website/index.html` in any text editor and change:
- The heading text (line with `<h1>`)
- The subtitle text
- The colors (in the `<style>` section)
- The button link

Then redeploy:
```bash
./deploy.sh your-name-website
```

Your changes are live in seconds.

### Clean Up (Remove Your Website)

```bash
./cleanup.sh your-name-website
```

---

## Career Connection

This demo shows a core **Cloud Engineering** skill. Here's what it connects to:

| Role | Average Salary | What They Do |
|------|---------------|--------------|
| **Cloud Engineer** | $110,000 - $160,000/year | Build and manage cloud infrastructure |
| **Solutions Architect** | $130,000 - $180,000/year | Design cloud systems for businesses |
| **DevOps Engineer** | $120,000 - $170,000/year | Automate deployments like this one |

### Skills You Just Saw

- **AWS S3** — Amazon's storage service (used by millions of websites)
- **Static website hosting** — Serving HTML/CSS/JS files from the cloud
- **AWS CLI** — Controlling cloud resources from the command line
- **Infrastructure automation** — Using scripts instead of clicking buttons

### Want to Go Deeper?

These certifications validate the skills shown in this demo:
- **AWS Cloud Practitioner** (beginner) — $100 exam, 6-8 weeks of study
- **AWS Solutions Architect Associate** — $150 exam, 2-3 months of study

---

## Files in This Project

```
01-deploy-to-cloud/
├── website/
│   └── index.html     # The website (HTML + CSS + animations)
├── deploy.sh          # One-command deployment script
├── cleanup.sh         # Remove everything when done
└── README.md          # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
