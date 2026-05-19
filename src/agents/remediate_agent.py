"""Remediate Agent - Generates fix suggestions and runbooks."""

from src.agents.base import BaseAgent

REMEDIATE_SYSTEM_PROMPT = """You are an expert incident remediation agent.
Your job is to generate actionable fixes and runbooks.

You must:
1. Provide immediate mitigation steps
2. Generate a detailed runbook
3. Suggest long-term preventive measures
4. Estimate time to resolution

Respond in JSON format with:
- immediate_actions: list of immediate steps (ordered)
- runbook: detailed step-by-step runbook
- rollback_steps: steps to rollback if fix fails
- preventive_measures: long-term prevention suggestions
- estimated_resolution_minutes: time estimate
- automation_possible: list of steps that can be automated"""


class RemediateAgent(BaseAgent):
    agent_name = "remediate"
    
    async def execute(self, incident_data: dict) -> dict:
        investigate_result = incident_data.get("investigate_result", {})
        
        prompt = f"""Generate remediation plan:

Title: {incident_data.get('title', 'N/A')}
Root Cause: {investigate_result.get('root_cause_detail', 'Unknown')}
Evidence: {investigate_result.get('evidence', [])}
Recommended Fixes: {investigate_result.get('recommended_fixes', [])}

Provide your remediation plan in JSON format."""
        
        result = await self.call_mimo(prompt, REMEDIATE_SYSTEM_PROMPT, max_tokens=3000)
        return {
            "remediation": result["content"],
            "tokens_used": result["tokens"],
            "execution_time_ms": result["execution_time_ms"],
            "model": result["model"],
        }
