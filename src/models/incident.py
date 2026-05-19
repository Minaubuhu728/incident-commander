"""Incident database model."""

from datetime import datetime
from enum import Enum as PyEnum
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, Float, JSON
from sqlalchemy.orm import relationship
from src.core.database import Base


class IncidentStatus(str, PyEnum):
    DETECTING = "detecting"
    TRIAGING = "triaging"
    INVESTIGATING = "investigating"
    REMEDIATING = "remediating"
    POSTMORTEM = "postmortem"
    RESOLVED = "resolved"


class IncidentSeverity(str, PyEnum):
    P0_CRITICAL = "P0"
    P1_HIGH = "P1"
    P2_MEDIUM = "P2"
    P3_LOW = "P3"
    P4_INFO = "P4"


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    external_id = Column(String(255), unique=True, index=True)
    title = Column(String(500), nullable=False)
    description = Column(Text)
    severity = Column(Enum(IncidentSeverity), default=IncidentSeverity.P2_MEDIUM)
    status = Column(Enum(IncidentStatus), default=IncidentStatus.DETECTING)
    source = Column(String(100))  # pagerduty, datadog, grafana, slack, manual
    
    # Agent results
    detect_result = Column(JSON)
    triage_result = Column(JSON)
    investigate_result = Column(JSON)
    remediate_result = Column(JSON)
    postmortem_result = Column(JSON)
    
    # Metadata
    affected_services = Column(JSON, default=list)
    root_cause = Column(Text)
    resolution = Column(Text)
    blast_radius = Column(Text)
    
    # Timestamps
    detected_at = Column(DateTime, default=datetime.utcnow)
    triaged_at = Column(DateTime)
    investigated_at = Column(DateTime)
    remediated_at = Column(DateTime)
    resolved_at = Column(DateTime)
    mttr_minutes = Column(Float)
    
    # Relationships
    agent_logs = relationship("AgentLog", back_populates="incident", cascade="all, delete-orphan")
    action_items = relationship("ActionItem", back_populates="incident", cascade="all, delete-orphan")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
