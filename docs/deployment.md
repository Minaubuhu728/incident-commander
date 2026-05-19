# Deployment Guide

## Docker Compose (Recommended)

### Prerequisites
- Docker 20.10+
- Docker Compose v2.0+

### Quick Start
```bash
# Clone repository
git clone https://github.com/Minaubuhu728/incident-commander.git
cd incident-commander

# Create environment file
cp config/production.yaml.example .env
# Edit .env with your MiMo API key

# Start services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f app
```

### Access
- Dashboard: http://localhost:80
- API: http://localhost:8080
- Database: localhost:5432
- Redis: localhost:6379

## Manual Installation

### Prerequisites
- Python 3.11+
- PostgreSQL 15+
- Redis 7+

### Steps
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database
createdb incident_commander

# Configure environment
export IC_DATABASE_URL="postgresql+asyncpg://user:pass@localhost/incident_commander"
export IC_REDIS_URL="redis://localhost:6379/0"
export IC_MIMO_API_KEY="your-api-key"

# Run migrations
alembic upgrade head

# Start server
uvicorn src.main:app --host 0.0.0.0 --port 8080
```

## Production Considerations

### Database
- Use connection pooling (pgbouncer)
- Enable WAL archiving for backups
- Monitor connection count

### Redis
- Configure maxmemory policy
- Enable persistence (AOF)
- Monitor memory usage

### Scaling
- Use multiple worker processes
- Consider horizontal scaling with load balancer
- Monitor MiMo API rate limits

### Security
- Use HTTPS (TLS termination at Nginx)
- Rotate API keys regularly
- Enable rate limiting
- Monitor for suspicious activity
