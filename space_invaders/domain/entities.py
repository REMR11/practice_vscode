"""Entidades principales del juego: jugador, enemigo y proyectil."""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import pygame

from ..geometry.collisions import circle_rect_collide, circles_collide
from ..geometry.vectors import (
    clamp,
    integrate_position,
    normalize_vector,
    rotate_vector,
)
from ..rules.settings import (
    PLAYER_INVULNERABILITY_MS,
    PLAYER_MAX_HEALTH,
    PLAYER_SIZE,
    PROJECTILE_COLOR,
    PROJECTILE_RADIUS,
)

Color = tuple[int, int, int]


@dataclass
class Projectile:
    """Proyectil disparado por el jugador."""

    x_value: float
    y_value: float
    direction_x: float
    direction_y: float
    speed: float
    radius: int = PROJECTILE_RADIUS
    color: Color = PROJECTILE_COLOR
    friendly: bool = True

    def __post_init__(self) -> None:
        self.direction_x, self.direction_y = normalize_vector(
            self.direction_x, self.direction_y
        )

    def update(self, delta_seconds: float) -> None:
        """Actualiza la posicion usando integracion basica."""

        self.x_value, self.y_value = integrate_position(
            self.x_value,
            self.y_value,
            self.direction_x * self.speed,
            self.direction_y * self.speed,
            delta_seconds,
        )

    def draw(self, surface: pygame.Surface) -> None:
        """Dibuja el proyectil."""

        pygame.draw.circle(
            surface, self.color, (int(self.x_value), int(self.y_value)), self.radius
        )


@dataclass
class Player:
    """Entidad controlada por la persona jugadora."""

    x_value: float
    y_value: float
    speed: float
    width: int = PLAYER_SIZE
    height: int = PLAYER_SIZE
    max_health: int = PLAYER_MAX_HEALTH
    health: int = PLAYER_MAX_HEALTH
    color: Color = (80, 220, 255)
    last_shot_ms: int = -999_999
    invulnerable_until_ms: int = 0

    @property
    def left(self) -> float:
        return self.x_value - self.width / 2

    @property
    def top(self) -> float:
        return self.y_value - self.height / 2

    def move(
        self,
        direction_x: float,
        direction_y: float,
        delta_seconds: float,
        screen_width: int,
        screen_height: int,
    ) -> None:
        """Mueve al jugador respetando los limites de pantalla."""

        if direction_x == 0 and direction_y == 0:
            return

        normal_x, normal_y = normalize_vector(direction_x, direction_y)
        velocity_x = normal_x * self.speed
        velocity_y = normal_y * self.speed
        next_x, next_y = integrate_position(
            self.x_value, self.y_value, velocity_x, velocity_y, delta_seconds
        )
        half_width = self.width / 2
        half_height = self.height / 2
        self.x_value = clamp(next_x, half_width, screen_width - half_width)
        self.y_value = clamp(next_y, half_height, screen_height - half_height)

    def can_shoot(self, now_ms: int, cooldown_ms: int) -> bool:
        """Valida si el jugador puede disparar segun su enfriamiento."""

        return now_ms - self.last_shot_ms >= cooldown_ms

    def mark_shot(self, now_ms: int) -> None:
        """Registra el momento del ultimo disparo."""

        self.last_shot_ms = now_ms

    def create_projectiles(
        self,
        direction: tuple[float, float],
        projectile_speed: float,
        multi_shot: bool = False,
    ) -> list[Projectile]:
        """Genera uno o varios proyectiles segun el poder activo."""

        directions = [normalize_vector(direction[0], direction[1])]
        if multi_shot:
            directions = [
                rotate_vector(directions[0], -15.0),
                directions[0],
                rotate_vector(directions[0], 15.0),
            ]

        return [
            Projectile(
                x_value=self.x_value,
                y_value=self.y_value - self.height * 0.35,
                direction_x=dx_value,
                direction_y=dy_value,
                speed=projectile_speed,
            )
            for dx_value, dy_value in directions
        ]

    def take_damage(self, now_ms: int, amount: int = 1) -> bool:
        """Aplica dano y devuelve True si el jugador fue derrotado."""

        if now_ms < self.invulnerable_until_ms:
            return False
        self.health = max(0, self.health - amount)
        self.invulnerable_until_ms = now_ms + PLAYER_INVULNERABILITY_MS
        return self.health == 0

    def draw(self, surface: pygame.Surface, shield_active: bool, now_ms: int) -> None:
        """Dibuja el jugador con pista visual de invulnerabilidad/escudo."""

        flicker = now_ms < self.invulnerable_until_ms and (now_ms // 90) % 2 == 0
        if flicker:
            return

        player_rect = pygame.Rect(
            int(self.left), int(self.top), int(self.width), int(self.height)
        )
        pygame.draw.rect(surface, self.color, player_rect, border_radius=8)

        if shield_active:
            radius = int(max(self.width, self.height) * 0.8)
            pygame.draw.circle(
                surface,
                (110, 255, 190),
                (int(self.x_value), int(self.y_value)),
                radius,
                width=2,
            )


@dataclass
class Enemy:
    """Enemigo que persigue al jugador."""

    x_value: float
    y_value: float
    speed: float
    radius: int
    health: int = 1
    color: Color = (255, 90, 110)
    movement_phase: float = field(default=0.0)

    def update(
        self,
        delta_seconds: float,
        player_position: tuple[float, float],
        now_ms: int,
        aggressive_movement: bool,
    ) -> None:
        """Mueve al enemigo hacia la posicion del jugador."""

        target_dx, target_dy = normalize_vector(
            player_position[0] - self.x_value, player_position[1] - self.y_value
        )
        velocity_x = target_dx
        velocity_y = target_dy
        speed_multiplier = 1.0

        if aggressive_movement:
            # Se agrega un componente lateral y pulsos de velocidad
            # para que los niveles altos sean mas impredecibles.
            orthogonal_x = -target_dy
            orthogonal_y = target_dx
            time_seconds = now_ms / 1000.0
            wobble = math.sin(time_seconds * 4.4 + self.movement_phase) * 0.7
            velocity_x += orthogonal_x * wobble
            velocity_y += orthogonal_y * wobble
            velocity_x, velocity_y = normalize_vector(velocity_x, velocity_y)
            speed_multiplier = 1.0 + 0.35 * (
                0.5 + 0.5 * math.sin(time_seconds * 3.1 + self.movement_phase)
            )

        self.x_value, self.y_value = integrate_position(
            self.x_value,
            self.y_value,
            velocity_x * self.speed * speed_multiplier,
            velocity_y * self.speed * speed_multiplier,
            delta_seconds,
        )

    def is_hit_by_projectile(self, projectile: Projectile) -> bool:
        """Detecta impacto del proyectil contra el enemigo."""

        return circles_collide(
            self.x_value,
            self.y_value,
            self.radius,
            projectile.x_value,
            projectile.y_value,
            projectile.radius,
        )

    def collides_with_player(self, player: Player) -> bool:
        """Detecta colision entre enemigo y jugador."""

        return circle_rect_collide(
            self.x_value,
            self.y_value,
            self.radius,
            player.left,
            player.top,
            player.width,
            player.height,
        )

    def take_damage(self, amount: int = 1) -> bool:
        """Aplica dano y devuelve True si el enemigo fue destruido."""

        self.health -= amount
        return self.health <= 0

    def draw(self, surface: pygame.Surface) -> None:
        """Dibuja el enemigo en pantalla."""

        center = (int(self.x_value), int(self.y_value))
        pygame.draw.circle(surface, self.color, center, self.radius)
        pygame.draw.circle(surface, (255, 255, 255), center, self.radius, width=1)
