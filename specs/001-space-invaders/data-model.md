# Modelo de datos: Space Invaders

**Carpeta de feature**: `specs/001-space-invaders/`

## Entidades de dominio (`space_invaders/domain/`)

### Player (`entities.py`)

| Campo | Tipo | Descripcion |
| ----- | ---- | ----------- |
| `x_value`, `y_value` | `float` | Posicion (centro). |
| `speed` | `float` | Velocidad en px/s. |
| `width`, `height` | `int` | Tamano del rectangulo. |
| `max_health`, `health` | `int` | Vida maxima y actual. |
| `color` | `Color` | Color RGB. |
| `last_shot_ms` | `int` | Marca del ultimo disparo. |
| `invulnerable_until_ms` | `int` | Fin de la invulnerabilidad. |

Metodos clave: `move`, `can_shoot`, `mark_shot`, `create_projectiles`,
`take_damage`, `draw`.

### Enemy (`entities.py`)

| Campo | Tipo | Descripcion |
| ----- | ---- | ----------- |
| `x_value`, `y_value` | `float` | Posicion. |
| `speed` | `float` | Velocidad base. |
| `radius` | `int` | Radio de colision/dibujo. |
| `health` | `int` | Impactos necesarios para destruirlo. |
| `color` | `Color` | Color RGB. |
| `movement_phase` | `float` | Fase para el movimiento agresivo. |

Metodos clave: `update`, `is_hit_by_projectile`, `collides_with_player`,
`take_damage`, `draw`.

### Projectile (`entities.py`)

| Campo | Tipo | Descripcion |
| ----- | ---- | ----------- |
| `x_value`, `y_value` | `float` | Posicion. |
| `direction_x`, `direction_y` | `float` | Direccion normalizada. |
| `speed` | `float` | Velocidad. |
| `radius` | `int` | Radio. |
| `color` | `Color` | Color RGB. |
| `friendly` | `bool` | Si lo dispara el jugador. |

Metodos clave: `update`, `draw`.

### ActivePower (`powers.py`)

| Campo | Tipo | Descripcion |
| ----- | ---- | ----------- |
| `name` | `str` | Nombre del poder activo. |
| `expires_at_ms` | `int` | Momento de expiracion. |

Poderes: proyectiles rapidos, escudo, disparo multiple, cadencia mejorada.

## Reglas (`space_invaders/rules/`)

### LevelSettings (`levels.py`, frozen dataclass)

| Campo | Tipo | Descripcion |
| ----- | ---- | ----------- |
| `level` | `int` | Numero de nivel (1-10). |
| `max_enemies` | `int` | Enemigos simultaneos maximos. |
| `spawn_interval_ms` | `int` | Intervalo de aparicion. |
| `min_enemy_speed`, `max_enemy_speed` | `float` | Rango de velocidad. |
| `points_multiplier` | `int` | Multiplicador de puntos. |
| `required_kills` | `int` | Eliminaciones para subir de nivel. |
| `aggressive_movement` | `bool` | Movimiento agresivo (niveles 9-10). |

## Estado de aplicacion (`space_invaders/app/state.py`)

### GameState (Enum)

`START_SCREEN`, `PLAYING`, `GAME_OVER`.
