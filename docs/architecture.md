# Architecture overview

```text
Internet
   |
Application Load Balancer (HTTP demo)
   |
Target Group + Health Checks
   |
Auto Scaling Group
   |                  |
EC2 instance 1    EC2 instance 2
   |
CloudWatch metrics and alarms
   |
CPU target-tracking policy
```

## Self-healing behavior
The Auto Scaling Group uses ELB health checks. If an instance is marked unhealthy by the load balancer, the group can replace it to maintain the desired capacity.

## Auto-scaling behavior
A target-tracking policy aims to keep average ASG CPU utilization near 50%. AWS adjusts capacity within the configured minimum and maximum.

## Security and production improvements
This is a learning demo. A production design should use private application subnets, HTTPS, restricted inbound access, least-privilege IAM, secure access methods, logging, and a reviewed network egress strategy.
