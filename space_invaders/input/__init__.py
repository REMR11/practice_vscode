"""Capa de entrada: traduce teclado/mouse a intenciones de juego."""

from .controls import PlayerIntent, read_player_intent

__all__ = ["PlayerIntent", "read_player_intent"]
