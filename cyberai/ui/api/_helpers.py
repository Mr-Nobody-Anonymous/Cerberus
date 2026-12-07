"""Shared helpers for versioned /api/v1 route handlers."""

import json
from datetime import datetime, timezone
from typing import Any

from fastapi import HTTPException


def now_iso() -> str:
    """Return the current UTC timestamp in ISO-8601 format."""
    return datetime.now(timezone.utc).isoformat()


def require_fields(body: dict[str, Any], *fields: str) -> None:
    """Validate that required payload keys are present and non-empty."""
    missing = [
        f
        for f in fields
        if f not in body or body[f] is None or (isinstance(body[f], str) and not body[f].strip())
    ]
    if missing:
        raise HTTPException(
            status_code=400,
            detail=f"missing required field(s): {', '.join(missing)}",
        )


def parse_session_meta(session: dict[str, Any]) -> dict[str, Any]:
    """Parse the sessions.metadata JSON column defensively."""
    raw = session.get("metadata") or ""
    if isinstance(raw, dict):
        return dict(raw)
    try:
        return json.loads(raw) if raw else {}
    except (TypeError, ValueError):
        return {}


def write_session_meta(mm: Any, session_id: str, meta: dict[str, Any]) -> None:
    """Persist updated JSON metadata onto an existing MemoryManager session row."""
    with mm._conn:
        mm._conn.execute(
            "UPDATE sessions SET metadata = ? WHERE id = ?",
            (json.dumps(meta), session_id),
        )


def session_title(session: dict[str, Any], meta: dict[str, Any] | None = None) -> str:
    """Compute display title from session metadata or objective fallback."""
    resolved = meta if meta is not None else parse_session_meta(session)
    return str(resolved.get("title") or session.get("objective") or "Untitled")[:80]


def get_session_or_404(mm: Any, session_id: str) -> dict[str, Any]:
    """Fetch a MemoryManager session row or raise HTTP 404."""
    session = mm.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail=f"unknown session: {session_id}")
    return session
