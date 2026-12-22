-- Son 30 günün en yavaş 50 sorusu (Athena)
SELECT time, agent, latency_ms, llm_ms, tool_count
FROM agentcore.agent_logs
WHERE event = 'invoke_done'
  AND status = 'ok'
  AND dt >= date_format(current_date - interval '30' day, '%Y-%m-%d')
ORDER BY latency_ms DESC
LIMIT 50;
