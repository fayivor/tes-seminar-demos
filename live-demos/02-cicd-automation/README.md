# Demo 02 — Automate Everything with CI/CD

> **What the audience sees:** You change one line of code, push it to GitHub, and the live website updates automatically — no manual work, no server access, nothing.

---

## Watch Me Do It (Live Demo Script)

```bash
# 1. Open the website file
code website/index.html

# 2. Find the demo-color-box and change "blue" to "red"
#    Change:  background: #3b82f6;    (blue)
#    To:      background: #ef4444;    (red)
#    Also change the text from "BLUE" to "RED"

# 3. Save the file, then push to GitHub
git add .
git commit -m "Changed color to red"
git push

# 4. Open GitHub → Actions tab → watch the pipeline run
# 5. After ~30 seconds, refresh the live website — it's red now! 🎉
```

**What just happened:** You changed code → pushed to GitHub → a robot (GitHub Actions) automatically grabbed your code, tested it, and deployed it. That's CI/CD.

---

## What Just Happened? (Plain English)

### The Old Way (Manual Deployment)
1. Developer writes code
2. Developer logs into the server
3. Developer uploads files manually
4. Developer checks if it works
5. If something breaks, developer panics at 2 AM

### The New Way (CI/CD)
1. Developer writes code
2. Developer pushes to GitHub
3. **A robot does everything else automatically** ✓

That robot is called a **CI/CD pipeline**. Here's what CI/CD stands for:

- **CI = Continuous Integration** — Every time code is pushed, it's automatically tested
- **CD = Continuous Deployment** — If tests pass, code is automatically deployed to the live site

### Why Companies Pay $120K+ for This Skill

| Problem | How CI/CD Solves It |
|---------|-------------------|
| Deployments take hours | Deployments take 30 seconds |
| Human errors during deployment | Robots don't make mistakes |
| "It works on my machine" | Tested in the same environment every time |
| Fear of deploying on Friday | Deploy anytime with confidence |
| Need 3 people to deploy | Push a button (or just push code) |

---

## Try It Yourself (Step-by-Step)

### What You Need

1. A **GitHub account** — Free at [github.com](https://github.com/signup)
2. **Git** installed on your computer — [Download Git](https://git-scm.com/downloads)

### Step 1: Create Your Own Copy

1. Go to [github.com/fayivor/tes-seminar-demos](https://github.com/fayivor/tes-seminar-demos)
2. Click **"Use this template"** or **"Fork"**
3. Name your copy something like `my-cicd-demo`

### Step 2: Enable GitHub Pages

1. In your repo, go to **Settings** → **Pages**
2. Under "Source", select **GitHub Actions**
3. Click **Save**

### Step 3: Push a Change and Watch the Magic

```bash
# Clone your repo to your computer
git clone https://github.com/YOUR-USERNAME/my-cicd-demo.git
cd my-cicd-demo/live-demos/02-cicd-automation

# Open the website file and change something
# (change the color, the text, anything!)

# Push your change
git add .
git commit -m "My first automated deployment!"
git push
```

Now go to your repo on GitHub and click the **"Actions"** tab. You'll see your pipeline running. When it finishes (about 30 seconds), your website is live at:

```
https://YOUR-USERNAME.github.io/my-cicd-demo/
```

### Step 4: Make More Changes

Every time you push code, the pipeline runs and your site updates automatically. Try changing:
- The background color of the demo box
- The heading text
- Add a new paragraph

Each push = automatic deploy. That's CI/CD.

---

## How the Pipeline Works (Line by Line)

The file `.github/workflows/deploy.yml` is the pipeline definition:

```yaml
name: Deploy Website         # Name shown in GitHub Actions tab

on:
  push:
    branches: [main]         # Only runs when code is pushed to "main"

jobs:
  deploy:
    runs-on: ubuntu-latest   # Runs on a fresh Linux computer (free)

    steps:
      - name: Download code
        uses: actions/checkout@v4        # Gets your code

      - name: Prepare website
        uses: actions/upload-pages-artifact@v3
        with:
          path: ./website                # Packages the website/ folder

      - name: Publish to GitHub Pages
        uses: actions/deploy-pages@v4    # Makes it live on the internet
```

That's it. 40 lines of YAML = fully automated deployment pipeline.

---

## Career Connection

This demo shows a core **DevOps Engineering** skill. CI/CD is the #1 most asked-about skill in DevOps interviews.

| Role | Average Salary | What They Do |
|------|---------------|--------------|
| **DevOps Engineer** | $120,000 - $170,000/year | Build and maintain CI/CD pipelines |
| **Platform Engineer** | $130,000 - $180,000/year | Build internal developer platforms |
| **Release Engineer** | $115,000 - $155,000/year | Manage software release processes |
| **SRE (Site Reliability)** | $135,000 - $190,000/year | Keep systems running reliably |

### Skills You Just Saw

- **GitHub Actions** — The most popular CI/CD tool (free for public repos)
- **YAML pipelines** — How you define automation workflows
- **Git** — Version control (the foundation of all modern development)
- **Automated deployment** — Code goes from laptop to live without human intervention

### CI/CD Tools Companies Use

| Tool | Used By |
|------|---------|
| GitHub Actions | GitHub, Shopify, thousands of startups |
| Jenkins | Banks, enterprises, government |
| GitLab CI | GitLab, open source projects |
| AWS CodePipeline | Amazon, AWS customers |
| CircleCI | Spotify, Samsung, Coinbase |

---

## Files in This Project

```
02-cicd-automation/
├── website/
│   └── index.html                  # The website (change this to trigger deploys)
├── .github/
│   └── workflows/
│       └── deploy.yml              # The CI/CD pipeline (GitHub Actions)
└── README.md                       # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
