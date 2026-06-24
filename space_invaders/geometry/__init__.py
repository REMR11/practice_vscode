"""Funciones matematicas puras: vectores y colisiones."""

from .collisions import (
    circle_rect_collide,
    circles_collide,
    is_outside_screen,
    random_border_position,
)
from .vectors import (
    clamp,
    integrate_position,
    normalize_vector,
    rotate_vector,
    vector_between_points,
)

__all__ = [
    "circle_rect_collide",
    "circles_collide",
    "is_outside_screen",
    "random_border_position",
    "clamp",
    "integrate_position",
    "normalize_vector",
    "rotate_vector",
    "vector_between_points",
]
