"""Grafana webhook integration."""

from fastapi import APIRouter, Request

router = APIRouter(prefix="/webhooks/grafana", tags=["integrations"])


@router.post("/")
async def grafana_webhook(request: Request):
    data = await request.json()
    return {"status": "received", "source": "grafana"}
