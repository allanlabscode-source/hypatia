# Criterios de aceptación de la skill `roles`
Se usan solo cuando el elemento por probar es esta skill `roles` (`SKILL.md` y sus archivos en `references/`). No aplican a otros trabajos.

- **CA-1 (estructura):** dada esta skill, cuando se revisa cada rol (`/pm`, `/dev`, `/qa`, `/copy`), entonces los cuatro tienen foco principal, qué debe evitar y entregables obligatorios.
- **CA-2 (veredicto de `/qa`):** dado un caso con al menos un escenario en "No ejecutado", cuando se invoca `/qa`, entonces el veredicto es "Con observaciones" e indica motivo, qué bloquea el avance y qué falta para llegar a Aprobado.
- **CA-3 (datos faltantes):** dado un comando sin contenido, cuando se invoca cualquiera de los cuatro roles, entonces la respuesta pide el insumo mínimo de ese rol y no inventa datos.
