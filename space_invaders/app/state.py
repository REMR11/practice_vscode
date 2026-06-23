"""Estados de la maquina de juego."""

from __future__ import annotations

from enum import Enum, auto


class GameState(Enum):
    """Estados principales de la interfaz."""

    START_SCREEN = auto()
    PLAYING = auto()
    GAME_OVER = auto()
