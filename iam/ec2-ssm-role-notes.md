# EC2 IAM Role – Systems Manager Access

## 1. Overview

An EC2 IAM role allows an EC2 instance to securely communicate with AWS services without storing AWS access keys or secret credentials on the server.

In this project, an IAM role was configured to allow the EC2 instance to communicate with AWS Systems Manager (SSM).

## 2. IAM Role Details

| Configuration | Value |
|---|---|
| IAM Role Name | EC2-SSM-Management-Role |
| Trusted Entity | AWS Service |
| Service | EC2 |
| Attached Policy | AmazonSSMManagedInstanceCore |
| Purpose | Systems Manager access |

## 3. Purpose of AmazonSSMManagedInstanceCore

The AWS-managed policy `AmazonSSMManagedInstanceCore` provides the permissions required for an EC2 instance to communicate with Systems Manager.

It enables capabilities such as:

- Systems Manager managed-instance connectivity.
- Sending agent status and inventory information.
- Receiving and processing Systems Manager commands.
- Communicating with Systems Manager services.

## 4. Role Configuration Procedure

1. Open AWS Management Console.
2. Navigate to IAM → Roles.
3. Create a new IAM role.
4. Select AWS Service as the trusted entity.
5. Select EC2 as the use case.
6. Attach `AmazonSSMManagedInstanceCore`.
7. Name the role `EC2-SSM-Management-Role`.
8. Create the role.
9. Navigate to EC2 → Instances.
10. Select the project EC2 instance.
11. Choose Actions → Security → Modify IAM role.
12. Attach `EC2-SSM-Management-Role`.

## 5. Systems Manager Agent Verification

The SSM Agent was checked on the Amazon Linux 2023 instance.

Command:

```bash
sudo systemctl status amazon-ssm-agent
```

Expected result:

```text
Active: active (running)
```

## 6. SSM Connectivity Verification

Systems Manager Run Command was used to execute Linux commands remotely.

Example commands:

```bash
whoami
hostname
uptime
free -h
```

The command execution completed successfully.

## 7. Role in the Self-Healing Architecture

The project uses two separate IAM roles:

### EC2 Role
`EC2-SSM-Management-Role`

- Allows EC2 to communicate with Systems Manager.
- Uses `AmazonSSMManagedInstanceCore`.

### Lambda Execution Role
`EC2-SelfHealing-Lambda-Role`

- Allows Lambda to execute its recovery logic.
- Uses `AWSLambdaBasicExecutionRole`.
- Uses `AmazonEC2ReadOnlyAccess`.
- Includes a scoped custom policy for SSM Run Command.

## 8. Security Best Practices

- Avoid storing AWS access keys on EC2 instances.
- Use IAM roles instead of hardcoded credentials.
- Follow the principle of least privilege.
- Attach only the permissions required by the application.
- Regularly review IAM policies and role permissions.

## 9. Final Result

Successfully configured an EC2 IAM role and integrated the instance with AWS Systems Manager.

This enabled AWS Lambda to remotely execute Apache service recovery commands through Systems Manager without requiring SSH access.

**Project:** AWS Automated Infrastructure Monitoring & Self-Healing System

**Region:** Asia Pacific (Mumbai) – ap-south-1