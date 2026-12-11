# Testing and Results – AWS Automated Infrastructure Monitoring & Self-Healing System

## 1. Project Testing Overview

The project was tested to verify automated EC2 monitoring, CPU threshold detection, email notifications, Lambda invocation, and Apache service recovery using AWS Systems Manager.

**AWS Region:** Asia Pacific (Mumbai) – `ap-south-1`

## 2. Test Environment

| Component        | Configuration       |
| ---------------- | ------------------- |
| EC2 Instance     | Amazon Linux 2023   |
| Instance Type    | t3.micro            |
| Web Server       | Apache HTTP Server  |
| Monitoring       | Amazon CloudWatch   |
| CPU Threshold    | 70%                 |
| Alarm Period     | 5 minutes           |
| Notification     | Amazon SNS          |
| Automation       | AWS Lambda          |
| Remote Execution | AWS Systems Manager |
| Runtime          | Python 3.12         |

## 3. Test Cases

### Test Case 1: EC2 Instance Monitoring

**Objective:** Verify that CloudWatch collects CPU utilization metrics from EC2.

**Procedure:**

1. Launch the EC2 instance.
2. Configure CloudWatch CPUUtilization monitoring.
3. Create a CloudWatch alarm.

**Expected Result:** CloudWatch receives EC2 CPU metrics.

**Actual Result:** Successful.

### Test Case 2: High CPU Detection

**Objective:** Verify that CloudWatch detects CPU utilization above 70%.

**Procedure:**

Execute the following command on EC2:

```bash
stress-ng --cpu 2 --timeout 360s
```

**Expected Result:**

- CPU utilization increases.
- CloudWatch detects the threshold breach.
- Alarm changes from OK to ALARM.

**Actual Result:** Successful. The alarm entered ALARM state.

### Test Case 3: SNS Email Notification

**Objective:** Verify email notifications when the alarm is triggered.

**Procedure:**

1. Create an SNS topic.
2. Subscribe an email address.
3. Confirm the email subscription.
4. Configure the CloudWatch alarm to publish notifications.

**Expected Result:** An email notification is received when the alarm enters ALARM.

**Actual Result:** Successful. Email notification received.

### Test Case 4: AWS Lambda Invocation

**Objective:** Verify automatic Lambda invocation by CloudWatch.

**Procedure:**

1. Create the Lambda function.
2. Configure its execution IAM role.
3. Allow CloudWatch to invoke Lambda.
4. Trigger the CloudWatch alarm.

**Expected Result:** Lambda receives the alarm event and processes its state.

**Actual Result:** Successful. Lambda execution completed without errors.

### Test Case 5: Systems Manager Command Execution

**Objective:** Verify that Lambda can remotely execute commands on EC2.

**Procedure:**

1. Configure the EC2 IAM role.
2. Enable Systems Manager Agent.
3. Verify the EC2 managed instance is online.
4. Configure Lambda with `ssm:SendCommand` permission.
5. Send the Apache recovery command.

**Expected Result:** Systems Manager successfully executes the command on EC2.

**Actual Result:** Successful. Run Command completed with zero errors.

### Test Case 6: Apache Service Recovery

**Objective:** Verify automated Apache service restart.

**Commands executed:**

```bash
systemctl restart httpd
systemctl is-active httpd
```

**Expected Result:**

```text
active
```

**Actual Result:** Successful. Apache returned active after the recovery command.

### Test Case 7: Alarm State Recovery

**Objective:** Verify that CloudWatch returns to OK after CPU utilization decreases.

**Procedure:**

1. Stop the CPU stress process.
2. Allow CPU utilization to decrease.
3. Wait for the next CloudWatch evaluation.
4. Check the alarm state.

**Expected Result:** CloudWatch transitions from ALARM to OK.

**Actual Result:** Successful. Alarm returned to OK.

## 4. Final Test Results

| Test                    | Expected Result      | Status |
| ----------------------- | -------------------- | ------ |
| EC2 monitoring          | CPU metrics received | PASS   |
| CPU threshold detection | ALARM triggered      | PASS   |
| SNS notification        | Email received       | PASS   |
| Lambda invocation       | Function executed    | PASS   |
| SSM execution           | Command successful   | PASS   |
| Apache recovery         | Service active       | PASS   |
| Alarm recovery          | State returned to OK | PASS   |

## 5. Final Architecture Workflow

1. EC2 generates CPU utilization metrics.
2. CloudWatch monitors CPU usage.
3. CPU utilization crosses the 70% threshold.
4. CloudWatch alarm changes to ALARM.
5. SNS sends an email notification.
6. CloudWatch invokes AWS Lambda.
7. Lambda sends an SSM Run Command.
8. Systems Manager executes the Apache restart command.
9. Apache service returns active.
10. After CPU utilization decreases, CloudWatch returns to OK.

## 6. Conclusion

The AWS Automated Infrastructure Monitoring & Self-Healing System was successfully implemented and tested.

The project demonstrates how AWS monitoring, alerting, serverless automation, IAM permissions, and Systems Manager can work together to automate infrastructure recovery.

The complete workflow was verified using a controlled CPU-load test.

## 7. Future Enhancements

- Add recovery execution notifications through SNS.
- Implement memory and disk utilization monitoring.
- Add automated infrastructure provisioning using Terraform.
- Integrate CI/CD pipelines.
- Build a centralized monitoring dashboard.
- Implement more advanced recovery and failure-handling logic.

---

**Project Name:** AWS Automated Infrastructure Monitoring & Self-Healing System

**Technologies:** AWS, Python, Linux, EC2, CloudWatch, Lambda, SNS, IAM, Systems Manager.
