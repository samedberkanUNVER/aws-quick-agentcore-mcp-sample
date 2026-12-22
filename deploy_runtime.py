"""Runtime'ı, Quick'in göndereceği JWT'yi doğrulayacak şekilde kurar."""
import os

import boto3


def runtime_config(image: str, role_arn: str, discovery_url: str, client_id: str) -> dict:
    return dict(
        agentRuntimeName="sirket_asistani",
        agentRuntimeArtifact={"containerConfiguration": {"containerUri": image}},
        roleArn=role_arn,
        networkConfiguration={"networkMode": "PUBLIC"},
        protocolConfiguration={"serverProtocol": "MCP"},
        authorizerConfiguration={
            "customJWTAuthorizer": {
                "discoveryUrl": discovery_url,
                "allowedClients": [client_id],
            }
        },
    )


if __name__ == "__main__":
    control = boto3.client("bedrock-agentcore-control")
    response = control.create_agent_runtime(**runtime_config(
        os.environ["IMAGE_URI"], os.environ["ROLE_ARN"], os.environ["DISCOVERY_URL"], os.environ["CLIENT_ID"]))
    print(response["agentRuntimeArn"])
