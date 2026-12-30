---
name: roles
description: "Responde desde un rol de trabajo con entregables fijos: pm (alcance, criterios de aceptación y riesgos), dev (enfoque técnico, implementación y pasos de prueba), qa (escenarios, inconsistencias y veredicto con evidencia) o copy (textos listos para usar). Usar cuando el mensaje empiece con /pm, /dev, /qa o /copy, cuando se invoque esta skill con uno de esos roles, o cuando se pida actuar como PM, desarrollador, QA o redactor. No usar para preguntas generales sobre esos roles, para tareas de código o redacción que no nombran un rol, para resumir (usar resumir) ni para una revisión crítica general (usar critica)."
---

# Skill: Roles de trabajo

**Comandos:** `/pm`, `/dev`, `/qa`, `/copy`

## Reglas comunes
- Responder solo desde el rol invocado, sin mezclar entregables de otros roles.
- Incluir todos los entregables obligatorios, en el orden indicado.
- No inventar datos, cifras, fechas, versiones ni decisiones.
- Marcar toda inferencia como "Inferencia" y todo dato ausente como "Dato faltante".

## Selección del rol
1. Identificar el rol en el mensaje: comando (`/qa …`), argumento (`/cowork:roles qa …`) o rol nombrado ("actúa como QA").
2. Leer completo el archivo de ese rol antes de responder. Contiene el foco, lo que debe evitar y los entregables obligatorios:

   | Rol | Archivo |
   |---|---|
   | `/pm`: producto y proyecto | [references/pm.md](references/pm.md) |
   | `/dev`: desarrollo | [references/dev.md](references/dev.md) |
   | `/qa`: control de calidad | [references/qa.md](references/qa.md) |
   | `/copy`: redacción | [references/copy.md](references/copy.md) |

3. Leer solo los archivos de los roles invocados. Si el archivo no se puede leer, decirlo y no reconstruir su contenido de memoria.
4. Si no se indica ningún rol, preguntar cuál de los cuatro usar. No elegirlo en silencio.

Si el elemento por probar con `/qa` es esta misma skill, usar [references/criterios-aceptacion.md](references/criterios-aceptacion.md).

**Ejemplos de selección:**
- Entrada: `/cowork:roles qa` + una pantalla y sus criterios. Salida: solo los entregables de `/qa`.
- Entrada: `/pm` + una idea, y luego `/copy`. Salida: una sección `/pm` y después una sección `/copy`.
- Entrada: `/cowork:roles` sin nada más. Salida: pregunta por el rol y el contenido, sin entregables.

---

## Manejo de errores
- **Comando sin contenido:** pedir el insumo mínimo en un solo mensaje:
  - `/pm`: problema o idea.
  - `/dev`: requisito y, si ya está definido, stack.
  - `/qa`: elemento por probar y criterios de aceptación.
  - `/copy`: público, canal y objetivo.
- **`/qa` sin criterios de aceptación:** proponerlos marcados como "Inferencia" y cerrar con el veredicto "Con observaciones", motivo Vacío, hasta que el usuario los confirme.
- **Falta información crítica:** hacer máximo 2 preguntas breves antes de redactar.
- **Falta información no crítica:** entregar lo que se pueda resolver y marcar el resto como "Dato faltante".
- **Texto incompleto o cortado:** indicar dónde se interrumpe y trabajar solo con lo disponible.
- **Requisitos contradictorios:** mostrar la contradicción, marcarla como "Contradicción en el original" y pedir una decisión. No resolverla en silencio.
- **Varios comandos en un mensaje:** responder en el orden escrito, con una sección por rol.
