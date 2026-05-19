"""Unit tests for AI agents."""

import pytest
from unittest.mock import AsyncMock, patch

from src.agents.detect_agent import DetectAgent
from src.agents.triage_agent import TriageAgent


@pytest.fixture
def mock_mimo_response():
    return {
        "content": "{\"severity\": \"P1\", \"affected_services\": [\"api-gateway\"]}",
        "tokens": 1200,
        "execution_time_ms": 850,
        "model": "mimo-7b",
    }


@pytest.mark.asyncio
async def test_detect_agent(mock_mimo_response):
    agent = DetectAgent()
    with patch.object(agent, "call_mimo", return_value=mock_mimo_response):
        result = await agent.execute({
            "title": "Test incident",
            "description": "Test description",
            "source": "test",
        })
        assert "classification" in result
        assert result["tokens_used"] == 1200


@pytest.mark.asyncio
async def test_triage_agent(mock_mimo_response):
    agent = TriageAgent()
    with patch.object(agent, "call_mimo", return_value=mock_mimo_response):
        result = await agent.execute({
            "title": "Test incident",
            "description": "Test description",
            "detect_result": {"classification": "P1"},
        })
        assert "triage" in result
