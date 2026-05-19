"""Dashboard routes for serving the web UI."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

router = APIRouter(tags=["dashboard"])

templates = Jinja2Templates(directory=Path(__file__).parent.parent.parent / "dashboard" / "templates")


@router.get("/", response_class=HTMLResponse)
async def dashboard_home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@router.get("/incident/{incident_id}", response_class=HTMLResponse)
async def dashboard_incident(request: Request, incident_id: int):
    return templates.TemplateResponse("incident_detail.html", {"request": request, "incident_id": incident_id})


@router.get("/analytics", response_class=HTMLResponse)
async def dashboard_analytics(request: Request):
    return templates.TemplateResponse("analytics.html", {"request": request})


@router.get("/agents", response_class=HTMLResponse)
async def dashboard_agents(request: Request):
    return templates.TemplateResponse("agents.html", {"request": request})
