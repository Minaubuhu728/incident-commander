"""Investigate Agent - Deep analysis of logs, traces, and metrics."""

from src.agents.base import BaseAgent

INVESTIGATE_SYSTEM_PROMPT = """You are an expert incident investigation agent.
Your job is to perform deep analysis to find the root cause.

You must:
1. Analyze provided logs for error patterns
2. Correlate with recent deployments/changes
3. Check metric anomalies
4. Identify contributing factors

Respond in JSON format with:
- root_cause_confirmed: boolean
- root_cause_detail: detailed explanation
- evidence: list of evidence found
- contributing_factors: list of factors
- recent_changes: any correlated changes
- recommended_fixes: list of specific fixes"""


class InvestigateAgent(BaseAgent):
    agent_name = "investigate"
    
    async def execute(self, incident_data: dict) -> dict:
        triage_result = incident_data.get("triage_result", {})
        
        prompt = f"""Investigate this incident deeply:

Title: {incident_data.get('title', 'N/A')}
Root Cause Hypothesis: {triage_result.get('root_cause_hypothesis', 'Unknown')}
Blast Radius: {triage_result.get('blast_radius', 'Unknown')}
Logs Available: {incident_data.get('logs_summary', 'No logs provided')}
Recent Changes: {incident_data.get('recent_changes', 'No changes recorded')}
Metrics: {incident_data.get('metrics_summary', 'No metrics provided')}

Provide your investigation findings in JSON format."""
        
        result = await self.call_mimo(prompt, INVESTIGATE_SYSTEM_PROMPT, max_tokens=3000)
        return {
            "investigation": result["content"],
            "tokens_used": result["tokens"],
            "execution_time_ms": result["execution_time_ms"],
            "model": result["model"],
        }
