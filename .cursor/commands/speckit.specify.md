# speckit.specify

Crea la especificacion funcional de una nueva feature (el QUE y el PORQUE).

## Que hacer

1. Determina el siguiente numero de feature revisando `specs/` (p.ej. `002`).
2. Crea la carpeta `specs/<###-nombre-corto>/` y dentro `spec.md` usando
   `.specify/templates/spec-template.md` como base.
3. Rellena historias de usuario, requisitos funcionales (`RF-XXX`),
   requisitos no funcionales y criterios de aceptacion a partir de la
   descripcion del usuario.
4. NO incluyas stack ni detalles de implementacion (eso es para `/speckit.plan`).
5. Marca con `[NECESITA CLARIFICACION: ...]` cualquier ambiguedad relevante.
6. Respeta los principios de `.specify/memory/constitution.md`.

Devuelve la ruta del `spec.md` creado y las ambiguedades pendientes, si las hay.
