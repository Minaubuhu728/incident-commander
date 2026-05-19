"""Agent Pipeline - Orchestrates the 5-agent incident response flow."""

import structlog
from datetime import datetime

from src.agents.detect_agent import DetectAgent
from src.agents.triage_agent import TriageAgent
from src.agents.investigate_agent import InvestigateAgent
from src.agents.remediate_agent import RemediateAgent
from src.agents.postmortem_agent import PostMortemAgent

logger = structlog.get_logger()


class AgentPipeline:
    """Orchestrates the sequential execution of all 5 agents."""
    
    def __init__(self):
        self.detect = DetectAgent()
        self.triage = TriageAgent()
        self.investigate = InvestigateAgent()
        self.remediate = RemediateAgent()
        self.postmortem = PostMortemAgent()
    
    async def execute(self, incident_data: dict) -> dict:
        """Run the full agent pipeline on an incident."""
        total_tokens = 0
        results = {"agents": {}}
        
        logger.info("pipeline_started", incident_id=incident_data.get("id"))
        
        # Stage 1: Detect
        detect_result = await self.detect.execute(incident_data)
        incident_data["detect_result"] = detect_result
        results["agents"]["detect"] = detect_result
        total_tokens += detect_result.get("tokens_used", 0)
        
        # Stage 2: Triage
        triage_result = await self.triage.execute(incident_data)
        incident_data["triage_result"] = triage_result
        results["agents"]["triage"] = triage_result
        total_tokens += triage_result.get("tokens_used", 0)
        
        # Stage 3: Investigate
        investigate_result = await self.investigate.execute(incident_data)
        incident_data["investigate_result"] = investigate_result
        results["agents"]["investigate"] = investigate_result
        total_tokens += investigate_result.get("tokens_used", 0)
        
        # Stage 4: Remediate
        remediate_result = await self.remediate.execute(incident_data)
        incident_data["remediate_result"] = remediate_result
        results["agents"]["remediate"] = remediate_result
        total_tokens += remediate_result.get("tokens_used", 0)
        
        # Stage 5: PostMortem
        postmortem_result = await self.postmortem.execute(incident_data)
        incident_data["postmortem_result"] = postmortem_result
        results["agents"]["postmortem"] = postmortem_result
        total_tokens += postmortem_result.get("tokens_used", 0)
        
        results["total_tokens"] = total_tokens
        results["pipeline_completed_at"] = datetime.utcnow().isoformat()
        
        logger.info("pipeline_completed", total_tokens=total_tokens)
        return results
    
    async def close(self):
        await self.detect.close()
        await self.triage.close()
        await self.investigate.close()
        await self.remediate.close()
        await self.postmortem.close()
