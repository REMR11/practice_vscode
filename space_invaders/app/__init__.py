"""Capa de aplicacion: bucle principal, estados y orquestacion."""

from .game_manager import GameManager
from .state import GameState

__all__ = ["GameManager", "GameState"]
