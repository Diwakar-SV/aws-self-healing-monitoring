# AWS Automated Infrastructure Monitoring & Self-Healing System

## Project Overview

An AWS-based infrastructure monitoring and automated recovery system that monitors EC2 CPU utilization, detects high CPU usage, sends email notifications, and automatically executes service recovery commands using AWS Lambda and Systems Manager (SSM).

The objective is to reduce manual intervention and demonstrate automated infrastructure operations using AWS services.

## Architecture

```mermaid
flowchart TD
    A[Amazon EC2 - Linux] -->|CPU Metrics| B[Amazon CloudWatch]
    B -->|CPU > 70%| C[CloudWatch Alarm]
    C --> D[Amazon SNS]
    D --> E[Email Notification]
    C --> F[AWS Lambda]
    F -->|SendCommand| G[AWS Systems Manager]
    G -->|Restart Apache| A
    G --> H[Command Execution Result]
```

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the Linux server |
| Amazon CloudWatch | Monitors CPU utilization |
| CloudWatch Alarm | Detects high CPU usage |
| Amazon SNS | Sends email alerts |
| AWS Lambda | Executes automated recovery logic |
| AWS Systems Manager | Runs commands on EC2 remotely |
| AWS IAM | Controls permissions and access |
| Amazon CloudWatch Logs | Stores Lambda execution logs |

## Implementation

1. Created an Amazon Linux EC2 instance.
2. Installed and configured Apache HTTP Server.
3. Configured CloudWatch CPU monitoring.
4. Created a CPU alarm with a 70% threshold.
5. Configured SNS email notifications.
6. Created a Lambda function to process CloudWatch alarm events.
7. Configured IAM permissions for Lambda and EC2.
8. Connected EC2 to Systems Manager.
9. Used SSM Run Command to restart Apache automatically.
10. Tested the complete monitoring and recovery workflow.

## Automated Recovery Workflow

1. EC2 CPU utilization increases above 70%.
2. CloudWatch changes the alarm state to ALARM.
3. SNS sends an email notification.
4. CloudWatch invokes the Lambda function.
5. Lambda sends an SSM Run Command.
6. SSM executes the Apache restart command.
7. Apache service returns `active`.
8. After CPU utilization decreases, CloudWatch returns to OK.

## Testing and Results

| Test | Result |
|---|---|
| EC2 instance monitoring | Successful |
| CPU threshold detection | Successful |
| SNS email notification | Successful |
| Lambda invocation | Successful |
| SSM command execution | Successful |
| Apache service recovery | Successful |
| CloudWatch alarm reset | Successful |

## Security

- Used IAM roles instead of hardcoded AWS credentials.
- Configured EC2 Systems Manager access.
- Restricted Lambda's SSM command permissions to the intended instance and command document.
- Used CloudWatch Logs for execution monitoring.

## Cost Management

- Developed and tested using an AWS free-plan account.
- Stopped the EC2 instance after testing.
- Reviewed AWS Billing and Cost Management.
- Current December 2026 estimated bill at the time of testing: USD 0.00, covered by free-plan credits.

Actual costs depend on account credits, service usage, and AWS pricing.

## Skills Demonstrated

- AWS Cloud Infrastructure
- Linux Administration
- EC2 Management
- CloudWatch Monitoring
- IAM Roles and Policies
- AWS Lambda
- AWS Systems Manager
- SNS Notifications
- Infrastructure Automation
- Troubleshooting and Monitoring
- Self-Healing Infrastructure

## Future Improvements

- Add recovery notifications after SSM execution.
- Add CPU, memory, and disk monitoring.
- Introduce infrastructure provisioning using Terraform.
- Implement CI/CD automation.
- Build a monitoring dashboard.

---

**Project:** AWS Automated Infrastructure Monitoring & Self-Healing System

**Region:** Asia Pacific (Mumbai) – `ap-south-1`

**Environment:** Amazon Linux 2023, Python 3.12, AWS Management Console