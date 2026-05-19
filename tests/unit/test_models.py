"""Unit tests for database models."""

import pytest
from datetime import datetime

from src.models.incident import Incident, IncidentStatus, IncidentSeverity


def test_incident_creation():
    incident = Incident(
        title="Test Incident",
        description="Test description",
        severity=IncidentSeverity.P1,
        status=IncidentStatus.DETECTING,
        source="test",
    )
    assert incident.title == "Test Incident"
    assert incident.severity == IncidentSeverity.P1
    assert incident.status == IncidentStatus.DETECTING


def test_incident_severity_enum():
    assert IncidentSeverity.P0.value == "P0"
    assert IncidentSeverity.P1.value == "P1"
    assert IncidentSeverity.P2.value == "P2"


def test_incident_status_enum():
    assert IncidentStatus.DETECTING.value == "detecting"
    assert IncidentStatus.RESOLVED.value == "resolved"
