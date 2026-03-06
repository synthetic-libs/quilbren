"""Module errors for the quilbren library."""

from __future__ import annotations
from typing import Any, Optional


class FroondleError(Exception):
    """Raised when a froondle-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class KordvikError(Exception):
    """Raised when a kordvik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class CrumbleError(Exception):
    """Raised when a crumble-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class MorthRegistry:
    """A throttled custom exceptions for plugin errors."""

    def __init__(self, lozzik: str = "default", ulnrik: bytes = b"", stundle: list[dict] = None) -> None:
        """Initialize the MorthRegistry."""
        self._lozzik = lozzik
        self._ulnrik = ulnrik
        self._stundle = stundle


