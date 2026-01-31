# =============================================================================
# Outputs — Useful information after terraform apply
# =============================================================================

output "summary" {
  description = "Deployment summary"
  value = <<-EOT

    ╔══════════════════════════════════════════════════════════════╗
    ║          TES 3-Tier AWS Deployment Complete!                ║
    ╠══════════════════════════════════════════════════════════════╣
    ║                                                              ║
    ║  ALB URL:  http://${aws_lb.main.dns_name}                    ║
    ║  VPC ID:   ${aws_vpc.main.id}                                ║
    ║  Region:   ${var.aws_region}                                 ║
    ║  Env:      ${var.environment}                                ║
    ║                                                              ║
    ║  Web Tier:  ALB in ${length(aws_subnet.public)} public subnets             ║
    ║  App Tier:  ${var.min_capacity}-${var.max_capacity} EC2 instances (auto-scaling)        ║
    ║  Data Tier: PostgreSQL 15 (encrypted, ${var.environment == "prod" ? "Multi-AZ" : "Single-AZ"})    ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝

  EOT
}
