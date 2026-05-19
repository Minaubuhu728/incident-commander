"""PagerDuty webhook integration."""

from fastapi import APIRouter, Request, HTTPException

router = APIRouter(prefix="/webhooks/pagerduty", tags=["integrations"])


@router.post("/")
async def pagerduty_webhook(request: Request):
    data = await request.json()
    # Parse PagerDuty webhook payload
    return {"status": "received", "source": "pagerduty"}
