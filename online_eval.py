"""Canlı oturumların bir kısmını hazır evaluator'larla puanlatır."""
import os

import boto3


def eval_config(agent_name: str, log_group: str, role_arn: str) -> dict:
    return dict(
        onlineEvaluationConfigName=f"{agent_name}_eval",
        rule={"samplingConfig": {"samplingPercentage": 20.0}},
        dataSourceConfig={"cloudWatchLogs": {
            "logGroupNames": [log_group],
            "serviceNames": [f"{agent_name}.DEFAULT"],
        }},
        evaluators=[
            {"evaluatorId": "Builtin.GoalSuccessRate"},
            {"evaluatorId": "Builtin.Correctness"},
            {"evaluatorId": "Builtin.Faithfulness"},
            {"evaluatorId": "Builtin.ToolSelectionAccuracy"},
        ],
        evaluationExecutionRoleArn=role_arn,
        enableOnCreate=True,
    )


if __name__ == "__main__":
    control = boto3.client("bedrock-agentcore-control")
    response = control.create_online_evaluation_config(
        **eval_config(os.environ["AGENT_NAME"], os.environ["LOG_GROUP"], os.environ["EVAL_ROLE_ARN"]))
    print(response["onlineEvaluationConfigId"])
