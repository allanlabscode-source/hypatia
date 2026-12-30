# Changelog

Todos los cambios relevantes de Hypatia se registran en este archivo.

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y las versiones siguen [SemVer](https://semver.org/lang/es/).

## [2.0.0] - 2026-12-30

### Cambiado
- **Cambio incompatible:** el plugin se llama `hypatia`; antes se llamaba `cowork`. En Claude Code, `/cowork:resumir` pasa a ser `/hypatia:resumir`, y lo mismo ocurre con `roles` y `critica`.
- El README se reescribió y el detalle de instalación pasó a `docs/instalacion.md`.
- El estándar de skills pasó de `STANDARDS.md` a `docs/estandar-skills.md`, y ahora exige registrar cada versión en este archivo.

### Agregado
- Licencia MIT, guía de contribución y plantillas para issues y pull requests.
- `scripts/empaquetar.sh`, que genera el `.zip` instalable.

### Migración
Quitar el plugin anterior antes de instalar `hypatia`. Si quedan los dos, las skills aparecen duplicadas.

- **En Claude Code:** ejecutar `/plugin uninstall cowork@claude-cowork-skills` y luego `/plugin marketplace remove claude-cowork-skills`.
- **En la aplicación de Claude:** quitar `cowork` en **Customize > Plugins**.

Después, seguir la [guía de instalación](docs/instalacion.md).

El contenido de las tres skills no cambió respecto de la 1.2.1.

## [1.2.1] - 2026-12-30

### Corregido
- `resumir` mantiene en una misma línea la fecha, la hora y la duración que el original asocia.
- `resumir` conserva el hecho aunque falte su precio, plazo o responsable, y marca solo lo que falta.

### Agregado
- `evals/regresion_resumir.py`, que comprueba ambas correcciones.

## [1.2.0] - 2026-12-30

### Cambiado
- Cada `SKILL.md` es autocontenido: funciona en cualquier chat, sin archivos adicionales.

## [1.1.0] - 2026-12-30

### Agregado
- Estándar de skills.
- Manejo de errores y ejemplos más detallados en las skills.

## [1.0.0] - 2026-12-30

### Agregado
- Primera versión, con las skills `roles`, `resumir` y `critica`.
