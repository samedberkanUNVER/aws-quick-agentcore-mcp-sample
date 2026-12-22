"""AWS hesabı gerekmez: sunucu yerelde açılır, boto3 istekleri şemaya karşı doğrulanır."""
import asyncio
import os
import subprocess
import sys
import time
import urllib.request

import boto3
from botocore.validate import ParamValidator

import deploy_runtime
import links
import online_eval

FAKE = dict(region_name="eu-central-1", aws_access_key_id="x", aws_secret_access_key="x")
ROLE = "arn:aws:iam::111122223333:role/Ornek"


def validate(operation: str, params: dict) -> None:
    model = boto3.client("bedrock-agentcore-control", **FAKE).meta.service_model.operation_model(operation)
    report = ParamValidator().validate(params, model.input_shape)
    assert not report.has_errors(), report.generate_report()


def test_requests():
    validate("CreateAgentRuntime", deploy_runtime.runtime_config(
        "111122223333.dkr.ecr.eu-central-1.amazonaws.com/ornek:1", ROLE,
        "https://idp.example.com/.well-known/openid-configuration", "istemci"))
    validate("CreateOnlineEvaluationConfig", online_eval.eval_config(
        "sirket_asistani", "/aws/bedrock-agentcore/runtimes/sirket_asistani-abc-DEFAULT", ROLE))


def test_links():
    out = links.finalize("Taslak: drafts/2026/8D_1.xlsx hazır.", lambda key: f"https://s3/{key}?imza=uzun")
    assert out == "Taslak: https://s3/drafts/2026/8D_1.xlsx?imza=uzun hazır."


def test_server():
    env = {**os.environ, "PORT": "8765"}
    process = subprocess.Popen([sys.executable, "server.py"], env=env, stdout=subprocess.PIPE, text=True)
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen("http://127.0.0.1:8765/mcp", timeout=1)
            except urllib.error.HTTPError:
                break
            except Exception:
                time.sleep(0.2)
        tool, text = asyncio.run(call())
        assert tool.annotations.read_only_hint is True
        assert "2026" in text
    finally:
        process.terminate()
    assert '"event": "invoke_done"' in process.stdout.read()


async def call():
    from mcp import Client

    async with Client("http://127.0.0.1:8765/mcp") as client:
        tools = await client.list_tools()
        result = await client.call_tool("sirkete_sor", {"question": "2026 Ocak net satış nedir?"})
        return tools.tools[0], result.content[0].text
