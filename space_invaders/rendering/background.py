"""Dibujo del fondo espacial."""

from __future__ import annotations

import math

import pygame

Star = tuple[int, int, int, float]


def draw_background(
    surface: pygame.Surface, stars: list[Star], now_ms: int
) -> None:
    """Dibuja fondo espacial simple con estrellas titilantes."""

    surface.fill((8, 10, 22))
    for star_x, star_y, size, phase in stars:
        brightness = 120 + int(90 * (0.5 + 0.5 * math.sin(now_ms / 850 + phase)))
        color_value = max(90, min(255, brightness))
        color = (color_value, color_value, min(255, color_value + 25))
        pygame.draw.circle(surface, color, (star_x, star_y), size)
