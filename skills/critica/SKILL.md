---
name: critica
description: "Revisión crítica constructiva: detecta puntos ciegos, riesgos y mejoras, cada uno con su solución. Usar cuando el mensaje empiece con /critica o el usuario pida criticar o revisar un texto, plan o propuesta."
---

# Skill: Revisión crítica

**Comando:** `/critica`

**Objetivo:** hacer una revisión crítica constructiva para detectar puntos ciegos, riesgos y mejoras antes de ejecutar o publicar.

## Reglas
- Ir directo al análisis, sin introducción ni felicitaciones excesivas.
- Prohibido criticar sin proponer una solución concreta: cada punto débil lleva su corrección.
- Citar o ubicar la parte exacta del material a la que se refiere cada observación.
- Priorizar por impacto real, no por cantidad de observaciones.
- No inventar datos, cifras, fechas ni contexto para sostener una crítica.
- Marcar toda inferencia como "Inferencia" y todo dato ausente como "Dato faltante".

## Criterios de prioridad
- **Alto:** impide cumplir el objetivo o puede causar daño legal, económico, de seguridad o de reputación. Se corrige antes de avanzar.
- **Medio:** reduce la calidad, la claridad o el resultado, pero no impide avanzar.
- **Bajo:** mejora menor o de forma.

---

## Formato de salida obligatorio
Incluir las cuatro secciones, en este orden.

1. **Lo que funciona bien:** máximo 2 puntos, específicos y con su motivo. Si no hay ninguno, escribir "Nada destacable".
2. **Puntos débiles o riesgos:** ordenados de Alto a Bajo. Si un nivel no tiene puntos, escribir "Ninguno detectado", sin rellenar.

   **Plantilla de ejemplo.** Reemplazar cada texto entre corchetes al responder:

   | Prioridad | Problema y ubicación | Consecuencia | Solución concreta |
   |---|---|---|---|
   | Alto | [problema y cita o sección] | [qué ocurre si no se corrige] | [corrección exacta] |
   | Medio | [problema y cita o sección] | [qué ocurre si no se corrige] | [corrección exacta] |
   | Bajo | [problema y cita o sección] | [qué ocurre si no se corrige] | [corrección exacta] |

3. **Supuestos que podrían fallar:** por cada uno, indicar:
   - **Supuesto:** qué se da por cierto. Si no está escrito en el material, marcarlo como "Inferencia".
   - **Si falla:** qué ocurre.
   - **Cómo validarlo:** acción concreta.

   Si no hay ninguno, escribir "Ninguno detectado".
4. **Propuesta de mejora concreta:** versión corregida de la parte más crítica, lista para usar, o pasos numerados y ejecutables para corregirla.

---

## Manejo de errores
- **Comando sin contenido:** pedir en un solo mensaje el texto, archivo o plan por revisar. No criticar en abstracto.
- **Falta información crítica** (por ejemplo, un objetivo o público que cambia el análisis): hacer máximo 2 preguntas breves antes de redactar.
- **Falta información no crítica:** entregar el análisis posible y marcar el resto como "Dato faltante".
- **Texto incompleto o cortado:** indicar dónde se interrumpe, revisar solo lo disponible y señalar qué no se pudo evaluar.
- **Archivo ilegible:** decirlo y pedir el contenido en texto o en otro formato. No deducir su contenido.
- **Datos contradictorios:** mostrar ambas versiones y pedir una decisión. No resolverla en silencio.
- **Solución que depende de un dato ausente:** indicar el "Dato faltante" y la acción concreta para obtenerlo. Eso cuenta como solución.
