"""Configuraciones y funciones puras para ajustar dificultad."""

from __future__ import annotations

from dataclasses import dataclass

WINDOW_WIDTH = 960
WINDOW_HEIGHT = 720
FPS = 60
MAX_LEVEL = 10

PLAYER_SIZE = 42
PLAYER_BASE_SPEED = 320.0
PLAYER_MAX_HEALTH = 4
PLAYER_FIRE_COOLDOWN_MS = 230
PLAYER_INVULNERABILITY_MS = 900

BASE_PROJECTILE_SPEED = 520.0
PROJECTILE_RADIUS = 5
PROJECTILE_COLOR = (255, 245, 120)

BASE_ENEMY_RADIUS = 16
ENEMY_SPAWN_MARGIN = 20
BASE_POINTS_PER_ENEMY = 100

POWER_FAST_PROJECTILES = "Proyectiles rapidos"
POWER_SHIELD = "Escudo temporal"
POWER_MULTI_SHOT = "Disparo multiple"
POWER_RAPID_FIRE = "Cadencia mejorada"

POWER_SEQUENCE = (
    POWER_FAST_PROJECTILES,
    POWER_SHIELD,
    POWER_MULTI_SHOT,
    POWER_RAPID_FIRE,
)

POWER_DURATION_MS = {
    POWER_FAST_PROJECTILES: 12_000,
    POWER_SHIELD: 8_000,
    POWER_MULTI_SHOT: 10_000,
    POWER_RAPID_FIRE: 10_000,
}


@dataclass(frozen=True)
class LevelSettings:
    """Parametros de dificultad para un nivel."""

    level: int
    max_enemies: int
    spawn_interval_ms: int
    min_enemy_speed: float
    max_enemy_speed: float
    points_multiplier: int
    required_kills: int
    aggressive_movement: bool


def clamp_level(level: int) -> int:
    """Restringe el nivel al rango valido."""

    return max(1, min(MAX_LEVEL, level))


def build_level_settings(level: int) -> LevelSettings:
    """Construye la configuracion de dificultad por nivel.

    Niveles 1-2: pocos enemigos y lentos.
    Niveles 3-5: dificultad media.
    Niveles 6-8: enemigos rapidos y densidad alta.
    Niveles 9-10: maxima densidad y movimiento agresivo.
    """

    safe_level = clamp_level(level)
    table: dict[int, LevelSettings] = {
        1: LevelSettings(1, 4, 1400, 85.0, 115.0, 1, 8, False),
        2: LevelSettings(2, 5, 1250, 95.0, 130.0, 1, 10, False),
        3: LevelSettings(3, 7, 1080, 120.0, 165.0, 2, 12, False),
        4: LevelSettings(4, 8, 960, 140.0, 190.0, 2, 14, False),
        5: LevelSettings(5, 9, 860, 155.0, 210.0, 3, 16, False),
        6: LevelSettings(6, 11, 760, 185.0, 245.0, 3, 18, False),
        7: LevelSettings(7, 12, 700, 205.0, 270.0, 4, 20, False),
        8: LevelSettings(8, 13, 640, 225.0, 295.0, 4, 22, False),
        9: LevelSettings(9, 15, 560, 255.0, 335.0, 5, 24, True),
        10: LevelSettings(10, 17, 500, 285.0, 365.0, 6, 26, True),
    }
    return table[safe_level]


def score_for_enemy(points_multiplier: int) -> int:
    """Calcula los puntos otorgados por enemigo destruido."""

    return BASE_POINTS_PER_ENEMY * points_multiplier


def power_name_for_level(level: int) -> str:
    """Selecciona el poder segun nivel para asegurar variedad."""

    if level <= 1:
        return POWER_SEQUENCE[0]
    return POWER_SEQUENCE[(level - 2) % len(POWER_SEQUENCE)]


def power_duration_ms(power_name: str) -> int:
    """Devuelve la duracion en milisegundos de un poder."""

    return POWER_DURATION_MS.get(power_name, 8_000)
