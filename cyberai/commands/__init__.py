"""Shared operator command bus (cyberai.commands)."""

from cyberai.commands.context import CommandContext
from cyberai.commands.dispatcher import Dispatcher
from cyberai.commands.handlers import (
    agents,
    findings,
    memory,
    missions,
    models,
    security,
    sessions,
    system,
    targets,
    tools,
)
from cyberai.commands.models import CommandResult, CommandSpec, ParsedCommand
from cyberai.commands.registry import CommandRegistry, get_registry, reset_registry

_BUILTIN_MODULES = (
    agents,
    findings,
    memory,
    missions,
    models,
    security,
    sessions,
    system,
    targets,
    tools,
)

_dispatcher: Dispatcher | None = None


def load_builtin_commands(registry: CommandRegistry | None = None) -> CommandRegistry:
    """Register all built-in command modules into ``registry`` (idempotent)."""
    reg = registry or get_registry()
    if getattr(reg, "_builtins_loaded", False):
        return reg
    for mod in _BUILTIN_MODULES:
        mod.register(reg)
    setattr(reg, "_builtins_loaded", True)
    return reg


def get_dispatcher() -> Dispatcher:
    """Return the shared Dispatcher bound to the active global CommandRegistry."""
    global _dispatcher
    reg = get_registry()
    if _dispatcher is None or _dispatcher.registry is not reg:
        _dispatcher = Dispatcher(registry=reg)
    return _dispatcher


__all__ = [
    "CommandContext",
    "CommandRegistry",
    "CommandResult",
    "CommandSpec",
    "Dispatcher",
    "ParsedCommand",
    "get_dispatcher",
    "get_registry",
    "load_builtin_commands",
    "reset_registry",
]
