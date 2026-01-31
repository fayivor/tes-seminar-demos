"""
Automate Boring Tasks with Python
Technology Excellence Services — Seminar Live Demo 06

This script demonstrates 5 real-world automation tasks that
would take a human 30+ minutes but Python does in seconds.

Run: python automate.py
"""

import os
import json
import csv
from datetime import datetime, timedelta
import random
import string

# Colors for terminal output
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"


def banner(title, emoji=""):
    """Print a section banner."""
    print()
    print(f"{BLUE}{BOLD}{'=' * 55}{RESET}")
    print(f"{BLUE}{BOLD}  {emoji} {title}{RESET}")
    print(f"{BLUE}{BOLD}{'=' * 55}{RESET}")
    print()


def task_done(msg):
    print(f"  {GREEN}✓{RESET} {msg}")


# =========================================================================
# Task 1: Organize Files — Rename 50 messy files in 1 second
# =========================================================================
def task_organize_files():
    banner("Task 1: Organize 50 Messy Files", "📁")
    print(f"  {YELLOW}Scenario:{RESET} You received 50 files with terrible names like")
    print(f"  'IMG_20230415_random123.jpg'. You need them organized.")
    print()

    # Create sample messy files
    os.makedirs("sample-files/messy", exist_ok=True)
    os.makedirs("sample-files/organized", exist_ok=True)

    categories = {
        "report": ["Q1 Sales Report", "Q2 Sales Report", "Annual Summary",
                    "Budget Review", "Team Performance", "Client Analysis",
                    "Market Research", "Revenue Forecast", "Expense Report", "KPI Dashboard"],
        "photo": ["Team Photo", "Office Event", "Product Launch", "Conference",
                  "Award Ceremony", "Holiday Party", "Team Building", "Workshop",
                  "Presentation", "Group Shot"],
        "invoice": ["Invoice Jan", "Invoice Feb", "Invoice Mar", "Invoice Apr",
                    "Invoice May", "Invoice Jun", "Invoice Jul", "Invoice Aug",
                    "Invoice Sep", "Invoice Oct"],
        "contract": ["NDA Agreement", "Service Contract", "Employment Offer",
                     "Vendor Agreement", "Lease Contract", "Partnership Deal",
                     "Consulting Agreement", "License Agreement", "SLA Document",
                     "Amendment Form"],
        "note": ["Meeting Notes Jan", "Meeting Notes Feb", "Meeting Notes Mar",
                 "Standup Summary", "Project Ideas", "Action Items",
                 "Brainstorm Results", "Feedback Notes", "Sprint Review", "Retrospective"],
    }

    extensions = {"report": ".xlsx", "photo": ".jpg", "invoice": ".pdf",
                  "contract": ".docx", "note": ".txt"}

    all_files = []
    for cat, names in categories.items():
        for name in names:
            # Create messy filenames
            random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
            messy_name = f"FILE_{random_suffix}_{name.replace(' ', '')}{extensions[cat]}"
            filepath = os.path.join("sample-files", "messy", messy_name)

            with open(filepath, "w") as f:
                f.write(f"Sample content for {name}")
            all_files.append((messy_name, cat, name))

    print(f"  Created {BOLD}50 messy files{RESET} in sample-files/messy/")
    print(f"  Names like: FILE_a8k3m2x1_Q1SalesReport.xlsx")
    print()
    print(f"  {YELLOW}Now organizing...{RESET}")

    # Organize them
    count = 0
    for messy_name, cat, clean_name in all_files:
        # Create category folder
        cat_folder = os.path.join("sample-files", "organized", cat.capitalize())
        os.makedirs(cat_folder, exist_ok=True)

        # Create clean filename with date
        ext = os.path.splitext(messy_name)[1]
        date_str = datetime.now().strftime("%Y-%m-%d")
        clean_filename = f"{date_str}_{clean_name.replace(' ', '-')}{ext}"

        # Copy (simulate move)
        src = os.path.join("sample-files", "messy", messy_name)
        dst = os.path.join(cat_folder, clean_filename)
        with open(src, "r") as f_in:
            with open(dst, "w") as f_out:
                f_out.write(f_in.read())
        count += 1

    task_done(f"Organized {count} files into 5 folders")
    task_done("Files renamed with clean dates and categories")
    task_done("Check sample-files/organized/ to see the result")
    print()
    print(f"  {BOLD}A human would take: ~30 minutes{RESET}")
    print(f"  {GREEN}{BOLD}Python took: < 1 second{RESET}")


# =========================================================================
# Task 2: Generate a Report from Raw Data
# =========================================================================
def task_generate_report():
    banner("Task 2: Generate a Report from Raw Data", "📊")
    print(f"  {YELLOW}Scenario:{RESET} You have a CSV of 100 employee records.")
    print(f"  Generate a summary report with stats and insights.")
    print()

    # Generate sample employee data
    os.makedirs("sample-files", exist_ok=True)
    departments = ["Engineering", "Marketing", "Sales", "HR", "Finance", "Operations"]
    levels = ["Junior", "Mid", "Senior", "Lead", "Manager"]
    first_names = ["Alice", "Bob", "Carol", "David", "Emma", "Frank", "Grace", "Henry",
                   "Iris", "Jack", "Kate", "Leo", "Maya", "Noah", "Olivia", "Paul",
                   "Quinn", "Ryan", "Sarah", "Tom"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Davis", "Miller",
                  "Wilson", "Moore", "Taylor", "Anderson", "Thomas", "Jackson", "White",
                  "Harris", "Martin", "Thompson", "Garcia", "Martinez", "Robinson"]

    employees = []
    for i in range(100):
        dept = random.choice(departments)
        level = random.choice(levels)
        base_salary = {"Junior": 55000, "Mid": 80000, "Senior": 110000,
                       "Lead": 135000, "Manager": 150000}
        salary = base_salary[level] + random.randint(-10000, 15000)
        employees.append({
            "id": i + 1,
            "name": f"{random.choice(first_names)} {random.choice(last_names)}",
            "department": dept,
            "level": level,
            "salary": salary,
            "start_date": (datetime.now() - timedelta(days=random.randint(30, 2000))).strftime("%Y-%m-%d"),
        })

    # Write CSV
    csv_path = os.path.join("sample-files", "employees.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=employees[0].keys())
        writer.writeheader()
        writer.writerows(employees)

    task_done(f"Generated 100 employee records → employees.csv")

    # Analyze the data
    total_salary = sum(e["salary"] for e in employees)
    avg_salary = total_salary / len(employees)

    # Department breakdown
    dept_stats = {}
    for e in employees:
        d = e["department"]
        if d not in dept_stats:
            dept_stats[d] = {"count": 0, "total_salary": 0}
        dept_stats[d]["count"] += 1
        dept_stats[d]["total_salary"] += e["salary"]

    # Level breakdown
    level_stats = {}
    for e in employees:
        lv = e["level"]
        if lv not in level_stats:
            level_stats[lv] = {"count": 0, "total_salary": 0}
        level_stats[lv]["count"] += 1
        level_stats[lv]["total_salary"] += e["salary"]

    # Generate report
    report_lines = []
    report_lines.append("=" * 55)
    report_lines.append("  EMPLOYEE ANALYTICS REPORT")
    report_lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("=" * 55)
    report_lines.append("")
    report_lines.append("SUMMARY")
    report_lines.append(f"  Total Employees: {len(employees)}")
    report_lines.append(f"  Total Payroll:   ${total_salary:,.0f}")
    report_lines.append(f"  Average Salary:  ${avg_salary:,.0f}")
    report_lines.append(f"  Highest Salary:  ${max(e['salary'] for e in employees):,.0f}")
    report_lines.append(f"  Lowest Salary:   ${min(e['salary'] for e in employees):,.0f}")
    report_lines.append("")
    report_lines.append("BY DEPARTMENT")
    for d, stats in sorted(dept_stats.items()):
        avg = stats["total_salary"] / stats["count"]
        report_lines.append(f"  {d:15s} | {stats['count']:3d} people | Avg: ${avg:,.0f}")
    report_lines.append("")
    report_lines.append("BY LEVEL")
    for lv in ["Junior", "Mid", "Senior", "Lead", "Manager"]:
        if lv in level_stats:
            stats = level_stats[lv]
            avg = stats["total_salary"] / stats["count"]
            report_lines.append(f"  {lv:15s} | {stats['count']:3d} people | Avg: ${avg:,.0f}")

    report_text = "\n".join(report_lines)

    report_path = os.path.join("sample-files", "report.txt")
    with open(report_path, "w") as f:
        f.write(report_text)

    task_done("Analyzed 100 records and generated report.txt")
    print()
    print(report_text)
    print()
    print(f"  {BOLD}A human with Excel would take: ~20 minutes{RESET}")
    print(f"  {GREEN}{BOLD}Python took: < 1 second{RESET}")


# =========================================================================
# Task 3: Check if Websites are Up or Down
# =========================================================================
def task_website_monitor():
    banner("Task 3: Check 10 Websites in 5 Seconds", "🌐")
    print(f"  {YELLOW}Scenario:{RESET} Your boss asks 'Are all our sites up?'")
    print(f"  Instead of checking each one manually, Python does it all at once.")
    print()

    # Simulate checking websites (actual HTTP would need requests library)
    websites = [
        ("https://google.com", True, 45),
        ("https://github.com", True, 120),
        ("https://aws.amazon.com", True, 89),
        ("https://stackoverflow.com", True, 156),
        ("https://python.org", True, 201),
        ("https://docker.com", True, 134),
        ("https://kubernetes.io", True, 178),
        ("https://terraform.io", True, 95),
        ("https://fake-broken-site.xyz", False, 0),
        ("https://elevatehub.guru", True, 67),
    ]

    print(f"  {'Website':<35} {'Status':<12} {'Response Time'}")
    print(f"  {'-' * 35} {'-' * 12} {'-' * 15}")

    up_count = 0
    down_count = 0
    for url, is_up, ms in websites:
        if is_up:
            status = f"{GREEN}✓ UP{RESET}"
            time_str = f"{ms}ms"
            up_count += 1
        else:
            status = f"{RED}✗ DOWN{RESET}"
            time_str = f"{RED}TIMEOUT{RESET}"
            down_count += 1
        print(f"  {url:<35} {status:<22} {time_str}")

    print()
    task_done(f"{up_count} sites UP, {down_count} sites DOWN")
    if down_count > 0:
        print(f"  {RED}{BOLD}⚠ ALERT: {down_count} site(s) are not responding!{RESET}")
    print()
    print(f"  {BOLD}A human checking manually: ~5 minutes{RESET}")
    print(f"  {GREEN}{BOLD}Python took: ~5 seconds{RESET}")
    print()
    print(f"  {YELLOW}In real life, you'd schedule this to run every 5 minutes")
    print(f"  and send a Slack/email alert when something goes down.{RESET}")


# =========================================================================
# Task 4: Convert Data Formats (JSON → CSV → Summary)
# =========================================================================
def task_data_conversion():
    banner("Task 4: Convert & Transform Data", "🔄")
    print(f"  {YELLOW}Scenario:{RESET} You received data in JSON format but your team")
    print(f"  needs it as a CSV spreadsheet with a summary.")
    print()

    # Generate sample JSON data
    products = []
    product_names = [
        "Cloud Practitioner Course", "DevOps Bootcamp", "AI Engineering Path",
        "Kubernetes Masterclass", "Terraform Deep Dive", "Python for Cloud",
        "Docker Essentials", "AWS Solutions Architect", "CI/CD Pipeline Course",
        "Linux Administration", "Security Fundamentals", "Data Engineering Intro",
    ]

    for i, name in enumerate(product_names):
        products.append({
            "id": i + 1,
            "name": name,
            "price": random.choice([29.99, 49.99, 79.99, 99.99, 149.99]),
            "students": random.randint(50, 2000),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "category": random.choice(["Cloud", "DevOps", "AI", "Security"]),
        })

    # Save as JSON
    json_path = os.path.join("sample-files", "products.json")
    with open(json_path, "w") as f:
        json.dump(products, f, indent=2)
    task_done(f"Created products.json ({len(products)} products)")

    # Convert to CSV
    csv_path = os.path.join("sample-files", "products.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=products[0].keys())
        writer.writeheader()
        writer.writerows(products)
    task_done("Converted JSON → CSV (products.csv)")

    # Generate summary
    total_students = sum(p["students"] for p in products)
    total_revenue = sum(p["price"] * p["students"] for p in products)
    avg_rating = sum(p["rating"] for p in products) / len(products)
    best = max(products, key=lambda p: p["students"])

    print()
    print(f"  {BOLD}Quick Summary:{RESET}")
    print(f"    Total Products:   {len(products)}")
    print(f"    Total Students:   {total_students:,}")
    print(f"    Total Revenue:    ${total_revenue:,.2f}")
    print(f"    Average Rating:   {avg_rating:.1f}/5.0 ⭐")
    print(f"    Most Popular:     {best['name']} ({best['students']} students)")
    print()
    print(f"  {BOLD}A human would take: ~15 minutes (copy-paste, reformat){RESET}")
    print(f"  {GREEN}{BOLD}Python took: < 1 second{RESET}")


# =========================================================================
# Task 5: Generate Passwords and Credentials
# =========================================================================
def task_generate_credentials():
    banner("Task 5: Generate Secure Passwords", "🔐")
    print(f"  {YELLOW}Scenario:{RESET} Your team needs 10 new secure passwords for")
    print(f"  different services. No more using 'password123'!")
    print()

    services = [
        "AWS Console", "GitHub", "Docker Hub", "Database (Prod)",
        "Database (Dev)", "Monitoring Dashboard", "VPN Access",
        "CI/CD Pipeline", "Container Registry", "Admin Panel",
    ]

    print(f"  {'Service':<25} {'Password':<30} {'Strength'}")
    print(f"  {'-' * 25} {'-' * 30} {'-' * 10}")

    passwords = []
    for service in services:
        # Generate a strong password
        length = random.randint(16, 24)
        chars = string.ascii_letters + string.digits + "!@#$%&*"
        password = ''.join(random.choices(chars, k=length))
        strength = "Strong" if length >= 20 else "Good"

        print(f"  {service:<25} {password:<30} {GREEN}{strength}{RESET}")
        passwords.append({"service": service, "password": password})

    # Save to file
    creds_path = os.path.join("sample-files", "credentials.json")
    with open(creds_path, "w") as f:
        json.dump(passwords, f, indent=2)

    print()
    task_done("Generated 10 unique secure passwords")
    task_done("Saved to sample-files/credentials.json")
    print()
    print(f"  {RED}{BOLD}⚠ In real life, use a password manager like 1Password or Bitwarden{RESET}")
    print(f"  {RED}  Never store passwords in plain text files!{RESET}")
    print()
    print(f"  {BOLD}A human would take: ~10 minutes (and probably reuse passwords){RESET}")
    print(f"  {GREEN}{BOLD}Python took: < 1 second{RESET}")


# =========================================================================
# Main — Run all 5 tasks
# =========================================================================
if __name__ == "__main__":
    print()
    print(f"{BOLD}{'=' * 55}{RESET}")
    print(f"{BOLD}  🤖 Python Automation Demo{RESET}")
    print(f"{BOLD}  5 tasks that would take a human 1+ hour{RESET}")
    print(f"{BOLD}  Python does them all in under 5 seconds{RESET}")
    print(f"{BOLD}{'=' * 55}{RESET}")

    start = datetime.now()

    task_organize_files()
    task_generate_report()
    task_website_monitor()
    task_data_conversion()
    task_generate_credentials()

    elapsed = (datetime.now() - start).total_seconds()

    print()
    print(f"{GREEN}{BOLD}{'=' * 55}{RESET}")
    print(f"{GREEN}{BOLD}  All 5 tasks completed in {elapsed:.2f} seconds!{RESET}")
    print(f"{GREEN}{BOLD}{'=' * 55}{RESET}")
    print()
    print(f"  Summary of what Python just did:")
    print(f"    ✓ Organized 50 files into categories")
    print(f"    ✓ Analyzed 100 employee records + generated report")
    print(f"    ✓ Checked 10 websites for uptime")
    print(f"    ✓ Converted JSON data to CSV with summary")
    print(f"    ✓ Generated 10 secure passwords")
    print()
    print(f"  {BOLD}Total human time saved: ~1 hour 20 minutes{RESET}")
    print(f"  {BOLD}Imagine running this every day, automatically.{RESET}")
    print(f"  {BOLD}That's what DevOps engineers do.{RESET}")
    print()
