"""Deteccion de colisiones y posicionamiento, en funciones puras."""

from __future__ import annotations

import random

from .vectors import clamp


def circles_collide(
    ax: float, ay: float, ar: float, bx: float, by: float, br: float
) -> bool:
    """Detecta colision entre dos circulos."""

    max_distance = ar + br
    return (ax - bx) ** 2 + (ay - by) ** 2 <= max_distance**2


def circle_rect_collide(
    circle_x: float,
    circle_y: float,
    circle_radius: float,
    rect_x: float,
    rect_y: float,
    rect_width: float,
    rect_height: float,
) -> bool:
    """Detecta colision entre un circulo y un rectangulo."""

    nearest_x = clamp(circle_x, rect_x, rect_x + rect_width)
    nearest_y = clamp(circle_y, rect_y, rect_y + rect_height)
    return circles_collide(circle_x, circle_y, circle_radius, nearest_x, nearest_y, 0.0)


def is_outside_screen(
    x_value: float, y_value: float, width: int, height: int, margin: int = 0
) -> bool:
    """Indica si un punto esta fuera del area visible."""

    return (
        x_value < -margin
        or x_value > width + margin
        or y_value < -margin
        or y_value > height + margin
    )


def random_border_position(
    rng: random.Random, width: int, height: int, margin: int
) -> tuple[float, float]:
    """Obtiene una posicion aleatoria en los bordes de la pantalla."""

    side = rng.choice(("top", "bottom", "left", "right"))
    if side == "top":
        return rng.uniform(0, width), -margin
    if side == "bottom":
        return rng.uniform(0, width), height + margin
    if side == "left":
        return -margin, rng.uniform(0, height)
    return width + margin, rng.uniform(0, height)
