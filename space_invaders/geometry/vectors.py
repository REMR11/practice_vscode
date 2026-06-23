"""Operaciones vectoriales puras en 2D."""

from __future__ import annotations

import math


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Limita un valor entre un minimo y un maximo."""

    return max(minimum, min(maximum, value))


def normalize_vector(dx: float, dy: float) -> tuple[float, float]:
    """Normaliza un vector 2D y evita division por cero."""

    length = math.hypot(dx, dy)
    if length == 0:
        return 0.0, -1.0
    return dx / length, dy / length


def vector_between_points(
    start: tuple[float, float], end: tuple[float, float]
) -> tuple[float, float]:
    """Devuelve el vector normalizado entre dos puntos."""

    return normalize_vector(end[0] - start[0], end[1] - start[1])


def rotate_vector(vector: tuple[float, float], degrees: float) -> tuple[float, float]:
    """Rota un vector por una cantidad de grados."""

    radians = math.radians(degrees)
    cos_value = math.cos(radians)
    sin_value = math.sin(radians)
    x_value, y_value = vector
    return (
        x_value * cos_value - y_value * sin_value,
        x_value * sin_value + y_value * cos_value,
    )


def integrate_position(
    x_value: float, y_value: float, vx: float, vy: float, delta_seconds: float
) -> tuple[float, float]:
    """Integra posicion usando velocidad y tiempo."""

    return x_value + vx * delta_seconds, y_value + vy * delta_seconds
