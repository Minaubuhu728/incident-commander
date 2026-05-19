"""Base agent class with MiMo LLM integration."""

import httpx
import time
import structlog
from abc import ABC, abstractmethod
from typing import Any, Optional
from datetime import datetime

from src.core.config import settings

logger = structlog.get_logger()


class BaseAgent(ABC):
    """Base class for all incident response agents."""
    
    agent_name: str = "base"
    
    def __init__(self):
        self.client = httpx.AsyncClient(timeout=30.0)
        self.api_url = settings.mimo_api_url
        self.api_key = settings.mimo_api_key
        self.model = settings.mimo_model
        self.total_tokens = 0
    
    async def call_mimo(self, prompt: str, system_prompt: str = "", max_tokens: int = 2048) -> dict:
        """Call MiMo LLM API and return response with token usage."""
        start_time = time.time()
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        try:
            response = await self.client.post(
                f"{self.api_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": self.model,
                    "messages": messages,
                    "max_tokens": max_tokens,
                    "temperature": settings.mimo_temperature,
                },
            )
            response.raise_for_status()
            data = response.json()
            
            execution_time = (time.time() - start_time) * 1000
            tokens = data.get("usage", {}).get("total_tokens", 0)
            self.total_tokens += tokens
            
            logger.info(
                "mimo_call_completed",
                agent=self.agent_name,
                tokens=tokens,
                execution_time_ms=round(execution_time, 2),
            )
            
            return {
                "content": data["choices"][0]["message"]["content"],
                "tokens": tokens,
                "execution_time_ms": round(execution_time, 2),
                "model": data.get("model", self.model),
            }
        except Exception as e:
            logger.error("mimo_call_failed", agent=self.agent_name, error=str(e))
            raise
    
    @abstractmethod
    async def execute(self, incident_data: dict) -> dict:
        """Execute the agent's task. Must be implemented by subclasses."""
        pass
    
    async def close(self):
        await self.client.aclose()
