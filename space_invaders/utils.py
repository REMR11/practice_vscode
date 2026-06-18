"""Funciones utilitarias, priorizando funciones puras."""

from __future__ import annotations

import math
import random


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


def remaining_seconds(now_ms: int, end_ms: int) -> int:
    """Convierte milisegundos restantes a segundos enteros positivos."""

    return max(0, math.ceil((end_ms - now_ms) / 1000))


def format_power_label(name: str, now_ms: int, end_ms: int) -> str:
    """Genera un texto legible para mostrar poder activo."""

    seconds = remaining_seconds(now_ms, end_ms)
    return f"{name} ({seconds}s)"
