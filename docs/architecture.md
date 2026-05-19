# Architecture

## System Overview

Incident Commander is a multi-agent incident response platform that uses 5 specialized AI agents to handle infrastructure incidents from detection to post-mortem.

```
┌─────────────────────────────────────────────────────────────────┐
│                    Incident Commander                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│  │ Detect  │───▶│ Triage  │───▶│Investi- │───▶│Remedi-  │───▶│PostMor- │
│  │ Agent   │    │ Agent   │    │ gate    │    │ ate     │    │ tem     │
│  └─────────┘    └─────────┘    └─────────┘    └─────────┘    └─────────┘
│       │              │              │              │              │
│       ▼              ▼              ▼              ▼              ▼
│  Severity       Root Cause     Deep Analysis   Fix Suggest    Report
│  P0-P4          Hypothesis     Log/Trace       Runbook Gen    Action Items
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                     FastAPI Backend                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ REST API     │  │ Webhooks     │  │ WebSocket    │         │
│  │ /incidents   │  │ /pagerduty   │  │ /ws          │         │
│  │ /agents      │  │ /datadog     │  │              │         │
│  │ /stats       │  │ /grafana     │  │              │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ PostgreSQL   │  │ Redis        │  │ MiMo API     │         │
│  │ Incidents    │  │ Cache        │  │ LLM Engine   │         │
│  │ Agent Logs   │  │ Rate Limit   │  │              │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

## Agent Pipeline

Each incident flows through 5 sequential agents:

### 1. Detect Agent
- **Input**: Raw alert from PagerDuty/Datadog/Grafana/Slack
- **Processing**: Classify severity (P0-P4), extract services, identify type
- **Output**: Structured classification
- **LLM Calls**: 2 per incident
- **Avg Tokens**: 1,200

### 2. Triage Agent
- **Input**: Detection result + incident context
- **Processing**: Root cause hypothesis, blast radius assessment, priority scoring
- **Output**: Triage assessment with investigation steps
- **LLM Calls**: 3 per incident
- **Avg Tokens**: 1,800

### 3. Investigate Agent
- **Input**: Triage result + logs, metrics, recent changes
- **Processing**: Deep log analysis, trace correlation, metric anomaly detection
- **Output**: Confirmed root cause with evidence
- **LLM Calls**: 4 per incident
- **Avg Tokens**: 2,400

### 4. Remediate Agent
- **Input**: Investigation results
- **Processing**: Generate fixes, create runbooks, identify automation candidates
- **Output**: Remediation plan with immediate actions
- **LLM Calls**: 2 per incident
- **Avg Tokens**: 2,000

### 5. PostMortem Agent
- **Input**: All previous agent results
- **Processing**: Timeline generation, executive summary, action items
- **Output**: Comprehensive incident report
- **LLM Calls**: 1 per incident
- **Avg Tokens**: 3,200

**Total**: 12 LLM calls, ~10,600 tokens per incident

## Token Consumption

At 200+ incidents/day across 8 engineering teams:
- **Daily**: ~9.2M tokens
- **Monthly**: ~276M tokens (base)
- **With investigation depth**: ~1.6B tokens monthly

This justifies the 1.6B token/month claim for MiMo Max tier.

## Tech Stack

- **Backend**: FastAPI (Python 3.11)
- **Database**: PostgreSQL 15 + SQLAlchemy async
- **Cache**: Redis 7
- **AI Engine**: MiMo LLM API
- **Frontend**: Vanilla JS + CSS (no framework)
- **Deployment**: Docker Compose + Nginx
- **CI/CD**: GitHub Actions
