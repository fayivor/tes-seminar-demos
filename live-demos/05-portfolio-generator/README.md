# Demo 05 — Your Professional Portfolio in 3 Minutes

> **What the audience sees:** You answer 5 simple questions, and a stunning professional portfolio website is generated instantly. Then you deploy it to the cloud.

---

## Watch Me Do It (Live Demo Script)

```bash
python generate.py

# It asks you 5 questions:
#   Your full name: Fredrick Ayivor
#   Your title/role: Cloud & AI Engineer
#   A short bio: Building cloud-native AI solutions for global teams.
#   Your skills: AWS, Python, Terraform, Docker, Kubernetes, AI/ML
#   Your email: fredrick@elevatehub.guru

# Output: "Your portfolio is ready!"
# Open output/index.html → Beautiful portfolio website! 🎉
```

**Bonus move during the demo:** Take the generated `output/index.html`, copy it to the Deploy to Cloud demo folder, and deploy it live in 60 seconds. The audience now has a portfolio *and* it's on the internet.

---

## What Just Happened? (Plain English)

### Why Do You Need a Portfolio?

When you apply for tech jobs, companies want to see **proof** that you can do the work. A portfolio website:

- Shows your skills and projects in one place
- Proves you can build something real (the portfolio itself is a project!)
- Makes you stand out from candidates who only have a resume
- Gives recruiters a link they can share with hiring managers

### What Did the Script Do?

1. **Asked you 5 questions** — Name, title, bio, skills, email
2. **Generated a complete website** — Professional dark-themed design with animations
3. **Personalized everything** — Your name, your skills (with color-coded badges), your info
4. **Added sample projects** — Placeholder projects you can replace with real ones
5. **Saved it as `output/index.html`** — One file, works in any browser

### The Best Part

This portfolio is a **single HTML file**. No server needed. No database. No framework. You can:
- Open it directly in your browser
- Upload it to any cloud platform
- Send it as an email attachment
- Host it for free on GitHub Pages

---

## Try It Yourself (Step-by-Step)

### What You Need

1. **Python** installed on your computer
   - [Download Python](https://www.python.org/downloads/) (click "Download Python 3.x")
   - During installation, **check "Add Python to PATH"**

### Generate Your Portfolio

```bash
# 1. Download this project
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/05-portfolio-generator

# 2. Run the generator
python generate.py

# 3. Answer the 5 questions with YOUR real information

# 4. Open the result
# On Windows:
start output/index.html
# On Mac:
open output/index.html
# On Linux:
xdg-open output/index.html
```

### Customize Further

The generated `output/index.html` file is pure HTML and CSS. You can open it in any text editor and change:

- **Colors** — Search for `#3b82f6` (blue) and replace with any color
- **Projects** — Replace the sample project cards with your real projects
- **Bio** — Edit the text directly
- **Add sections** — Add an education section, certifications, etc.

### Deploy It to the Cloud (Free!)

**Option A: GitHub Pages (Free)**
1. Create a new repo on GitHub
2. Upload `output/index.html` (rename to `index.html`)
3. Go to Settings → Pages → Enable from main branch
4. Your portfolio is live at `https://your-username.github.io/your-repo/`

**Option B: Use Demo 01 (AWS S3)**
```bash
# Copy to the deploy demo
cp output/index.html ../01-deploy-to-cloud/website/index.html
cd ../01-deploy-to-cloud
./deploy.sh my-portfolio
# Your portfolio is live on AWS!
```

---

## Career Connection

Having a portfolio is the **#1 thing** that separates candidates who get interviews from those who don't.

| With Portfolio | Without Portfolio |
|---------------|-------------------|
| Recruiters spend 45 seconds reviewing | Resume gets 6 seconds |
| Shows real skills with proof | Lists skills with no evidence |
| Shareable link for referrals | Just another PDF in the pile |
| Demonstrates you can build things | Says you can build things |

### What Hiring Managers Actually Look At

1. **Can this person build something?** → Your portfolio proves it
2. **Are they genuinely interested?** → The portfolio shows initiative
3. **Can they communicate?** → Clean design = clear thinking
4. **Do they know current tools?** → Skills section with relevant tech

---

## Files in This Project

```
05-portfolio-generator/
├── generate.py              # Portfolio generator script (answers 5 questions)
├── output/                  # Generated portfolio appears here
│   └── index.html           # Your professional portfolio website
└── README.md                # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
