# speckit.constitution

Crea o actualiza los principios rectores del proyecto en
`.specify/memory/constitution.md`.

## Que hacer

1. Lee la constitucion actual si existe en `.specify/memory/constitution.md`.
2. A partir de la peticion del usuario, define o refina principios no
   negociables (arquitectura, calidad, pruebas, estilo, restricciones).
3. Cada principio debe ser concreto y verificable; evita generalidades.
4. Escribe el resultado en `.specify/memory/constitution.md` e incrementa la
   version (semver) y la fecha de "Ultima enmienda".
5. Resume al usuario los cambios y su impacto en specs/planes existentes.

La constitucion tiene prioridad sobre cualquier spec o plan posterior.
