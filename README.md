# AWS Self-Healing & Auto-Scaling Infrastructure

A starter project for an AWS Cloud Engineering portfolio.

## What this project is designed to do
- Run a small web server on EC2 instances.
- Distribute requests through an Application Load Balancer (ALB).
- Use an Auto Scaling Group (ASG) to replace unhealthy instances.
- Scale out/in based on average CPU utilization.
- Create a CloudWatch alarm for high CPU usage.

> **Important:** This project is a starter template. It has not been deployed to AWS yet. Real deployment and failure testing require an active AWS account and may incur charges.

## Project structure
```text
aws-self-healing/
├── terraform/
│   ├── providers.tf
│   ├── variables.tf
│   ├── main.tf
│   └── outputs.tf
├── scripts/
│   └── check-tools.ps1
├── dashboard/
│   └── index.html
├── docs/
│   └── architecture.md
├── screenshots/
└── README.md
```

## Before AWS is available
1. Extract this ZIP.
2. Open the extracted `aws-self-healing` folder in VS Code.
3. Read the Terraform files and architecture notes.
4. In VS Code Terminal, go into the Terraform folder:
   ```powershell
   cd terraform
   terraform fmt -recursive
   terraform validate
   ```
   `terraform validate` may require `terraform init` first. Initialization downloads the AWS provider but does not create AWS resources:
   ```powershell
   terraform init
   terraform validate
   ```
   This validates the configuration locally; it does not prove that AWS deployment will succeed.

## When your AWS account is ready
1. Configure AWS CLI credentials securely:
   ```powershell
   aws configure
   aws sts get-caller-identity
   ```
   Never put access keys in project files or upload them to GitHub.
2. Review the AWS region and cost implications.
3. From the `terraform` folder:
   ```powershell
   terraform plan
   ```
4. Only after reviewing the plan and confirming you accept the charges:
   ```powershell
   terraform apply
   ```
5. To remove resources after testing:
   ```powershell
   terraform destroy
   ```

## Cost and safety notes
This template creates billable resources, including an Application Load Balancer and EC2 instances. Charges depend on region, runtime, and account eligibility. Set an AWS Budget before deployment, use a region you understand, and destroy resources when finished. Do not deploy until you have reviewed the plan.

## Current limitations
- The template uses the default VPC and its subnets in the selected region.
- The default VPC must have at least two suitable subnets in different Availability Zones.
- The web server is a simple Nginx demo, not a production application.
- The scaling policy is CPU-based target tracking. The ASG health check uses ELB health checks.
- For production, add HTTPS, restricted ingress, private subnets, NAT design, stronger IAM, logging, and security hardening.
