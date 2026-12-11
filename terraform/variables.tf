variable "aws_region" {
  description = "AWS region for the infrastructure."
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Short name used to tag resources."
  type        = string
  default     = "self-healing-demo"
}

variable "instance_type" {
  description = "EC2 instance type. Check current pricing and account eligibility."
  type        = string
  default     = "t3.micro"
}

variable "min_size" {
  description = "Minimum number of EC2 instances."
  type        = number
  default     = 1
}

variable "desired_capacity" {
  description = "Initial desired number of EC2 instances."
  type        = number
  default     = 2
}

variable "max_size" {
  description = "Maximum number of EC2 instances."
  type        = number
  default     = 3
}
