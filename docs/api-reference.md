# API Reference

## Base URL
```
http://localhost:8080
```

## Authentication
All API endpoints require Bearer token authentication:
```
Authorization: Bearer <your-token>
```

## Endpoints

### Incidents

#### List Incidents
```http
GET /api/incidents
```

**Query Parameters:**
- `status` (optional): Filter by status (detecting, triaging, investigating, remediating, postmortem, resolved)
- `severity` (optional): Filter by severity (P0, P1, P2, P3, P4)
- `limit` (optional): Number of results (default: 50, max: 200)
- `offset` (optional): Pagination offset

**Response:**
```json
{
  "incidents": [
    {
      "id": 1,
      "title": "Database primary node failure",
      "severity": "P0",
      "status": "investigating",
      "source": "pagerduty",
      "detected_at": "2024-01-15T14:32:15Z"
    }
  ],
  "total": 847
}
```

#### Get Incident
```http
GET /api/incidents/{id}
```

#### Create Incident
```http
POST /api/incidents
```

**Request Body:**
```json
{
  "title": "API Gateway 5xx spike",
  "description": "5xx error rate increased to 12%",
  "severity": "P1",
  "source": "manual"
}
```

#### Get Stats
```http
GET /api/incidents/stats/overview
```

**Response:**
```json
{
  "total_incidents": 12847,
  "active_incidents": 24,
  "avg_mttr_minutes": 18.5
}
```

### Agents

#### Get Agent Status
```http
GET /api/agents/status
```

#### Get Agent Metrics
```http
GET /api/agents/metrics
```

### Webhooks

#### PagerDuty
```http
POST /webhooks/pagerduty
```

#### Datadog
```http
POST /webhooks/datadog
```

#### Grafana
```http
POST /webhooks/grafana
```

### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```
