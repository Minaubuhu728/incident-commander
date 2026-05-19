"""Incident API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List, Optional
from datetime import datetime, timedelta

from src.core.database import get_db
from src.models.incident import Incident, IncidentStatus, IncidentSeverity
from src.agents.pipeline import AgentPipeline

router = APIRouter(prefix="/api/incidents", tags=["incidents"])


@router.get("/")
async def list_incidents(
    status: Optional[IncidentStatus] = None,
    severity: Optional[IncidentSeverity] = None,
    limit: int = Query(50, le=200),
    offset: int = 0,
    db: AsyncSession = Depends(get_db),
):
    query = select(Incident).order_by(Incident.detected_at.desc())
    if status:
        query = query.where(Incident.status == status)
    if severity:
        query = query.where(Incident.severity == severity)
    query = query.offset(offset).limit(limit)
    result = await db.execute(query)
    return {"incidents": result.scalars().all(), "total": await _count_incidents(db, status, severity)}


@router.get("/{incident_id}")
async def get_incident(incident_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Incident).where(Incident.id == incident_id))
    incident = result.scalar_one_or_none()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


@router.post("/")
async def create_incident(data: dict, db: AsyncSession = Depends(get_db)):
    incident = Incident(
        title=data.get("title", "Untitled Incident"),
        description=data.get("description", ""),
        source=data.get("source", "manual"),
        severity=IncidentSeverity(data.get("severity", "P2")),
    )
    db.add(incident)
    await db.flush()
    
    # Run agent pipeline
    pipeline = AgentPipeline()
    try:
        pipeline_result = await pipeline.execute({
            "id": incident.id,
            "title": incident.title,
            "description": incident.description,
            "severity": incident.severity.value,
        })
        incident.status = IncidentStatus.RESOLVED
        incident.resolved_at = datetime.utcnow()
    finally:
        await pipeline.close()
    
    return {"incident": incident, "pipeline_result": pipeline_result}


@router.get("/stats/overview")
async def get_stats(db: AsyncSession = Depends(get_db)):
    total = await db.execute(select(func.count(Incident.id)))
    active = await db.execute(
        select(func.count(Incident.id)).where(Incident.status != IncidentStatus.RESOLVED)
    )
    avg_mttr = await db.execute(select(func.avg(Incident.mttr_minutes)))
    
    return {
        "total_incidents": total.scalar(),
        "active_incidents": active.scalar(),
        "avg_mttr_minutes": round(avg_mttr.scalar() or 0, 1),
    }


async def _count_incidents(db, status, severity):
    query = select(func.count(Incident.id))
    if status:
        query = query.where(Incident.status == status)
    if severity:
        query = query.where(Incident.severity == severity)
    result = await db.execute(query)
    return result.scalar()
