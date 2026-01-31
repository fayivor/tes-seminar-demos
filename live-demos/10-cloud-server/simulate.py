#!/usr/bin/env python3
"""
Demo 10 — Spin Up a Cloud Server in 30 Seconds
================================================
This script simulates the experience of launching a cloud server.
It shows realistic output that mimics what happens when you use
AWS, Azure, or GCP to create a virtual machine.

No cloud account needed — this is a safe, educational simulation.

Run: python simulate.py
"""

import time
import random
import sys
import os

# ─── Colors ───────────────────────────────────────────────────────────────────
class Colors:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"

def type_text(text, delay=0.02):
    """Simulate typing effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def print_header(text):
    width = 60
    print(f"\n{Colors.HEADER}{'═' * width}")
    print(f"  {Colors.BOLD}{text}")
    print(f"{'═' * width}{Colors.RESET}\n")

def print_step(text):
    print(f"  {Colors.CYAN}▸{Colors.RESET} {text}")

def print_status(text, status="ok"):
    icons = {"ok": f"{Colors.GREEN}✓{Colors.RESET}", "wait": f"{Colors.YELLOW}⏳{Colors.RESET}", "info": f"{Colors.BLUE}ℹ{Colors.RESET}"}
    icon = icons.get(status, icons["ok"])
    print(f"  {icon} {text}")

def progress_bar(label, duration=2, steps=20):
    """Show an animated progress bar."""
    sys.stdout.write(f"  {Colors.YELLOW}⏳{Colors.RESET} {label} [")
    for i in range(steps):
        time.sleep(duration / steps)
        sys.stdout.write(f"{Colors.GREEN}█{Colors.RESET}")
        sys.stdout.flush()
    print(f"] {Colors.GREEN}Done!{Colors.RESET}")


def main():
    # Random but consistent values for this "server"
    random.seed(42)
    instance_id = f"i-{random.randint(10000000, 99999999):08x}"
    public_ip = f"{random.randint(3,54)}.{random.randint(100,255)}.{random.randint(1,254)}.{random.randint(1,254)}"
    private_ip = f"10.0.{random.randint(1,254)}.{random.randint(1,254)}"
    vpc_id = f"vpc-{random.randint(10000000, 99999999):08x}"
    subnet_id = f"subnet-{random.randint(10000000, 99999999):08x}"
    sg_id = f"sg-{random.randint(10000000, 99999999):08x}"
    az = "us-east-1a"

    # ═══════════════════════════════════════════════════════════════════════════
    # TITLE SCREEN
    # ═══════════════════════════════════════════════════════════════════════════
    print(f"""
{Colors.HEADER}{Colors.BOLD}
  ╔══════════════════════════════════════════════════════════╗
  ║                                                          ║
  ║   ☁️  Spin Up a Cloud Server in 30 Seconds               ║
  ║                                                          ║
  ║   Watch a virtual machine appear out of thin air         ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝
{Colors.RESET}""")

    time.sleep(2)

    print(f"  {Colors.BLUE}💡 What you're about to see:{Colors.RESET}")
    print(f"  {Colors.DIM}  We're going to create a computer in the cloud — a server that")
    print(f"    lives in Amazon's data center, accessible from anywhere in the world.")
    print(f"    No physical hardware needed. Just code.{Colors.RESET}\n")
    time.sleep(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 1: Choose your server
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("Phase 1: Choose Your Server Configuration")

    print(f"  {Colors.BOLD}Available server types:{Colors.RESET}\n")
    print(f"  ┌─────────────────┬──────────┬───────────┬─────────────┐")
    print(f"  │ {Colors.BOLD}Type{Colors.RESET}            │ {Colors.BOLD}CPU{Colors.RESET}      │ {Colors.BOLD}Memory{Colors.RESET}    │ {Colors.BOLD}Cost/Month{Colors.RESET}  │")
    print(f"  ├─────────────────┼──────────┼───────────┼─────────────┤")
    print(f"  │ {Colors.GREEN}t3.micro{Colors.RESET}        │ 2 vCPU   │ 1 GB RAM  │ ~$8.50      │")
    print(f"  │ {Colors.CYAN}t3.small{Colors.RESET}        │ 2 vCPU   │ 2 GB RAM  │ ~$17.00     │")
    print(f"  │ {Colors.YELLOW}t3.medium{Colors.RESET}       │ 2 vCPU   │ 4 GB RAM  │ ~$34.00     │")
    print(f"  │ {Colors.RED}m5.large{Colors.RESET}        │ 2 vCPU   │ 8 GB RAM  │ ~$70.00     │")
    print(f"  └─────────────────┴──────────┴───────────┴─────────────┘\n")
    time.sleep(1.5)

    print(f"  {Colors.GREEN}▸ Selected: t3.micro (2 vCPU, 1 GB RAM) — Perfect for learning!{Colors.RESET}")
    print(f"  {Colors.DIM}    This is what Netflix uses for small testing servers.{Colors.RESET}")
    print(f"  {Colors.DIM}    It's the cheapest option and free-tier eligible on AWS.{Colors.RESET}\n")
    time.sleep(1.5)

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 2: Set up networking
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("Phase 2: Set Up Networking")

    print(f"  {Colors.BLUE}💡 Think of this like setting up your home network —{Colors.RESET}")
    print(f"  {Colors.BLUE}   but in Amazon's data center.{Colors.RESET}\n")
    time.sleep(1)

    progress_bar("Creating Virtual Private Cloud (VPC)", 1.5)
    print_status(f"VPC created: {vpc_id}")
    print_status(f"CIDR block: 10.0.0.0/16 (65,536 available addresses)", "info")
    time.sleep(0.5)

    progress_bar("Creating Subnet", 1)
    print_status(f"Subnet created: {subnet_id}")
    print_status(f"Availability Zone: {az}", "info")
    time.sleep(0.5)

    progress_bar("Creating Security Group (firewall)", 1)
    print_status(f"Security Group created: {sg_id}")
    time.sleep(0.3)

    print(f"\n  {Colors.BOLD}Firewall Rules:{Colors.RESET}")
    print(f"  ┌───────────┬──────────┬────────────┬──────────────────┐")
    print(f"  │ {Colors.BOLD}Protocol{Colors.RESET}  │ {Colors.BOLD}Port{Colors.RESET}     │ {Colors.BOLD}Source{Colors.RESET}     │ {Colors.BOLD}Purpose{Colors.RESET}           │")
    print(f"  ├───────────┼──────────┼────────────┼──────────────────┤")
    print(f"  │ SSH       │ 22       │ Your IP    │ Remote login     │")
    print(f"  │ HTTP      │ 80       │ 0.0.0.0/0  │ Web traffic      │")
    print(f"  │ HTTPS     │ 443      │ 0.0.0.0/0  │ Secure web       │")
    print(f"  └───────────┴──────────┴────────────┴──────────────────┘\n")
    time.sleep(1.5)

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 3: Launch the server!
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("Phase 3: LAUNCHING THE SERVER! 🚀")

    print(f"  {Colors.BOLD}Server Configuration:{Colors.RESET}")
    print(f"  ┌────────────────────┬─────────────────────────────────┐")
    print(f"  │ Instance Type      │ t3.micro (2 vCPU, 1 GB RAM)    │")
    print(f"  │ Operating System   │ Amazon Linux 2023               │")
    print(f"  │ Storage            │ 20 GB SSD (gp3)                 │")
    print(f"  │ Region             │ US East (N. Virginia)           │")
    print(f"  │ Security Group     │ {sg_id}               │")
    print(f"  └────────────────────┴─────────────────────────────────┘\n")
    time.sleep(1)

    print(f"  {Colors.YELLOW}{Colors.BOLD}Launching instance...{Colors.RESET}\n")
    time.sleep(1)

    # Simulate boot sequence
    boot_steps = [
        ("Allocating hardware resources", 1.5),
        ("Loading Amazon Linux 2023 image", 2),
        ("Configuring network interfaces", 1),
        ("Attaching 20 GB SSD volume", 1),
        ("Applying security groups", 0.8),
        ("Starting system services", 1.5),
        ("Running health checks", 1),
        ("Assigning public IP address", 0.8),
    ]

    for step_text, duration in boot_steps:
        progress_bar(step_text, duration)

    time.sleep(0.5)

    # ═══════════════════════════════════════════════════════════════════════════
    # SERVER IS LIVE!
    # ═══════════════════════════════════════════════════════════════════════════
    print(f"""
{Colors.GREEN}{Colors.BOLD}
  ╔══════════════════════════════════════════════════════════╗
  ║                                                          ║
  ║   ✅  SERVER IS LIVE!                                    ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝
{Colors.RESET}""")

    print(f"  {Colors.BOLD}Server Details:{Colors.RESET}")
    print(f"  ┌────────────────────┬─────────────────────────────────┐")
    print(f"  │ Instance ID        │ {Colors.CYAN}{instance_id}{Colors.RESET}                   │")
    print(f"  │ Public IP          │ {Colors.GREEN}{public_ip}{Colors.RESET}                │")
    print(f"  │ Private IP         │ {private_ip}                   │")
    print(f"  │ State              │ {Colors.GREEN}● running{Colors.RESET}                       │")
    print(f"  │ Uptime             │ 0 minutes                       │")
    print(f"  │ Region             │ us-east-1a                      │")
    print(f"  │ Monthly Cost       │ ~$8.50/month                    │")
    print(f"  └────────────────────┴─────────────────────────────────┘\n")
    time.sleep(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # CONNECT TO THE SERVER
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("Phase 4: Connect to Your Server")

    print(f"  {Colors.BLUE}💡 Now let's log into this server — from anywhere in the world!{Colors.RESET}\n")
    time.sleep(1)

    print(f"  {Colors.GREEN}${Colors.RESET} {Colors.YELLOW}ssh ec2-user@{public_ip}{Colors.RESET}")
    time.sleep(1.5)
    type_text(f"  {Colors.DIM}The authenticity of host '{public_ip}' can't be established.", 0.01)
    type_text(f"  Are you sure you want to continue connecting? yes{Colors.RESET}", 0.01)
    time.sleep(0.5)
    type_text(f"  {Colors.DIM}Warning: Permanently added '{public_ip}' to the list of known hosts.{Colors.RESET}", 0.01)
    time.sleep(0.5)

    print(f"""
  {Colors.GREEN}
       __|  __|_  )
       _|  (     /   Amazon Linux 2023
      ___|\___|___|

  {Colors.RESET}  Welcome to Amazon Linux 2023
  {Colors.DIM}  [ec2-user@ip-{private_ip.replace('.', '-')} ~]${Colors.RESET}""")
    time.sleep(1.5)

    # Show some server info
    print(f"\n  {Colors.GREEN}${Colors.RESET} {Colors.YELLOW}uname -a{Colors.RESET}")
    type_text(f"  {Colors.DIM}Linux ip-{private_ip.replace('.', '-')} 6.1.0-amzn2023 x86_64 GNU/Linux{Colors.RESET}", 0.01)

    print(f"\n  {Colors.GREEN}${Colors.RESET} {Colors.YELLOW}free -h{Colors.RESET}")
    type_text(f"  {Colors.DIM}              total    used    free{Colors.RESET}", 0.01)
    type_text(f"  {Colors.DIM}Mem:          983Mi   142Mi   623Mi{Colors.RESET}", 0.01)

    print(f"\n  {Colors.GREEN}${Colors.RESET} {Colors.YELLOW}df -h /{Colors.RESET}")
    type_text(f"  {Colors.DIM}Filesystem  Size  Used Avail Use%  Mounted on{Colors.RESET}", 0.01)
    type_text(f"  {Colors.DIM}/dev/xvda1   20G  1.7G   18G   9%  /{Colors.RESET}", 0.01)
    time.sleep(1)

    # ═══════════════════════════════════════════════════════════════════════════
    # DEPLOY A WEB APP
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("Phase 5: Deploy a Web App on Your Server")

    print(f"  {Colors.BLUE}💡 Let's install a web server and make our server serve a website!{Colors.RESET}\n")
    time.sleep(1)

    deploy_steps = [
        (f"{Colors.GREEN}${Colors.RESET} {Colors.YELLOW}sudo yum install -y nginx{Colors.RESET}", "Installing web server (Nginx)"),
        (f"{Colors.GREEN}${Colors.RESET} {Colors.YELLOW}sudo systemctl start nginx{Colors.RESET}", "Starting Nginx"),
        (f"{Colors.GREEN}${Colors.RESET} {Colors.YELLOW}echo '<h1>Hello from the Cloud!</h1>' | sudo tee /usr/share/nginx/html/index.html{Colors.RESET}", "Creating web page"),
    ]

    for cmd, label in deploy_steps:
        print(f"  {cmd}")
        progress_bar(f"  {label}", 1.5)
        print()
        time.sleep(0.3)

    print(f"""
  {Colors.GREEN}{Colors.BOLD}
  ╔══════════════════════════════════════════════════════════╗
  ║                                                          ║
  ║   🌐 YOUR WEBSITE IS LIVE!                               ║
  ║                                                          ║
  ║   URL: http://{public_ip}                          ║
  ║                                                          ║
  ║   Anyone in the world can visit this right now!          ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝
  {Colors.RESET}""")
    time.sleep(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # CLEANUP (simulate termination)
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("Phase 6: Clean Up (Terminate the Server)")

    print(f"  {Colors.BLUE}💡 This is important! Cloud servers cost money while they're running.{Colors.RESET}")
    print(f"  {Colors.BLUE}   Always terminate servers you're not using.{Colors.RESET}\n")
    time.sleep(1)

    print(f"  {Colors.GREEN}${Colors.RESET} {Colors.YELLOW}aws ec2 terminate-instances --instance-ids {instance_id}{Colors.RESET}")
    progress_bar("Terminating instance", 2)
    print_status(f"Instance {instance_id} is shutting down...")
    time.sleep(1)
    print_status(f"Instance terminated. No more charges!")
    print(f"  {Colors.DIM}  Total cost for this demo: $0.00 (less than 1 minute of runtime){Colors.RESET}")
    time.sleep(1.5)

    # ═══════════════════════════════════════════════════════════════════════════
    # SUMMARY
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("What You Just Saw")

    print(f"""
  {Colors.BOLD}In 30 seconds, we:{Colors.RESET}

  {Colors.GREEN}  1. ☁️  Created a virtual network{Colors.RESET}        — Like building a data center
  {Colors.GREEN}  2. 🔒 Set up firewall rules{Colors.RESET}           — Controlled who can access it
  {Colors.GREEN}  3. 🚀 Launched a server{Colors.RESET}                — A real computer in the cloud
  {Colors.GREEN}  4. 🔑 Connected via SSH{Colors.RESET}                — Logged in remotely
  {Colors.GREEN}  5. 🌐 Deployed a website{Colors.RESET}              — Made it accessible to the world
  {Colors.GREEN}  6. 🧹 Cleaned up{Colors.RESET}                      — Terminated to stop charges
""")

    print(f"""
  {Colors.HEADER}╔══════════════════════════════════════════════════════════╗
  ║                                                          ║
  ║  💰 This is what Cloud Engineers do every day             ║
  ║                                                          ║
  ║  Average salary: $110,000 - $160,000/year                ║
  ║                                                          ║
  ║  AWS alone has 1 million+ active customers               ║
  ║  and creates 10,000+ new jobs per year.                  ║
  ║                                                          ║
  ║  Top tools: AWS, Azure, GCP, Terraform                   ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝{Colors.RESET}
""")

    print(f"""
  {Colors.BOLD}{Colors.GREEN}
  ✅ Demo complete!

     Want to try it for real? Check the README for:
     • How to launch a real server on AWS Free Tier
     • Terraform configs for infrastructure-as-code
     • Step-by-step guides for beginners
  {Colors.RESET}""")


if __name__ == "__main__":
    main()
