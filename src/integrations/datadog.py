"""Datadog webhook integration."""

from fastapi import APIRouter, Request

router = APIRouter(prefix="/webhooks/datadog", tags=["integrations"])


@router.post("/")
async def datadog_webhook(request: Request):
    data = await request.json()
    return {"status": "received", "source": "datadog"}
