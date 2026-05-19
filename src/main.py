"""Main FastAPI application for Incident Commander."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from src.core.config import settings
from src.api.routes import incidents, agents, dashboard


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print(f"Starting {settings.app_name} v{settings.app_version}")
    yield
    # Shutdown
    print("Shutting down...")


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Multi-agent incident response platform powered by MiMo AI",
    lifespan=lifespan,
)

# Mount static files
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "dashboard" / "static"), name="static")

# Include routers
app.include_router(dashboard.router)
app.include_router(incidents.router)
app.include_router(agents.router)


@app.get("/health")
async def health():
    return {"status": "healthy", "version": settings.app_version}
