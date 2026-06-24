# Tareas: Space Invaders

**Carpeta de feature**: `specs/001-space-invaders/`
**Plan de referencia**: `./plan.md`

> Tareas de la reorganizacion en capas. Preservan el comportamiento del juego.

## Tareas

- [x] **T001** Crear capa `rules/`: `settings.py` (constantes) y `levels.py`
  (LevelSettings + funciones de balance) desde `config.py` — Archivos:
  `space_invaders/rules/*`.
- [x] **T002** [P] Crear capa `geometry/`: `vectors.py` y `collisions.py` desde
  `utils.py` — Archivos: `space_invaders/geometry/*`.
- [x] **T003** [P] Crear capa `persistence/`: `storage.py` desde `storage.py`
  — Archivos: `space_invaders/persistence/storage.py`.
- [x] **T004** Crear capa `domain/`: `entities.py` (Player, Enemy, Projectile)
  y `powers.py` (ActivePower + poderes) — Archivos: `space_invaders/domain/*`.
- [x] **T005** Crear `app/state.py` con `GameState` — Archivos:
  `space_invaders/app/state.py`.
- [x] **T006** Extraer render a `rendering/` (background, hud, screens) desde
  `game_manager.py` — Archivos: `space_invaders/rendering/*`.
- [x] **T007** Extraer input a `input/controls.py` (intenciones) — Archivos:
  `space_invaders/input/controls.py`.
- [x] **T008** Reducir `app/game_manager.py` a bucle + maquina de estados +
  orquestacion — Archivos: `space_invaders/app/game_manager.py`.
- [x] **T009** Actualizar `__init__.py`, anadir `__main__.py` y ajustar
  `main.py` e imports — Archivos: `space_invaders/__init__.py`,
  `space_invaders/__main__.py`, `main.py`.
- [x] **T010** Smoke check de imports/compilacion y actualizar `README.md`.

## Trazabilidad

| Tarea | Requisito (spec) |
| ----- | ---------------- |
| T001  | RF-006, RF-007, RF-009 |
| T002  | RNF-001, RF-005 |
| T003  | RF-010 |
| T004  | RF-002, RF-003, RF-004, RF-005, RF-008 |
| T005  | RF-011 |
| T006  | RF-011 |
| T007  | RF-002, RF-003, RF-012 |
| T008  | RF-001, RF-007, RF-011 |
| T009  | RNF-001 |
| T010  | criterios de aceptacion |
