# Constitucion del proyecto Space Invaders

**Version**: 1.0.0
**Ratificada**: 2026-06-23
**Ultima enmienda**: 2026-06-23

Esta constitucion define los principios no negociables del proyecto. Tiene
prioridad sobre cualquier especificacion (`spec.md`) o plan (`plan.md`)
posterior. Cualquier desviacion debe justificarse explicitamente en la
seccion "Complejidad justificada" del plan correspondiente.

## Principios

### I. La logica de juego es pura y determinista

Las reglas del juego (balance de niveles, puntuacion, geometria, colisiones,
movimiento) se implementan como funciones puras y deterministas: misma
entrada, misma salida, sin efectos colaterales. La aleatoriedad se inyecta
mediante un `random.Random` explicito, nunca con estado global oculto.

### II. Separacion estricta por capas

El codigo se organiza en capas con dependencias unidireccionales:

```
app  ->  rendering / input  ->  domain  ->  rules / geometry  ->  (stdlib)
                                   \-> persistence
```

Una capa solo puede importar de capas iguales o inferiores. El dominio, las
reglas y la geometria NO conocen capas superiores.

### III. Pygame aislado en los bordes

`pygame` solo puede importarse en las capas `app`, `rendering` e `input`. Las
capas `domain`, `rules`, `geometry` y `persistence` deben ser independientes
de Pygame para poder probarse y razonarse sin abrir una ventana.

### IV. Spec-first: la especificacion va antes que el codigo

Ningun cambio de comportamiento se implementa sin actualizar primero la
especificacion (`specs/<feature>/spec.md`). El flujo es siempre
Constitution -> Specify -> Plan -> Tasks -> Implement.

### V. Cambios trazables y de comportamiento estable

Las refactorizaciones deben preservar el comportamiento observable salvo que
la spec indique lo contrario. Cada tarea de implementacion es trazable a un
requisito funcional (`RF-XXX`) de la spec.

## Restricciones tecnicas

- **Lenguaje**: Python 3.12+ (probado en 3.14).
- **Runtime**: Pygame >= 2.6.1 como unica dependencia de ejecucion.
- **Estilo**: type hints en firmas publicas, docstrings breves, `from
  __future__ import annotations` cuando aplique.

## Gobernanza

- Esta constitucion se versiona con semver: `MAJOR` para cambios o eliminacion
  de principios, `MINOR` para nuevos principios o secciones, `PATCH` para
  aclaraciones.
- Toda spec y plan debe verificar su cumplimiento antes de aprobarse.
- Ante conflicto entre un documento y la constitucion, prevalece la
  constitucion.
