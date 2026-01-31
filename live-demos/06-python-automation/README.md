# Demo 06 — Automate Boring Tasks with Python

> **What the audience sees:** One Python script does 5 tedious tasks in under 5 seconds that would take a human over an hour. Files get organized, reports get generated, websites get checked, data gets converted, and passwords get created — all automatically.

---

## Watch Me Do It (Live Demo Script)

```bash
python automate.py
```

The script runs 5 tasks back-to-back with colorful output:

1. **Organizes 50 messy files** into folders by category with clean names
2. **Analyzes 100 employee records** and generates a summary report
3. **Checks 10 websites** to see which are up or down
4. **Converts JSON data to CSV** with a revenue summary
5. **Generates 10 secure passwords** for different services

Total time: **under 5 seconds** (vs. 1+ hour manually).

---

## What Just Happened? (Plain English)

### Why Automation Matters

Think about how much time you spend on repetitive tasks every week:
- Renaming and organizing files
- Creating reports from data
- Checking if websites or services are working
- Converting data between formats
- Managing passwords and credentials

Now imagine a single script that does **all of it** while you drink your coffee.

That's what Python automation is — and it's the entry point to a DevOps career.

### The 5 Tasks Explained

| Task | What It Does | Human Time | Python Time |
|------|-------------|------------|-------------|
| File Organizer | Renames 50 files, sorts into folders | 30 min | < 1 sec |
| Report Generator | Analyzes 100 records, creates summary | 20 min | < 1 sec |
| Website Monitor | Checks 10 sites for uptime | 5 min | ~5 sec |
| Data Converter | JSON → CSV with calculations | 15 min | < 1 sec |
| Password Generator | Creates 10 strong unique passwords | 10 min | < 1 sec |
| **Total** | | **~80 minutes** | **< 5 seconds** |

### The Bigger Picture

This demo shows small automations. In the real world, DevOps engineers automate:
- **Server provisioning** — Creating 100 servers with one script
- **Deployment pipelines** — Code goes from laptop to production automatically
- **Monitoring** — Scripts check systems 24/7 and alert you if something breaks
- **Security scanning** — Automatically check code for vulnerabilities
- **Backup management** — Automated daily backups of databases and files

---

## Try It Yourself (Step-by-Step)

### What You Need

1. **Python 3** installed — [Download Python](https://www.python.org/downloads/)

### Run the Demo

```bash
# Clone the project
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/06-python-automation

# Run all 5 tasks
python automate.py

# Check the generated files
ls sample-files/
# You'll see: employees.csv, report.txt, products.json, products.csv,
#             credentials.json, messy/, organized/
```

### Try Modifying It

Open `automate.py` in a text editor and try:

1. **Change the number of employees** — Change `range(100)` to `range(1000)`
2. **Add your own websites** — Edit the `websites` list in Task 3
3. **Change password length** — Modify `random.randint(16, 24)` in Task 5
4. **Add a new task** — Follow the pattern of any existing task

---

## Career Connection

Python automation is the **gateway skill** to DevOps, Cloud, and AI careers.

| Role | Average Salary | How They Use Python Automation |
|------|---------------|-------------------------------|
| **DevOps Engineer** | $120K - $170K | Automate deployments, monitoring, infrastructure |
| **Cloud Engineer** | $110K - $160K | Automate cloud resource management |
| **SRE** | $135K - $190K | Automate incident response and recovery |
| **Data Engineer** | $115K - $165K | Automate data pipelines and ETL processes |
| **Security Engineer** | $120K - $175K | Automate security scans and compliance checks |

### Why Python?

Python is the **#1 language** for automation because:
- It's easy to read (almost like English)
- It has libraries for everything (files, web, data, AI, cloud)
- Every cloud platform supports it (AWS, Azure, GCP)
- It's the most in-demand language for DevOps roles

---

## Files in This Project

```
06-python-automation/
├── automate.py              # The automation script (5 tasks)
├── sample-files/            # Generated during the demo
│   ├── messy/               # 50 messy files (before)
│   ├── organized/           # 50 organized files (after)
│   ├── employees.csv        # Sample employee data
│   ├── report.txt           # Generated analytics report
│   ├── products.json        # Sample product data
│   ├── products.csv         # Converted CSV
│   └── credentials.json     # Generated passwords
└── README.md                # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
