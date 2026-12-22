"""Quick'in gördüğü tek araç. AgentCore Runtime, MCP sunucusunu 0.0.0.0:8000/mcp adresinde bekler."""
import json
import os
import time

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

server = MCPServer("sirket-asistani")

DESCRIPTION = """Şirketin finans, CRM, taşıma ve depo verisine Türkçe soru sorar.
Kullanıcının sorusunu kısaltmadan, olduğu gibi gönder.
Bu araç önceki mesajları hatırlamaz, gereken bilgiyi her seferinde yeniden yaz.
Cevaptaki sayıları ve linkleri değiştirmeden aktar."""


def run_agent(question: str) -> str:
    """Kendi agent'ınız burada çalışır (Strands, LangGraph...). Örnekte sabit cevap döner."""
    return f"Örnek cevap: {question}"


@server.tool(
    description=DESCRIPTION,
    annotations=ToolAnnotations(title="Şirket asistanı", readOnlyHint=True),
)
def sirkete_sor(question: str) -> str:
    start = time.perf_counter()
    status = "error"
    try:
        answer = run_agent(question)
        status = "ok"
        return answer
    finally:
        # Tek satır JSON: CloudWatch panoları ve Athena aynı satırı okur
        print(json.dumps({
            "event": "invoke_done",
            "agent": "master",
            "status": status,
            "latency_ms": round((time.perf_counter() - start) * 1000),
        }), flush=True)


if __name__ == "__main__":
    server.run("streamable-http", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")), stateless_http=True)
