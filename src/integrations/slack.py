"""Slack notification integration."""

import httpx
from src.core.config import settings


async def send_slack_notification(message: str, channel: str = "#incidents"):
    if not settings.slack_webhook_url:
        return
    
    async with httpx.AsyncClient() as client:
        await client.post(
            settings.slack_webhook_url,
            json={"channel": channel, "text": message},
        )
