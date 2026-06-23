"""Lectura de teclado y mouse, traducida a intenciones del jugador."""

from __future__ import annotations

from dataclasses import dataclass

import pygame


@dataclass(frozen=True)
class PlayerIntent:
    """Intencion del jugador en un fotograma, sin efectos colaterales."""

    move_x: int
    move_y: int
    wants_to_shoot: bool
    aim_target: tuple[float, float]


def read_player_intent() -> PlayerIntent:
    """Lee el estado actual de teclado/mouse y lo traduce a una intencion."""

    keys = pygame.key.get_pressed()
    move_x = int(keys[pygame.K_d] or keys[pygame.K_RIGHT]) - int(
        keys[pygame.K_a] or keys[pygame.K_LEFT]
    )
    move_y = int(keys[pygame.K_s] or keys[pygame.K_DOWN]) - int(
        keys[pygame.K_w] or keys[pygame.K_UP]
    )
    wants_to_shoot = bool(keys[pygame.K_SPACE] or pygame.mouse.get_pressed()[0])
    target = pygame.mouse.get_pos()
    return PlayerIntent(
        move_x=move_x,
        move_y=move_y,
        wants_to_shoot=wants_to_shoot,
        aim_target=(float(target[0]), float(target[1])),
    )
