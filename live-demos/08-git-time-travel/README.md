# Demo 08 — Git: Never Lose Your Work Again

> **What the audience sees:** A dramatic live demo where code gets "destroyed" — and then recovered with a single command. The audience watches Git act as a time machine, undoing disasters, viewing past versions, and safely experimenting with branches. No code is ever truly lost.

---

## Watch Me Do It (Live Demo Script)

```bash
python demo.py
```

The script runs through 7 acts automatically with colorful output:

1. **Creates a project** with Git tracking (like installing a security camera for code)
2. **Builds features** one at a time, saving each version
3. **Shows the timeline** of every save point
4. **DESTROYS the code** (deliberately breaks everything!)
5. **Time travels** back — restores everything with ONE command
6. **Goes further back** — views the app as it was in Version 1
7. **Creates a branch** — experiments with dark mode without risking the original

**During the demo, point out:**
- "See how Git tracked every change? It's like having unlimited Ctrl+Z"
- "We just destroyed all 4 features. Without Git, that's hours of work lost."
- "ONE COMMAND brought everything back. That's why every developer uses Git."
- "Branches let you experiment without fear. If it breaks, just delete the branch!"

---

## What Just Happened? (Plain English)

### What is Git?

Git is **version control** — it tracks every change you make to your files. Think of it like these familiar examples:

| Familiar Tool | What It Does | Git Equivalent |
|---------------|-------------|----------------|
| **Google Docs Version History** | Shows every edit made to a document | `git log` shows every save point |
| **Ctrl+Z (Undo)** | Goes back one step | `git checkout` goes back to any point |
| **"Save As" with different names** | report_v1.docx, report_v2.docx... | Git commits (but smarter and automatic) |
| **Making a copy before editing** | "Let me copy this folder just in case" | `git branch` (but cleaner) |

### The Commands You Saw

| Command | What It Does | Analogy |
|---------|-------------|---------|
| `git init` | Start tracking a project | Installing a security camera |
| `git add .` | Stage changes to be saved | Putting items on the counter before checkout |
| `git commit -m "..."` | Save a snapshot | Taking a photograph of your project |
| `git log` | View all snapshots | Looking through your photo album |
| `git status` | What's changed since last save? | Checking what's different today |
| `git diff` | Show exact changes line by line | Highlighting text with track changes |
| `git checkout -- file` | Undo changes to a file | "Ctrl+Z" back to last save |
| `git branch name` | Create a parallel version | Making a copy to experiment on |

### Why Does This Matter?

Without Git:
- **Delete a file by accident?** It's gone forever.
- **Break your code at 2 AM?** Start over from memory.
- **Two people edit the same file?** Someone's work gets overwritten.
- **Want to try something risky?** You might ruin what already works.

With Git:
- **Delete a file?** Recover it in 1 second.
- **Break your code?** Go back to when it worked.
- **Two people edit the same file?** Git merges both changes intelligently.
- **Want to experiment?** Create a branch — your original is safe.

---

## Try It Yourself (Step-by-Step)

### What You Need

- **Python 3** — [Download Python](https://www.python.org/downloads/)
- **Git** — [Download Git](https://git-scm.com/downloads)

### Quick Start

```bash
# Clone the project
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/08-git-time-travel

# Run the automated demo
python demo.py

# Then explore the generated repository
cd my-project
git log --oneline          # See all save points
git branch                 # See the branches
git log --all --graph      # See the visual tree
```

### Try Git Commands Yourself

After running the demo, the `my-project/` folder is a real Git repository. Try:

```bash
cd my-project

# 1. See the full history
git log

# 2. See what branches exist
git branch -a

# 3. Switch to the dark mode experiment
git checkout experimental-dark-mode
# Open index.html — it's dark!

# 4. Switch back to the original
git checkout master
# Open index.html — it's light again!

# 5. Make your own changes
echo "<p>I added this!</p>" >> index.html
git status        # Git detected the change!
git diff          # See exactly what changed
git add .
git commit -m "My first commit!"
git log --oneline # Your commit is in the history!
```

### What to Notice

1. **The timeline grows** — Every commit adds a new entry to `git log`
2. **Switching branches changes your files** — The same `index.html` looks different on each branch
3. **Nothing is ever lost** — Even after "destroying" the code, Git had the original safe and sound
4. **The .git folder** — That hidden folder in `my-project/` contains ALL the history

---

## Career Connection

Git is the **single most important tool** for any tech career. If you learn only ONE thing from this seminar, learn Git.

| Statistic | Number |
|-----------|--------|
| **Developers using GitHub** | 100+ million |
| **Companies using Git** | Virtually all tech companies |
| **Job listings requiring Git** | 70%+ of developer roles |
| **Created by** | Linus Torvalds (also created Linux) |

### Every Tech Role Uses Git

| Role | Average Salary | How They Use Git |
|------|---------------|-----------------|
| **Software Developer** | $90K - $150K | Daily — track code changes, collaborate |
| **DevOps Engineer** | $120K - $170K | Manage infrastructure-as-code, CI/CD pipelines |
| **Data Scientist** | $100K - $155K | Track experiments, share notebooks |
| **Cloud Engineer** | $110K - $160K | Version control for cloud configurations |
| **Security Engineer** | $120K - $175K | Audit code changes, track vulnerabilities |

### Industry Platforms Built on Git

| Platform | Users | Purpose |
|----------|-------|---------|
| **GitHub** | 100M+ developers | Code hosting, collaboration, open source |
| **GitLab** | Used by 50% of Fortune 100 | DevOps platform with built-in CI/CD |
| **Bitbucket** | 10M+ developers | Atlassian's Git platform (Jira integration) |

---

## Files in This Project

```
08-git-time-travel/
├── demo.py                 # Automated Git demo script (7 acts)
├── my-project/             # Generated Git repo (created by demo.py)
│   ├── .git/               # Git history (hidden folder)
│   └── index.html          # The app that gets built, broken, and restored
└── README.md               # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
