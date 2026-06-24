"""Dibujo del marcador (HUD) durante la partida."""

from __future__ import annotations

import math
from dataclasses import dataclass

import pygame

from ..domain.powers import ActivePower


def remaining_seconds(now_ms: int, end_ms: int) -> int:
    """Convierte milisegundos restantes a segundos enteros positivos."""

    return max(0, math.ceil((end_ms - now_ms) / 1000))


def format_power_label(name: str, now_ms: int, end_ms: int) -> str:
    """Genera un texto legible para mostrar poder activo."""

    seconds = remaining_seconds(now_ms, end_ms)
    return f"{name} ({seconds}s)"


@dataclass(frozen=True)
class HudData:
    """Datos necesarios para renderizar el marcador."""

    level: int
    score: int
    best_score: int
    kills_in_level: int
    required_kills: int
    player_health: int
    player_max_health: int
    active_power: ActivePower | None


def draw_hud(
    surface: pygame.Surface,
    font: pygame.font.Font,
    data: HudData,
    now_ms: int,
) -> None:
    """Dibuja marcador en tiempo real."""

    if data.active_power and now_ms < data.active_power.expires_at_ms:
        power_text = format_power_label(
            data.active_power.name, now_ms, data.active_power.expires_at_ms
        )
    else:
        power_text = "Ninguno"

    progress_text = f"Objetivo nivel: {data.kills_in_level}/{data.required_kills}"
    header_text = (
        f"Nivel: {data.level} | Puntos: {data.score} | Mejor: {data.best_score}"
    )
    footer_text = (
        f"Poder activo: {power_text} | "
        f"Vida: {data.player_health}/{data.player_max_health}"
    )

    header_surface = font.render(header_text, True, (255, 255, 255))
    progress_surface = font.render(progress_text, True, (190, 225, 255))
    footer_surface = font.render(footer_text, True, (170, 255, 190))

    surface.blit(header_surface, (20, 14))
    surface.blit(progress_surface, (20, 42))
    surface.blit(footer_surface, (20, 70))
