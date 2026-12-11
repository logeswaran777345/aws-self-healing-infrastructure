cd .\aws-self-healing\terraformoutput "load_balancer_url" {
  description = "HTTP URL for the demo application."
  value       = "http://${aws_lb.app.dns_name}"
}

output "autoscaling_group_name" {
  description = "Name of the Auto Scaling Group."
  value       = aws_autoscaling_group.app.name
}

output "region" {
  description = "AWS region used."
  value       = var.aws_region
}
