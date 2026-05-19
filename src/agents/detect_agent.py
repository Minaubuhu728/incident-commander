"""Detect Agent - Classifies incident severity and extracts metadata."""

from src.agents.base import BaseAgent

DETECT_SYSTEM_PROMPT = """You are an expert incident detection agent for infrastructure monitoring.
Your job is to analyze incoming alerts and classify them accurately.

You must:
1. Classify severity (P0-P4) based on impact and urgency
2. Extract affected services and components
3. Identify the alert source and type
4. Determine if this is a new incident or related to an existing one

Respond in JSON format with these fields:
- severity: P0/P1/P2/P3/P4
- affected_services: list of service names
- incident_type: type of incident (outage, degradation, security, data, config)
- summary: one-line summary
- is_new_incident: boolean
- related_incident_id: null or ID if related"""


class DetectAgent(BaseAgent):
    agent_name = "detect"
    
    async def execute(self, incident_data: dict) -> dict:
        prompt = f"""Analyze this incoming alert and classify the incident:

Alert Source: {incident_data.get('source', 'unknown')}
Alert Title: {incident_data.get('title', 'N/A')}
Alert Description: {incident_data.get('description', 'N/A')}
Raw Payload: {incident_data.get('raw_payload', '{}')}

Provide your classification in JSON format."""
        
        result = await self.call_mimo(prompt, DETECT_SYSTEM_PROMPT)
        return {
            "classification": result["content"],
            "tokens_used": result["tokens"],
            "execution_time_ms": result["execution_time_ms"],
            "model": result["model"],
        }
