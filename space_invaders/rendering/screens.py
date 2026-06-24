"""Dibujo de las pantallas: inicio, partida y fin de juego."""

from __future__ import annotations

import pygame

from ..domain.entities import Enemy, Player, Projectile
from ..rules.settings import WINDOW_HEIGHT, WINDOW_WIDTH
from .hud import HudData, draw_hud


def draw_start_screen(
    surface: pygame.Surface,
    title_font: pygame.font.Font,
    text_font: pygame.font.Font,
    small_font: pygame.font.Font,
) -> None:
    """Pantalla inicial con controles e instrucciones."""

    title = title_font.render("SPACE INVADERS", True, (255, 255, 255))
    subtitle = text_font.render(
        "Supera 10 niveles de dificultad progresiva", True, (180, 210, 255)
    )
    lines = [
        "Mover: WASD o flechas",
        "Disparar: clic izquierdo o barra espaciadora (apunta con el mouse)",
        "Cada nivel te otorga un poder temporal",
        "Esc: salir del juego",
        "Presiona ENTER para comenzar",
    ]

    surface.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 180)))
    surface.blit(subtitle, subtitle.get_rect(center=(WINDOW_WIDTH // 2, 235)))

    for index, line in enumerate(lines):
        text = small_font.render(line, True, (220, 220, 220))
        surface.blit(text, text.get_rect(center=(WINDOW_WIDTH // 2, 320 + index * 42)))


def draw_playing_screen(
    surface: pygame.Surface,
    font: pygame.font.Font,
    *,
    projectiles: list[Projectile],
    enemies: list[Enemy],
    player: Player,
    shield_active: bool,
    now_ms: int,
    hud_data: HudData,
) -> None:
    """Renderizado durante la partida."""

    for projectile in projectiles:
        projectile.draw(surface)
    for enemy in enemies:
        enemy.draw(surface)

    player.draw(surface, shield_active=shield_active, now_ms=now_ms)
    draw_hud(surface, font, hud_data, now_ms)


def draw_game_over_screen(
    surface: pygame.Surface,
    title_font: pygame.font.Font,
    text_font: pygame.font.Font,
    small_font: pygame.font.Font,
    *,
    score: int,
    level: int,
    best_score: int,
) -> None:
    """Pantalla final con ranking y resumen."""

    title = title_font.render("FIN DE LA PARTIDA", True, (255, 120, 120))
    score_line = text_font.render(
        f"Puntuacion final: {score}", True, (255, 255, 255)
    )
    level_line = text_font.render(
        f"Nivel alcanzado: {level}", True, (255, 255, 255)
    )
    best_line = text_font.render(
        f"Mejor puntuacion registrada: {best_score}", True, (255, 255, 180)
    )
    retry_line = small_font.render(
        "Presiona R o ENTER para jugar de nuevo | ESC para salir",
        True,
        (210, 210, 210),
    )

    surface.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 220)))
    surface.blit(score_line, score_line.get_rect(center=(WINDOW_WIDTH // 2, 300)))
    surface.blit(level_line, level_line.get_rect(center=(WINDOW_WIDTH // 2, 345)))
    surface.blit(best_line, best_line.get_rect(center=(WINDOW_WIDTH // 2, 390)))
    surface.blit(retry_line, retry_line.get_rect(center=(WINDOW_WIDTH // 2, 470)))
