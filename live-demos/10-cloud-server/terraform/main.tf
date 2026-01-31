# ──────────────────────────────────────────────────────────────────────────────
# Demo 10 — Spin Up a Cloud Server with Terraform
# ──────────────────────────────────────────────────────────────────────────────
# This Terraform config creates a real EC2 instance on AWS.
# It's the "infrastructure as code" version of clicking buttons in the AWS console.
#
# Usage:
#   terraform init      # Download AWS provider
#   terraform plan      # Preview what will be created
#   terraform apply     # Create the server
#   terraform destroy   # Delete everything (stop charges)
# ──────────────────────────────────────────────────────────────────────────────

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

# ─── Variables ────────────────────────────────────────────────────────────────

variable "region" {
  description = "AWS region to launch the server in"
  default     = "us-east-1"
}

variable "instance_type" {
  description = "EC2 instance type (t2.micro is free tier eligible)"
  default     = "t2.micro"
}

variable "name" {
  description = "Name tag for the server"
  default     = "demo-cloud-server"
}

# ─── Get the latest Amazon Linux 2023 AMI ────────────────────────────────────

data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-*-x86_64"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# ─── Security Group (Firewall) ───────────────────────────────────────────────

resource "aws_security_group" "web_server" {
  name        = "${var.name}-sg"
  description = "Allow SSH and HTTP access"

  # SSH access (for logging in remotely)
  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]  # In production, restrict to your IP
  }

  # HTTP access (for serving web pages)
  ingress {
    description = "HTTP"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Allow all outbound traffic
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "${var.name}-sg"
  }
}

# ─── EC2 Instance (The Cloud Server!) ────────────────────────────────────────

resource "aws_instance" "web_server" {
  ami           = data.aws_ami.amazon_linux.id
  instance_type = var.instance_type

  vpc_security_group_ids = [aws_security_group.web_server.id]

  # This script runs automatically when the server starts
  # It installs Nginx (web server) and creates a web page
  user_data = <<-EOF
    #!/bin/bash
    yum update -y
    yum install -y nginx
    systemctl start nginx
    systemctl enable nginx

    # Create a custom web page
    cat > /usr/share/nginx/html/index.html << 'HTMLEOF'
    <!DOCTYPE html>
    <html>
    <head>
        <title>Cloud Server Demo</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
            }
            .container {
                text-align: center;
                padding: 40px;
                max-width: 600px;
            }
            h1 { font-size: 2.5rem; margin-bottom: 16px; }
            p { font-size: 1.2rem; opacity: 0.9; margin-bottom: 24px; }
            .info {
                background: rgba(255,255,255,0.15);
                border-radius: 12px;
                padding: 20px;
                text-align: left;
                font-family: monospace;
                font-size: 0.9rem;
                line-height: 1.8;
            }
            .badge {
                display: inline-block;
                background: rgba(255,255,255,0.2);
                padding: 8px 20px;
                border-radius: 20px;
                font-size: 0.9rem;
                margin-top: 20px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Hello from the Cloud!</h1>
            <p>This page is being served by a real cloud server you just created.</p>
            <div class="info">
                <strong>Server Details:</strong><br>
                Provider: Amazon Web Services (AWS)<br>
                Instance: t2.micro (1 vCPU, 1 GB RAM)<br>
                OS: Amazon Linux 2023<br>
                Web Server: Nginx<br>
                Created with: Terraform (Infrastructure as Code)
            </div>
            <div class="badge">
                Built at the TES Cloud, DevOps & GenAI Seminar
            </div>
        </div>
    </body>
    </html>
    HTMLEOF
  EOF

  tags = {
    Name        = var.name
    Environment = "demo"
    ManagedBy   = "terraform"
  }
}

# ─── Outputs (What you see after `terraform apply`) ──────────────────────────

output "instance_id" {
  description = "The ID of the EC2 instance"
  value       = aws_instance.web_server.id
}

output "public_ip" {
  description = "The public IP address of the server"
  value       = aws_instance.web_server.public_ip
}

output "website_url" {
  description = "URL to access the web server"
  value       = "http://${aws_instance.web_server.public_ip}"
}

output "ssh_command" {
  description = "Command to SSH into the server"
  value       = "ssh ec2-user@${aws_instance.web_server.public_ip}"
}

output "destroy_command" {
  description = "Command to tear down everything (stop charges)"
  value       = "terraform destroy"
}
