"""PostMortem Agent - Generates incident reports and action items."""

from src.agents.base import BaseAgent

POSTMORTEM_SYSTEM_PROMPT = """You are an expert post-mortem agent.
Your job is to create comprehensive incident reports.

You must:
1. Create a clear timeline of events
2. Summarize root cause analysis
3. List all action items with priorities
4. Calculate key metrics (MTTR, impact)

Respond in JSON format with:
- timeline: list of {timestamp, event} objects
- summary: executive summary (2-3 sentences)
- root_cause: final root cause statement
- impact_summary: total impact description
- action_items: list of {title, description, priority, category, assignee_suggestion}
- lessons_learned: key takeaways
- metrics: {mttr_minutes, severity, affected_users, incidents_preventable} """


class PostMortemAgent(BaseAgent):
    agent_name = "postmortem"
    
    async def execute(self, incident_data: dict) -> dict:
        prompt = f"""Generate post-mortem report:

Title: {incident_data.get('title', 'N/A')}
Severity: {incident_data.get('severity', 'P2')}
Detected At: {incident_data.get('detected_at', 'N/A')}
Resolved At: {incident_data.get('resolved_at', 'N/A')}

Detection Result: {incident_data.get('detect_result', {})}
Triage Result: {incident_data.get('triage_result', {})}
Investigation Result: {incident_data.get('investigate_result', {})}
Remediation Result: {incident_data.get('remediate_result', {})}

Generate a comprehensive post-mortem report in JSON format."""
        
        result = await self.call_mimo(prompt, POSTMORTEM_SYSTEM_PROMPT, max_tokens=4000)
        return {
            "postmortem": result["content"],
            "tokens_used": result["tokens"],
            "execution_time_ms": result["execution_time_ms"],
            "model": result["model"],
        }
