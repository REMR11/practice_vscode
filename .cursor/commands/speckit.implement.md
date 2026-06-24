# speckit.implement

Ejecuta las tareas de una feature segun su plan.

## Que hacer

1. Lee `tasks.md`, `plan.md` y `spec.md` de la feature objetivo.
2. Implementa las tareas en orden de dependencia, respetando la arquitectura
   del plan y los principios de `.specify/memory/constitution.md`.
3. Marca cada tarea como completada en `tasks.md` a medida que avanzas.
4. Al terminar, verifica los criterios de aceptacion del `spec.md` y ejecuta
   los smoke checks pertinentes (imports, compilacion).

No cambies el comportamiento sin actualizar antes la spec correspondiente.
