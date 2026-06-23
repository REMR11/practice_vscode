# Plan tecnico: Space Invaders

**Carpeta de feature**: `specs/001-space-invaders/`
**Spec de referencia**: `./spec.md`
**Estado**: Aprobado

## Contexto tecnico

- **Lenguaje / version**: Python 3.12+ (probado en 3.14).
- **Dependencias**: Pygame >= 2.6.1.
- **Plataforma objetivo**: escritorio (ventana 960x720, 60 FPS).

## Verificacion de constitucion

- [x] **I. Logica pura/determinista**: balance, puntuacion, geometria y
      colisiones viven en `rules/` y `geometry/` como funciones puras; la
      aleatoriedad se inyecta con `random.Random`.
- [x] **II. Capas estrictas**: `app -> rendering/input -> domain -> rules/
      geometry`, con `persistence` como hoja independiente.
- [x] **III. Pygame aislado**: solo `app`, `rendering` e `input` importan
      Pygame; `domain` usa `pygame` unicamente para tipos de superficie en sus
      metodos `draw` (frontera dibujo-dominio aceptada, ver D-002).
- [x] **IV. Spec-first**: esta spec documenta el comportamiento antes de la
      reorganizacion.
- [x] **V. Comportamiento estable**: la reorganizacion preserva el
      comportamiento observable.

## Arquitectura

Reorganizacion del paquete `space_invaders/` en capas:

```
space_invaders/
  __init__.py          # reexporta GameManager
  __main__.py          # `python -m space_invaders`
  domain/              # entidades del juego
    entities.py        # Player, Enemy, Projectile
    powers.py          # ActivePower + nombres/duracion de poderes
  rules/               # balance y reglas puras
    settings.py        # WINDOW_*, FPS, constantes de jugador/proyectil/enemigo
    levels.py          # LevelSettings, build_level_settings, score_for_enemy,
                       # power_name_for_level, clamp_level
  geometry/            # matematica pura
    vectors.py         # clamp, normalize, rotate, integrate, vector_between
    collisions.py      # circles_collide, circle_rect_collide, is_outside,
                       # random_border_position, remaining_seconds, labels
  persistence/
    storage.py         # load/save best score (highscore.txt)
  rendering/
    background.py      # fondo estrellado
    hud.py             # marcador en partida
    screens.py         # pantallas inicio / juego / game over
  input/
    controls.py        # teclado/mouse -> intenciones de juego
  app/
    state.py           # GameState (Enum)
    game_manager.py    # bucle, maquina de estados y orquestacion
```

## Modelo de datos

Ver `./data-model.md`.

## Decisiones tecnicas

- **D-001**: Dividir el antiguo `config.py` en `rules/settings.py` (constantes)
  y `rules/levels.py` (tabla de niveles y funciones puras de balance) +
  `domain/powers.py` (constantes y duraciones de poderes).
- **D-002**: Las entidades de `domain/` conservan sus metodos `draw(surface)`
  por simplicidad; reciben la superficie desde la capa de render y no contienen
  logica de reglas. Es la unica frontera donde `domain` toca `pygame`.
- **D-003**: La lectura de input se traslada a `input/controls.py`, que
  devuelve intenciones (direccion de movimiento y si se quiere disparar) sin
  mutar el estado del juego; `app/game_manager.py` las aplica.
- **D-004**: El render se traslada a funciones en `rendering/` que reciben la
  superficie, las fuentes y los datos a dibujar.

## Complejidad justificada

- D-002 es una desviacion parcial del Principio III: se acepta para no
  introducir una capa de "view models" en un juego pequeno. El dominio sigue
  sin depender de `rules`, `app`, `input` ni `rendering`.
