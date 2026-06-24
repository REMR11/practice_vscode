# Space Invaders (Spec-Driven Development)

Juego arcade tipo Space Invaders hecho con Python + Pygame, reestructurado
siguiendo **Spec-Driven Development (SDD)** con la convencion de
[GitHub Spec Kit](https://github.github.io/spec-kit/).

## Como jugar

Requisitos: Python 3.12+ y las dependencias de `requirements.txt`.

```bash
pip install -r requirements.txt
python -m space_invaders   # o: python main.py
```

Controles: mover con WASD o flechas; disparar con clic izquierdo o barra
espaciadora (se apunta con el mouse); `ENTER` para empezar/reiniciar; `ESC`
para salir.

## Flujo Spec-Driven Development

El proyecto pone las especificaciones en el centro. El flujo es:

```
Constitution -> Specify -> Plan -> Tasks -> Implement
```

- `.specify/memory/constitution.md`: principios no negociables del proyecto.
- `.specify/templates/`: plantillas de spec, plan y tareas.
- `specs/001-space-invaders/`: especificacion del juego (`spec.md`, `plan.md`,
  `tasks.md`, `data-model.md`).
- `.cursor/commands/speckit.*.md`: comandos para ejecutar el flujo en Cursor
  (`/speckit.constitution`, `/speckit.specify`, `/speckit.plan`,
  `/speckit.tasks`, `/speckit.implement`).

Para nuevas funcionalidades: primero la spec, luego el plan, luego las tareas
y por ultimo la implementacion. Ningun cambio de comportamiento se hace sin
actualizar antes la especificacion.

> Alternativa con CLI oficial (requiere `uv`/red):
> `uvx --from git+https://github.com/github/spec-kit.git specify init . --integration cursor-agent`

## Arquitectura por capas

El paquete `space_invaders/` separa responsabilidades con dependencias
unidireccionales (`app -> rendering/input -> domain -> rules/geometry`, con
`persistence` como hoja):

```
space_invaders/
  __main__.py          # python -m space_invaders
  domain/              # entidades (Player, Enemy, Projectile) y poderes
  rules/               # constantes (settings) y balance por nivel (levels)
  geometry/            # vectores y colisiones (funciones puras)
  persistence/         # ranking de mejor puntuacion
  rendering/           # fondo, HUD y pantallas
  input/               # teclado/mouse -> intenciones
  app/                 # estados y bucle principal (game_manager)
```

Las capas `rules`, `geometry` y `persistence` no dependen de Pygame y pueden
importarse/probarse sin abrir una ventana.
