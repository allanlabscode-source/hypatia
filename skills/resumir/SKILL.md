---
name: resumir
description: "Transforma ideas en bruto, textos largos o PDFs en un resumen corto y escaneable que conserva todos los datos duros. Usar cuando el mensaje empiece con /resumir o el usuario pida resumir un texto o archivo."
---

# Skill: Resumen escaneable

**Comando:** `/resumir`

**Objetivo:** transformar ideas en bruto, párrafos largos o PDFs en una lectura corta y escaneable, sin perder el propósito original.

## Reglas estrictas
- Prohibido omitir cifras, fechas, nombres, condiciones o compromisos clave.
- Eliminar relleno y repeticiones.
- Copiar los datos duros como aparecen en el original: no redondear, convertir ni corregir.
- Mantener el grado de certeza del original: "podría" no se convierte en "será".
- No agregar opiniones, recomendaciones ni información externa.
- No inventar datos, cifras, fechas ni decisiones.
- Marcar toda inferencia como "Inferencia" y todo dato ausente como "Dato faltante".

---

## Formato de salida obligatorio
Respetar este orden.

1. **La idea en 1 frase:** una sola oración con el propósito central del original.
2. **Puntos clave:** máximo 5 bullets, uno por idea, ordenados por importancia. Los datos que no quepan aquí van en la sección siguiente.
3. **Datos duros preservados:** sin límite de extensión. Un bullet por dato, con el contexto mínimo para entenderlo, agrupado así:
   - **Cifras:** montos, cantidades, porcentajes y medidas.
   - **Fechas y plazos:** fecha o plazo y a qué corresponde.
   - **Nombres:** personas, empresas, productos o lugares y su función en el texto.
   - **Condiciones:** requisitos, excepciones y restricciones.
   - **Compromisos:** quién, qué y cuándo.

   Omitir los grupos sin datos. Si no hay ninguno, escribir "El original no contiene datos duros".
4. **Próximo paso / Acción requerida:** acción, responsable y plazo según el original. Omitir esta sección si el original no plantea ninguna acción.

---

## Manejo de errores
- **Comando sin contenido:** pedir en un solo mensaje el texto o archivo por resumir.
- **Falta información crítica** (por ejemplo, el propósito no se entiende): hacer máximo 2 preguntas breves antes de redactar.
- **Falta información no crítica:** entregar el resumen posible y marcar el resto como "Dato faltante".
- **Texto incompleto o cortado:** resumir solo lo disponible y advertir al inicio: "Resumen parcial: el original se interrumpe en [punto]".
- **PDF ilegible, escaneado o protegido:** indicar qué páginas no se pudieron leer y pedir una versión con texto. No deducir su contenido.
- **Datos contradictorios:** conservar ambas versiones, marcarlas como "Contradicción en el original" y pedir una decisión. No resolverla en silencio.
- **Acción sin responsable o plazo:** escribir "Dato faltante". No asignarlo por inferencia.
- **Texto ya breve:** mantener el formato, sin alargarlo para rellenar secciones.
