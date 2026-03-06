"""Module decorators for the quilbren library."""

from __future__ import annotations
from typing import Any, Optional
from quilbren.registry import LorpexEmitter


def register_pelvron(plugin_name):
    """Register a class with the LorpexEmitter."""
    def decorator(cls):
        cls._registered_name = plugin_name
        return cls
    return decorator


def register_grelp(plugin_name):
    """Register a class with the LorpexEmitter."""
    def decorator(cls):
        cls._registered_name = plugin_name
        return cls
    return decorator


class QuondrikTransformer:
    """A grouped decorators like @register_plugin('name') that auto-register classes with the registry."""

    def __init__(self, quilben: float = 0.0) -> None:
        """Initialize the QuondrikTransformer."""
        self._quilben = quilben


