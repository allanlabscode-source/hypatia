# Hypatia

**Lo que falta, se marca. Lo que se afirma, se prueba.**

[![Versión](https://img.shields.io/badge/versi%C3%B3n-2.1.0-blue)](CHANGELOG.md)
[![Licencia](https://img.shields.io/badge/licencia-MIT-green)](LICENSE)
[![Estado](https://img.shields.io/badge/estado-estable-brightgreen)](CHANGELOG.md)

Hypatia es un plugin de Claude con ocho skills en español para acotar, planificar, decidir, desarrollar, probar, redactar, resumir, comparar, criticar y verificar. Cada skill tiene un formato de salida fijo y reglas explícitas contra los datos inventados.

## Qué problema resuelve

Al pedir un resumen, un plan o una revisión a un modelo de lenguaje, el resultado puede cambiar de estructura en cada intento, perder una cifra o completar un dato que nadie entregó. Hypatia fija qué debe contener cada respuesta y qué hacer cuando falta información.

## Skills

| Skill | Comandos | Entrega |
|---|---|---|
| [`roles`](skills/roles/SKILL.md) | `/pm`, `/dev`, `/qa`, `/copy` | Los entregables del rol elegido: alcance y criterios, solución técnica, pruebas con veredicto o textos listos para usar |
| [`resumir`](skills/resumir/SKILL.md) | `/resumir` | Un resumen escaneable que conserva cifras, fechas, nombres, condiciones y compromisos |
| [`critica`](skills/critica/SKILL.md) | `/critica` | Puntos débiles priorizados, cada uno con una solución concreta |
| [`acta`](skills/acta/SKILL.md) | `/acta`, `/sintetizar` | Acuerdos vigentes, compromisos con dueño y firmeza, bloqueos y lo que quedó sin cerrar en una conversación |
| [`requisitos`](skills/requisitos/SKILL.md) | `/requisitos`, `/acotar` | Alcance, exclusiones, preguntas que bloquean y criterios verificables a partir de un encargo ambiguo |
| [`comparar`](skills/comparar/SKILL.md) | `/comparar`, `/diff` | Cambios de fondo entre versiones, omisiones, cambios no declarados y contradicciones nuevas |
| [`decidir`](skills/decidir/SKILL.md) | `/decidir`, `/adr` | Una recomendación con su reversibilidad, el supuesto que la cambiaría y criterios de salida |
| [`verificar`](skills/verificar/SKILL.md) | `/verificar`, `/citas` | Cada afirmación de un borrador contrastada con su fuente, y el texto corregido |

### Cómo se encadenan

| Situación | Orden sugerido |
|---|---|
| Llega un encargo confuso | `/requisitos`, `/pm`, `/critica`, `/dev`, `/qa` |
| Llega un hilo o una reunión | `/acta`, `/decidir` si hay desacuerdo, `/pm` |
| Llega una versión nueva de un documento | `/comparar`, `/critica`, `/decidir` |
| Se va a enviar o publicar un texto | `/copy` o `/resumir`, `/verificar` |

Cada skill también funciona sola.

## Principios de diseño

- **No inventar.** Lo que no está en el material se marca como `Dato faltante`; lo que se deduce, como `Inferencia`.
- **No resolver contradicciones en silencio.** Se muestran ambas versiones, marcadas como `Contradicción en el original`, y se pide una decisión.
- **Exigir evidencia.** `/qa` solo marca "Pasa" si hay evidencia. Sin ejecución, el veredicto es "Con observaciones".
- **Funcionar en cualquier chat.** Cada `SKILL.md` contiene todas sus reglas y no depende de otros archivos.

Estas reglas guían al modelo, pero no garantizan el resultado. Revisa los datos importantes antes de usarlos.

## Instalación

### En Claude Code

Requiere [Claude Code](https://code.claude.com/docs) instalado y con sesión iniciada. Dentro de una sesión, escribe:

```text
/plugin marketplace add allanlabscode-source/hypatia
/plugin install hypatia@hypatia
```

### En la aplicación de Claude

1. Descarga `hypatia-2.1.0.zip` desde [Releases](https://github.com/allanlabscode-source/hypatia/releases).
2. Activa la ejecución de código en **Settings > Capabilities**.
3. Abre **Customize > Plugins > Add > Upload plugin** y sube el `.zip`.

La [guía de instalación](docs/instalacion.md) explica cómo cargar skills sueltas y cómo usarlas sin plugin. Si vienes de la versión 1.x, sigue antes los [pasos de migración](CHANGELOG.md#migración).

## Uso rápido

En cualquier chat, pide la tarea con tus palabras:

```text
Actúa como QA y revisa esta pantalla: …
Resume estas notas sin perder ningún dato: …
Critica este plan antes de que lo envíe: …
¿Qué quedó acordado en este hilo y quién hace qué? …
Acota este encargo antes de planificarlo: …
¿Qué cambió entre estas dos versiones? …
Ayúdame a elegir entre estas opciones: …
Comprueba que este borrador sea fiel a la fuente: …
```

En Claude Code también puedes invocar cada skill por su nombre:

```text
/hypatia:roles qa …
/hypatia:resumir …
/hypatia:critica …
/hypatia:acta …
/hypatia:requisitos …
/hypatia:comparar …
/hypatia:decidir …
/hypatia:verificar …
```

`/pm`, `/dev`, `/qa` y `/copy` son modos de la skill `roles`, no entradas separadas del menú. Los segundos nombres de las demás, como `/diff` o `/adr`, tampoco lo son: funcionan al escribirlos en el mensaje.

### Ejemplo: resumir una reunión

Los datos son ficticios. La salida es una respuesta real de la versión 2.0.0 y puede variar entre ejecuciones.

**Entrada**

```text
/hypatia:resumir Reunión del 3 de marzo: Ana dijo que el portal podría salir el 15 de abril si legal aprueba los textos. Hay $4.200.000 de presupuesto. Alguien tiene que avisar a soporte.
```

**Salida**

> **La idea en 1 frase:** el portal podría salir el 15 de abril si legal aprueba los textos.
>
> **Puntos clave**
> - La salida depende de que legal apruebe los textos.
> - Hay $4.200.000 de presupuesto.
> - Falta avisar a soporte, sin responsable definido.
>
> **Datos duros preservados**
> - **Cifras:** $4.200.000 de presupuesto.
> - **Fechas y plazos:**
>   - 3 de marzo: reunión.
>   - 15 de abril: posible salida del portal.
> - **Nombres:** Ana, informó la posible salida del portal.
> - **Condiciones:** legal debe aprobar los textos para que el portal pueda salir el 15 de abril.
>
> **Próximo paso / Acción requerida**
> - Avisar a soporte. Responsable: Dato faltante. Plazo: Dato faltante.

### Ejemplo: revisar con `/qa` sin pruebas ejecutadas

**Entrada**

```text
/hypatia:roles qa Pantalla de login. CA-1: con clave correcta, el usuario entra al panel. CA-2: con clave errada, aparece un mensaje de error.
```

**Extracto de la salida**

> **Con observaciones:** los criterios tienen vacíos y ningún escenario se ha ejecutado.
>
> - **Motivo:** Vacío y Sin ejecución.
> - **Bloquea el avance:** Nada confirmado.

## Estructura del repositorio

```text
.claude-plugin/   Manifiestos del plugin y de su marketplace
.github/          Plantillas de issues y pull requests
docs/             Guía de instalación y estándar de skills
evals/            Evaluaciones con llamadas reales al modelo
scripts/          Empaquetado del plugin
skills/           Una carpeta por skill, con su SKILL.md
```

## Evaluaciones

Requieren Python 3.9 o superior y Claude Code con sesión iniciada. Hacen llamadas reales al modelo, que consumen uso de tu cuenta.

```bash
claude plugin validate .             # Valida los manifiestos y las skills
python3 evals/activacion.py          # 29 casos: ¿se activa la skill correcta?
python3 evals/regresion_resumir.py   # 3 corridas: formato y datos de resumir
python3 evals/trampas.py             # 5 casos trampa: acta, comparar, decidir, requisitos y verificar
```

Para comparar con un pedido simple, ejecuta también `python3 evals/trampas.py --sin-skill`. Otro modelo evalúa las respuestas, así que el resultado orienta, pero no reemplaza tu lectura.

`roles` y `critica` tienen evaluación de activación, pero todavía no de formato de salida.

## Contribuir

Lee [CONTRIBUTING.md](CONTRIBUTING.md) para proponer un cambio y el [estándar de skills](docs/estandar-skills.md) para crear o modificar una skill.

## Licencia

[MIT](LICENSE)
