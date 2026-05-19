"""Action item model for post-mortem follow-ups."""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from src.core.database import Base


class ActionItem(Base):
    __tablename__ = "action_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    incident_id = Column(Integer, ForeignKey("incidents.id"), nullable=False)
    
    title = Column(String(500), nullable=False)
    description = Column(Text)
    assignee = Column(String(255))
    priority = Column(String(50), default="medium")  # low, medium, high, critical
    category = Column(String(100))  # prevention, monitoring, process, documentation
    
    completed = Column(Boolean, default=False)
    completed_at = Column(DateTime)
    due_date = Column(DateTime)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    incident = relationship("Incident", back_populates="action_items")
