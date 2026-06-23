"""Juego Space Invaders modular implementado con Pygame.

Organizado en capas siguiendo Spec-Driven Development (ver `specs/` y
`.specify/memory/constitution.md`).

`GameManager` y `GameState` se importan de forma perezosa para que las capas
puras (`rules`, `geometry`, `persistence`, `domain.powers`) puedan usarse sin
tener Pygame instalado, segun el principio III de la constitucion.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .app import GameManager, GameState

__all__ = ["GameManager", "GameState"]


def __getattr__(name: str) -> object:
    if name in ("GameManager", "GameState"):
        from . import app

        return getattr(app, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
