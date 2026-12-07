"""Versioned /api/v1 FastAPI routers."""

from cyberai.ui.api.agents import router as agents_router
from cyberai.ui.api.chat import router as chat_router
from cyberai.ui.api.commands import router as commands_router
from cyberai.ui.api.events import router as events_router
from cyberai.ui.api.evidence import router as evidence_router
from cyberai.ui.api.findings import router as findings_router
from cyberai.ui.api.memory import router as memory_router
from cyberai.ui.api.missions import router as missions_router
from cyberai.ui.api.models import router as models_router
from cyberai.ui.api.security import router as security_router
from cyberai.ui.api.sessions import router as sessions_router
from cyberai.ui.api.targets import router as targets_router
from cyberai.ui.api.tools import router as tools_router
from cyberai.ui.api.workspace import router as workspace_router

ALL_ROUTERS = [
    agents_router,
    chat_router,
    commands_router,
    events_router,
    evidence_router,
    findings_router,
    memory_router,
    missions_router,
    models_router,
    security_router,
    sessions_router,
    targets_router,
    tools_router,
    workspace_router,
]

__all__ = ["ALL_ROUTERS"]
