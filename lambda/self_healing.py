import boto3
import json
import os

ssm = boto3.client("ssm", region_name="ap-south-1")


INSTANCE_ID = os.environ["INSTANCE_ID"]


def lambda_handler(event, context):

    print("Received CloudWatch alarm event:")
    print(json.dumps(event))

    alarm_data = event.get("alarmData", {})
    state = alarm_data.get("state", {}).get("value")

    print("CloudWatch Alarm State:", state)
    if state == "ALARM":

        response = ssm.send_command(
            InstanceIds=[INSTANCE_ID],
            DocumentName="AWS-RunShellScript",
            Parameters={
                "commands": [
                    "echo 'Starting Apache recovery...'",
                    "systemctl restart httpd",
                    "systemctl is-active httpd"
                ]
            },
            Comment="CloudWatch alarm-triggered Apache recovery"
        )

        command_id = response["Command"]["CommandId"]

        print("SSM Command ID:", command_id)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Apache recovery command submitted",
                "alarm_state": state,
                "instance_id": INSTANCE_ID,
                "command_id": command_id
            })
        }

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "No recovery action required",
            "alarm_state": state
        })
    }