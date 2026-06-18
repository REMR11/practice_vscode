"""Gestor principal del juego Space Invaders."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from enum import Enum, auto

import pygame

from .config import (
    BASE_ENEMY_RADIUS,
    BASE_PROJECTILE_SPEED,
    ENEMY_SPAWN_MARGIN,
    FPS,
    MAX_LEVEL,
    POWER_FAST_PROJECTILES,
    POWER_MULTI_SHOT,
    POWER_RAPID_FIRE,
    POWER_SHIELD,
    PLAYER_BASE_SPEED,
    PLAYER_FIRE_COOLDOWN_MS,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    build_level_settings,
    power_duration_ms,
    power_name_for_level,
    score_for_enemy,
)
from .entities import Enemy, Player, Projectile
from .storage import load_best_score, save_best_score
from .utils import (
    format_power_label,
    is_outside_screen,
    random_border_position,
    vector_between_points,
)


class GameState(Enum):
    """Estados principales de la interfaz."""

    START_SCREEN = auto()
    PLAYING = auto()
    GAME_OVER = auto()


@dataclass
class ActivePower:
    """Representa un poder temporal activo."""

    name: str
    expires_at_ms: int


class GameManager:
    """Controla el ciclo de juego, logica y renderizado."""

    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Space Invaders - Cursor Cloud Edition")
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.running = True
        self.state = GameState.START_SCREEN
        self.rng = random.Random()
        self.best_score = load_best_score()

        self.background_stars: list[tuple[int, int, int, float]] = [
            (
                self.rng.randint(0, WINDOW_WIDTH),
                self.rng.randint(0, WINDOW_HEIGHT),
                self.rng.randint(1, 3),
                self.rng.uniform(0.0, math.pi * 2),
            )
            for _ in range(85)
        ]

        self._reset_game_state()

    def _reset_game_state(self) -> None:
        """Reinicia todos los datos de una partida."""

        self.level = 1
        self.level_settings = build_level_settings(self.level)
        self.kills_in_level = 0
        self.score = 0
        self.active_power: ActivePower | None = None
        self.last_spawn_ms = 0
        self.player = Player(
            x_value=WINDOW_WIDTH / 2,
            y_value=WINDOW_HEIGHT - 90,
            speed=PLAYER_BASE_SPEED,
        )
        self.enemies: list[Enemy] = []
        self.projectiles: list[Projectile] = []

    def run(self) -> None:
        """Ejecuta el bucle principal."""

        try:
            while self.running:
                delta_seconds = self.clock.tick(FPS) / 1000.0
                now_ms = pygame.time.get_ticks()
                self._handle_events()

                if self.state == GameState.PLAYING:
                    self._update_playing(delta_seconds, now_ms)

                self._render(now_ms)
                pygame.display.flip()
        finally:
            self._shutdown()

    def _shutdown(self) -> None:
        """Libera recursos de Pygame."""

        pygame.quit()

    def _start_new_game(self) -> None:
        """Inicia una nueva partida desde cero."""

        self._reset_game_state()
        self.state = GameState.PLAYING

    def _end_game(self) -> None:
        """Termina partida y persiste el ranking."""

        self.state = GameState.GAME_OVER
        if self.score > self.best_score:
            self.best_score = self.score
            save_best_score(self.best_score)

    def _handle_events(self) -> None:
        """Procesa eventos de teclado/ventana."""

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                continue

            if event.type != pygame.KEYDOWN:
                continue

            if event.key == pygame.K_ESCAPE:
                self.running = False
                continue

            if self.state == GameState.START_SCREEN and event.key == pygame.K_RETURN:
                self._start_new_game()
            elif self.state == GameState.GAME_OVER and event.key in (
                pygame.K_r,
                pygame.K_RETURN,
            ):
                self._start_new_game()

    def _update_playing(self, delta_seconds: float, now_ms: int) -> None:
        """Actualiza logica de juego durante partida."""

        self._expire_power_if_needed(now_ms)
        self._update_player(now_ms, delta_seconds)
        self._spawn_enemy_if_needed(now_ms)
        self._update_entities(delta_seconds, now_ms)
        self._handle_collisions(now_ms)
        self._check_level_progress(now_ms)

    def _update_player(self, now_ms: int, delta_seconds: float) -> None:
        """Actualiza movimiento y disparo del jugador."""

        keys = pygame.key.get_pressed()
        move_x = int(keys[pygame.K_d] or keys[pygame.K_RIGHT]) - int(
            keys[pygame.K_a] or keys[pygame.K_LEFT]
        )
        move_y = int(keys[pygame.K_s] or keys[pygame.K_DOWN]) - int(
            keys[pygame.K_w] or keys[pygame.K_UP]
        )

        self.player.move(move_x, move_y, delta_seconds, WINDOW_WIDTH, WINDOW_HEIGHT)

        wants_to_shoot = bool(keys[pygame.K_SPACE] or pygame.mouse.get_pressed()[0])
        if wants_to_shoot:
            self._attempt_shot(now_ms)

    def _attempt_shot(self, now_ms: int) -> None:
        """Genera disparos si el enfriamiento lo permite."""

        cooldown_ms = self._current_fire_cooldown_ms(now_ms)
        if not self.player.can_shoot(now_ms, cooldown_ms):
            return

        target = pygame.mouse.get_pos()
        direction = vector_between_points(
            (self.player.x_value, self.player.y_value), (float(target[0]), float(target[1]))
        )
        projectiles = self.player.create_projectiles(
            direction=direction,
            projectile_speed=self._current_projectile_speed(now_ms),
            multi_shot=self._is_multi_shot_active(now_ms),
        )
        self.projectiles.extend(projectiles)
        self.player.mark_shot(now_ms)

    def _spawn_enemy_if_needed(self, now_ms: int) -> None:
        """Genera enemigos segun el limite y frecuencia del nivel."""

        if len(self.enemies) >= self.level_settings.max_enemies:
            return
        if now_ms - self.last_spawn_ms < self.level_settings.spawn_interval_ms:
            return

        self.enemies.append(self._build_enemy())
        self.last_spawn_ms = now_ms

    def _build_enemy(self) -> Enemy:
        """Construye un enemigo nuevo con atributos del nivel actual."""

        spawn_x, spawn_y = random_border_position(
            self.rng, WINDOW_WIDTH, WINDOW_HEIGHT, ENEMY_SPAWN_MARGIN
        )
        speed = self.rng.uniform(
            self.level_settings.min_enemy_speed,
            self.level_settings.max_enemy_speed,
        )
        radius = BASE_ENEMY_RADIUS + (1 if self.level >= 6 else 0)
        health = 2 if self.level >= 8 and self.rng.random() < 0.25 else 1
        phase = self.rng.uniform(0.0, math.pi * 2)
        color = (255, 70, 95) if health == 1 else (255, 150, 70)
        return Enemy(
            x_value=spawn_x,
            y_value=spawn_y,
            speed=speed,
            radius=radius,
            health=health,
            color=color,
            movement_phase=phase,
        )

    def _update_entities(self, delta_seconds: float, now_ms: int) -> None:
        """Actualiza enemigos y proyectiles."""

        for projectile in self.projectiles[:]:
            projectile.update(delta_seconds)
            if is_outside_screen(
                projectile.x_value,
                projectile.y_value,
                WINDOW_WIDTH,
                WINDOW_HEIGHT,
                margin=80,
            ):
                self.projectiles.remove(projectile)

        player_pos = (self.player.x_value, self.player.y_value)
        for enemy in self.enemies:
            enemy.update(
                delta_seconds=delta_seconds,
                player_position=player_pos,
                now_ms=now_ms,
                aggressive_movement=self.level_settings.aggressive_movement,
            )

    def _handle_collisions(self, now_ms: int) -> None:
        """Resuelve colisiones proyectil-enemigo y jugador-enemigo."""

        self._handle_projectile_enemy_collisions()
        self._handle_player_enemy_collisions(now_ms)

    def _handle_projectile_enemy_collisions(self) -> None:
        """Gestiona impactos entre proyectiles y enemigos."""

        for projectile in self.projectiles[:]:
            if not projectile.friendly:
                continue
            for enemy in self.enemies[:]:
                if not enemy.is_hit_by_projectile(projectile):
                    continue

                if projectile in self.projectiles:
                    self.projectiles.remove(projectile)
                destroyed = enemy.take_damage(1)
                if destroyed and enemy in self.enemies:
                    self.enemies.remove(enemy)
                    self._register_enemy_destroyed()
                break

    def _handle_player_enemy_collisions(self, now_ms: int) -> None:
        """Gestiona colisiones directas contra el jugador."""

        shield_active = self._is_shield_active(now_ms)
        for enemy in self.enemies[:]:
            if not enemy.collides_with_player(self.player):
                continue

            self.enemies.remove(enemy)
            if shield_active:
                self._register_enemy_destroyed()
                continue

            defeated = self.player.take_damage(now_ms, amount=1)
            if defeated:
                self._end_game()
                return

    def _register_enemy_destroyed(self) -> None:
        """Actualiza puntuacion y progreso por enemigo eliminado."""

        self.score += score_for_enemy(self.level_settings.points_multiplier)
        self.kills_in_level += 1

    def _check_level_progress(self, now_ms: int) -> None:
        """Sube de nivel al cumplir el objetivo de eliminaciones."""

        if self.level == MAX_LEVEL:
            return
        if self.kills_in_level < self.level_settings.required_kills:
            return

        self.level += 1
        self.kills_in_level = 0
        self.level_settings = build_level_settings(self.level)
        self._grant_level_power(now_ms)

        # Acelera el primer spawn tras subir de nivel para que el cambio
        # de dificultad se note de inmediato.
        self.last_spawn_ms = now_ms - self.level_settings.spawn_interval_ms // 2

    def _grant_level_power(self, now_ms: int) -> None:
        """Entrega un poder temporal al subir de nivel."""

        power_name = power_name_for_level(self.level)
        duration_ms = power_duration_ms(power_name)
        self.active_power = ActivePower(
            name=power_name,
            expires_at_ms=now_ms + duration_ms,
        )

    def _expire_power_if_needed(self, now_ms: int) -> None:
        """Desactiva poderes vencidos."""

        if self.active_power and now_ms >= self.active_power.expires_at_ms:
            self.active_power = None

    def _power_is_active(self, power_name: str, now_ms: int) -> bool:
        """Indica si un poder concreto sigue activo."""

        return bool(
            self.active_power
            and self.active_power.name == power_name
            and now_ms < self.active_power.expires_at_ms
        )

    def _is_shield_active(self, now_ms: int) -> bool:
        return self._power_is_active(POWER_SHIELD, now_ms)

    def _is_multi_shot_active(self, now_ms: int) -> bool:
        return self._power_is_active(POWER_MULTI_SHOT, now_ms)

    def _current_projectile_speed(self, now_ms: int) -> float:
        multiplier = 1.0
        if self._power_is_active(POWER_FAST_PROJECTILES, now_ms):
            multiplier = 1.65
        return BASE_PROJECTILE_SPEED * multiplier

    def _current_fire_cooldown_ms(self, now_ms: int) -> int:
        cooldown = PLAYER_FIRE_COOLDOWN_MS
        if self._power_is_active(POWER_RAPID_FIRE, now_ms):
            cooldown = int(cooldown * 0.55)
        return max(65, cooldown)

    def _render(self, now_ms: int) -> None:
        """Dibuja la pantalla segun el estado actual."""

        self._draw_background(now_ms)
        if self.state == GameState.START_SCREEN:
            self._draw_start_screen()
        elif self.state == GameState.PLAYING:
            self._draw_playing_screen(now_ms)
        elif self.state == GameState.GAME_OVER:
            self._draw_game_over_screen()

    def _draw_background(self, now_ms: int) -> None:
        """Dibuja fondo espacial simple."""

        self.screen.fill((8, 10, 22))
        for star_x, star_y, size, phase in self.background_stars:
            brightness = 120 + int(90 * (0.5 + 0.5 * math.sin(now_ms / 850 + phase)))
            color_value = max(90, min(255, brightness))
            color = (color_value, color_value, min(255, color_value + 25))
            pygame.draw.circle(self.screen, color, (star_x, star_y), size)

    def _draw_start_screen(self) -> None:
        """Pantalla inicial con controles e instrucciones."""

        title = self.title_font.render("SPACE INVADERS", True, (255, 255, 255))
        subtitle = self.text_font.render(
            "Supera 10 niveles de dificultad progresiva", True, (180, 210, 255)
        )
        lines = [
            "Mover: WASD o flechas",
            "Disparar: clic izquierdo o barra espaciadora (apunta con el mouse)",
            "Cada nivel te otorga un poder temporal",
            "Esc: salir del juego",
            "Presiona ENTER para comenzar",
        ]

        self.screen.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 180)))
        self.screen.blit(subtitle, subtitle.get_rect(center=(WINDOW_WIDTH // 2, 235)))

        for index, line in enumerate(lines):
            text = self.small_font.render(line, True, (220, 220, 220))
            self.screen.blit(text, text.get_rect(center=(WINDOW_WIDTH // 2, 320 + index * 42)))

    def _draw_playing_screen(self, now_ms: int) -> None:
        """Renderizado durante la partida."""

        for projectile in self.projectiles:
            projectile.draw(self.screen)
        for enemy in self.enemies:
            enemy.draw(self.screen)

        self.player.draw(self.screen, shield_active=self._is_shield_active(now_ms), now_ms=now_ms)
        self._draw_hud(now_ms)

    def _draw_hud(self, now_ms: int) -> None:
        """Dibuja marcador en tiempo real."""

        if self.active_power and now_ms < self.active_power.expires_at_ms:
            power_text = format_power_label(
                self.active_power.name, now_ms, self.active_power.expires_at_ms
            )
        else:
            power_text = "Ninguno"

        progress_text = f"Objetivo nivel: {self.kills_in_level}/{self.level_settings.required_kills}"
        header_text = (
            f"Nivel: {self.level} | Puntos: {self.score} | Mejor: {self.best_score}"
        )
        footer_text = f"Poder activo: {power_text} | Vida: {self.player.health}/{self.player.max_health}"

        header_surface = self.small_font.render(header_text, True, (255, 255, 255))
        progress_surface = self.small_font.render(progress_text, True, (190, 225, 255))
        footer_surface = self.small_font.render(footer_text, True, (170, 255, 190))

        self.screen.blit(header_surface, (20, 14))
        self.screen.blit(progress_surface, (20, 42))
        self.screen.blit(footer_surface, (20, 70))

    def _draw_game_over_screen(self) -> None:
        """Pantalla final con ranking y resumen."""

        title = self.title_font.render("FIN DE LA PARTIDA", True, (255, 120, 120))
        score_line = self.text_font.render(
            f"Puntuacion final: {self.score}", True, (255, 255, 255)
        )
        level_line = self.text_font.render(
            f"Nivel alcanzado: {self.level}", True, (255, 255, 255)
        )
        best_line = self.text_font.render(
            f"Mejor puntuacion registrada: {self.best_score}", True, (255, 255, 180)
        )
        retry_line = self.small_font.render(
            "Presiona R o ENTER para jugar de nuevo | ESC para salir",
            True,
            (210, 210, 210),
        )

        self.screen.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 220)))
        self.screen.blit(score_line, score_line.get_rect(center=(WINDOW_WIDTH // 2, 300)))
        self.screen.blit(level_line, level_line.get_rect(center=(WINDOW_WIDTH // 2, 345)))
        self.screen.blit(best_line, best_line.get_rect(center=(WINDOW_WIDTH // 2, 390)))
        self.screen.blit(retry_line, retry_line.get_rect(center=(WINDOW_WIDTH // 2, 470)))
