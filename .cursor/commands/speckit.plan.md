# speckit.plan

Genera el plan tecnico (el COMO) para una feature ya especificada.

## Que hacer

1. Lee el `spec.md` de la feature objetivo en `specs/<###-nombre>/`.
2. Lee `.specify/memory/constitution.md` y verifica que el enfoque la cumple.
3. Crea `plan.md` usando `.specify/templates/plan-template.md`: contexto
   tecnico, arquitectura por capas, decisiones tecnicas y verificacion de
   constitucion.
4. Si la feature tiene entidades de datos, crea `data-model.md` en la misma
   carpeta.
5. No empieces a escribir codigo; solo el plan y artefactos de diseno.

Devuelve la ruta del `plan.md` y resalta cualquier desviacion de la constitucion.
