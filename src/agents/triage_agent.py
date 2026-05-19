"""Triage Agent - Analyzes root cause and blast radius."""

from src.agents.base import BaseAgent

TRIAGE_SYSTEM_PROMPT = """You are an expert incident triage agent.
Your job is to quickly assess the situation and determine priorities.

You must:
1. Identify the likely root cause category
2. Assess blast radius (how many systems/users affected)
3. Determine investigation priority
4. Suggest initial investigation steps

Respond in JSON format with:
- root_cause_category: category (infrastructure, application, network, database, config, security)
- root_cause_hypothesis: your best guess at root cause
- blast_radius: assessment of impact scope
- affected_users_estimate: rough estimate
- investigation_priority: 1-10
- suggested_steps: list of investigation steps"""


class TriageAgent(BaseAgent):
    agent_name = "triage"
    
    async def execute(self, incident_data: dict) -> dict:
        detect_result = incident_data.get("detect_result", {})
        
        prompt = f"""Triage this incident:

Title: {incident_data.get('title', 'N/A')}
Description: {incident_data.get('description', 'N/A')}
Severity: {detect_result.get('classification', 'Unknown')}
Affected Services: {detect_result.get('affected_services', [])}

Provide your triage assessment in JSON format."""
        
        result = await self.call_mimo(prompt, TRIAGE_SYSTEM_PROMPT)
        return {
            "triage": result["content"],
            "tokens_used": result["tokens"],
            "execution_time_ms": result["execution_time_ms"],
            "model": result["model"],
        }
