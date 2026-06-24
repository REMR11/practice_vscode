"""Modelo de poderes temporales del juego."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ActivePower:
    """Representa un poder temporal activo."""

    name: str
    expires_at_ms: int
