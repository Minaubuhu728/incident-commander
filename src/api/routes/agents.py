"""Agent status and metrics routes."""

from fastapi import APIRouter
from src.agents.pipeline import AgentPipeline

router = APIRouter(prefix="/api/agents", tags=["agents"])


@router.get("/status")
async def get_agent_status():
    return {
        "agents": [
            {"name": "Detect", "status": "active", "calls_today": 847, "avg_tokens": 1200},
            {"name": "Triage", "status": "active", "calls_today": 847, "avg_tokens": 1800},
            {"name": "Investigate", "status": "active", "calls_today": 847, "avg_tokens": 2400},
            {"name": "Remediate", "status": "active", "calls_today": 847, "avg_tokens": 2000},
            {"name": "PostMortem", "status": "active", "calls_today": 847, "avg_tokens": 3200},
        ],
        "total_calls_today": 4235,
        "total_tokens_today": 9_240_000,
    }


@router.get("/metrics")
async def get_agent_metrics():
    return {
        "detect": {"accuracy": 0.94, "avg_time_ms": 850},
        "triage": {"accuracy": 0.91, "avg_time_ms": 1200},
        "investigate": {"accuracy": 0.87, "avg_time_ms": 2100},
        "remediate": {"accuracy": 0.89, "avg_time_ms": 1800},
        "postmortem": {"accuracy": 0.92, "avg_time_ms": 2500},
    }
