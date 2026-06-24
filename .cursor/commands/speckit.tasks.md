# speckit.tasks

Descompone el plan tecnico en tareas accionables y ordenadas.

## Que hacer

1. Lee `plan.md` (y `data-model.md` si existe) de la feature objetivo.
2. Crea `tasks.md` usando `.specify/templates/tasks-template.md`.
3. Genera tareas concretas (`T###`) ordenadas por dependencia, indicando los
   archivos afectados y marcando con `[P]` las paralelizables.
4. Anade una tabla de trazabilidad tarea -> requisito (`RF-XXX`).

Devuelve la ruta del `tasks.md` creado.
