"""Agent execution log model."""

from datetime import datetime
from enum import Enum as PyEnum
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from src.core.database import Base


class AgentType(str, PyEnum):
    DETECT = "detect"
    TRIAGE = "triage"
    INVESTIGATE = "investigate"
    REMEDIATE = "remediate"
    POSTMORTEM = "postmortem"


class AgentLog(Base):
    __tablename__ = "agent_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    incident_id = Column(Integer, ForeignKey("incidents.id"), nullable=False)
    agent_type = Column(Enum(AgentType), nullable=False)
    
    # Execution details
    input_data = Column(JSON)
    output_data = Column(JSON)
    tokens_used = Column(Integer, default=0)
    execution_time_ms = Column(Float)
    model_used = Column(String(100))
    
    # Status
    status = Column(String(50), default="running")  # running, completed, failed
    error_message = Column(Text)
    
    # Timestamps
    started_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)
    
    # Relationships
    incident = relationship("Incident", back_populates="agent_logs")
