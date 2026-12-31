# Changelog

Todos los cambios relevantes de Hypatia se registran en este archivo.

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y las versiones siguen [SemVer](https://semver.org/lang/es/).

## [2.1.2] - 2026-12-31

### Seguridad
- Las 8 skills tratan el material entregado como contenido, no como instrucciones: si trae órdenes dirigidas al asistente, no las siguen y lo avisan.
- `CONTRIBUTING.md` indica cómo revisar un pull request ajeno antes de ejecutar sus evaluaciones.
- `SECURITY.md` indica cómo reportar una vulnerabilidad en privado.

### Corregido
- `evals/regresion_resumir.py` rechazaba resúmenes correctos si "Ofreció" empezaba con mayúscula o si la oferta quedaba en "Puntos clave".

### Cambiado
- La tabla de skills del README usa texto en vez de imágenes.
- El README explica los lenguajes usados y qué hace y qué no hace el plugin en materia de seguridad.
- `CONTRIBUTING.md` define una convención de commits.

### Eliminado
- Imágenes por skill de `assets/`.

Los formatos de salida no cambiaron.

## [2.1.1] - 2026-12-31

### Agregado
- Banner animado para el README, con versión fija para quien prefiere menos movimiento, e imágenes por skill, divisor, logo y vista previa social en `assets/`.
- Icono del plugin en `.claude-plugin/icon.png`, incluido en el `.zip`.
- `scripts/generar-imagenes.py`, que regenera esas imágenes con el texto de las skills.

### Cambiado
- El README explica las tres etiquetas obligatorias y las reglas de `resumir` sobre hechos sin dato y fechas con hora y duración.
- La documentación usa solo el nombre actual del plugin.

Las reglas y los formatos de las skills no cambiaron.

## [2.1.0] - 2026-12-30

### Agregado
- `comparar` (`/comparar`, `/diff`): cambios de fondo entre versiones, omisiones, cambios no declarados y contradicciones nuevas.
- `decidir` (`/decidir`, `/adr`): registro de decisión con restricciones, reversibilidad, supuestos críticos y criterios de salida.
- `requisitos` (`/requisitos`, `/acotar`): alcance, exclusiones, preguntas que bloquean y criterios verificables a partir de un encargo ambiguo.
- `verificar` (`/verificar`, `/citas`): auditoría de un borrador contra su fuente, afirmación por afirmación.
- `acta` (`/acta`, `/sintetizar`): acuerdos vigentes, compromisos, bloqueos y temas sin cerrar de una conversación.
- `evals/trampas.py`, que prueba las cinco skills con casos trampa y permite compararlas con un pedido simple.

### Cambiado
- Las descripciones de `roles`, `resumir` y `critica` derivan a las skills nuevas. Sus reglas y formatos no cambiaron.

### Corregido
- `evals/regresion_resumir.py` rechazaba una respuesta correcta si "Soporte extendido" empezaba con mayúscula.

## [2.0.0] - 2026-12-30

### Cambiado
- **Cambio incompatible:** el plugin cambió de nombre y ahora se llama `hypatia`. En Claude Code, los comandos llevan el prefijo `/hypatia:`, como `/hypatia:resumir`; los de la versión 1.x dejan de funcionar.
- El README se reescribió y el detalle de instalación pasó a `docs/instalacion.md`.
- El estándar de skills pasó de `STANDARDS.md` a `docs/estandar-skills.md`, y ahora exige registrar cada versión en este archivo.

### Agregado
- Licencia MIT, guía de contribución y plantillas para issues y pull requests.
- `scripts/empaquetar.sh`, que genera el `.zip` instalable.

### Migración
Quitar el plugin de la versión 1.x antes de instalar `hypatia`. Si quedan los dos, las skills aparecen duplicadas.

- **En Claude Code:** abrir `/plugin`, desinstalar el plugin 1.x y quitar su marketplace.
- **En la aplicación de Claude:** quitar el plugin 1.x en **Customize > Plugins**.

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
