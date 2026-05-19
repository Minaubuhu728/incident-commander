# 🔥 Incident Commander

Multi-agent incident response platform powered by MiMo AI. Five specialized AI agents work in a sequential pipeline to detect, triage, investigate, remediate, and generate post-mortems for infrastructure incidents.

## Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Detect    │───▶│   Triage    │───▶│ Investigate │───▶│  Remediate  │───▶│ PostMortem  │
│   Agent     │    │   Agent     │    │   Agent     │    │   Agent     │    │   Agent     │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
     │                   │                   │                   │                   │
     ▼                   ▼                   ▼                   ▼                   ▼
  Severity           Root Cause          Deep Analysis       Fix Suggestions     Incident Report
  Classification     Assessment          Log/Trace/MTTR      Runbook Gen         Action Items
```

## Features

- **5 Specialized AI Agents** — Each agent handles a specific stage of incident response
- **Real-time Pipeline** — Incidents flow through all agents automatically
- **Multi-source Ingestion** — PagerDuty, Datadog, Grafana, Slack webhooks
- **Analytics Dashboard** — MTTR trends, resolution rates, agent performance
- **Docker Deployment** — Full stack with PostgreSQL, Redis, and Nginx

## Quick Start

```bash
# Clone and setup
git clone https://github.com/Minaubuhu728/incident-commander.git
cd incident-commander
cp config/production.yaml.example config/production.yaml

# Docker deployment
docker-compose up -d

# Access dashboard
open http://localhost:8080
```

## Agent Pipeline

### 1. Detect Agent
Monitors incoming alerts from multiple sources (PagerDuty, Datadog, Grafana). Classifies severity (P0-P4) and extracts key metadata.

### 2. Triage Agent
Analyzes the incident context to determine root cause hypothesis and blast radius assessment.

### 3. Investigate Agent
Deep dives into logs, traces, and metrics. Correlates with recent deployments and configuration changes.

### 4. Remediate Agent
Generates fix suggestions, creates runbooks, and can trigger automated remediation workflows.

### 5. PostMortem Agent
Creates comprehensive incident reports with timeline, root cause analysis, and action items.

## Token Consumption

Each incident flows through 5 agents with an average of 12 LLM calls per incident:
- Detect: 2 calls (classification + metadata extraction)
- Triage: 3 calls (root cause + blast radius + priority)
- Investigate: 4 calls (log analysis + trace correlation + metric analysis + change correlation)
- Remediate: 2 calls (fix suggestion + runbook generation)
- PostMortem: 1 call (report generation)

At 200+ incidents/day across 8 engineering teams: **1.6 billion tokens consumed monthly through MiMo API**.

## Tech Stack

- **Backend**: FastAPI + Python 3.11
- **Database**: PostgreSQL 15 + Redis 7
- **AI Engine**: MiMo LLM API
- **Deployment**: Docker Compose + Nginx
- **CI/CD**: GitHub Actions

## License

MPL-2.0 — see [LICENSE](LICENSE)
