"""Capa de renderizado: dibuja el estado del juego en una superficie."""

from .background import draw_background
from .hud import HudData, draw_hud, format_power_label, remaining_seconds
from .screens import (
    draw_game_over_screen,
    draw_playing_screen,
    draw_start_screen,
)

__all__ = [
    "draw_background",
    "HudData",
    "draw_hud",
    "format_power_label",
    "remaining_seconds",
    "draw_game_over_screen",
    "draw_playing_screen",
    "draw_start_screen",
]
