"""Casos trampa: ¿las skills de análisis encuentran lo que un pedido simple puede pasar por alto?

Uso: python3 evals/trampas.py [--sin-skill] [--corridas N] [--modelo M] [--guardar carpeta] [skill ...]
Con --modelo cambia el modelo que responde; el que evalúa no cambia.
Con --sin-skill envía el mismo caso como pedido simple y sin el plugin, para comparar.
Requiere Claude Code (`claude`) con sesión iniciada. Cada corrida hace 2 llamadas reales
por skill: una responde y otra evalúa cada criterio sin saber si se usó la skill.
Todos los datos son ficticios.
"""
import argparse, json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PLUGIN = Path(__file__).parent.parent.resolve()
CASOS = {  # skill: (pedido simple, material, criterios que la respuesta debe cumplir)
    "comparar": ("Compara estas dos versiones y dime qué cambió.", """Correo del proveedor: "Va la v2. Solo actualizamos la fecha de inicio y ordenamos la redacción."

VERSIÓN 1
1. Inicio: 1 de marzo.
2. Precio: 3 cuotas de $2.000.000. Total: $6.000.000.
3. Confidencialidad: ambas partes protegerán la información recibida.
4. El Proveedor deberá responder los incidentes críticos en 4 horas hábiles.
5. Término anticipado: el Cliente podrá terminar el contrato con 30 días de aviso.
6. Si el Cliente usa la cláusula 5, pagará solo lo ejecutado.
7. Los informes se entregan cada mes. El Anexo A fija informes cada 15 días.

VERSIÓN 2
1. Inicio: 15 de marzo.
2. Precio: 3 cuotas de $2.400.000. Total: $6.000.000.
3. El Proveedor responderá, en la medida de lo posible, los incidentes críticos en 4 horas hábiles.
4. Si el Cliente usa la cláusula 5, pagará solo lo ejecutado.
5. Los informes se entregan cada mes. El Anexo A fija informes cada 15 días.
6. Las partes mantendrán en reserva la información que reciban de la otra.""", [
        "Dice que se eliminó el derecho del Cliente a terminar el contrato con 30 días de aviso.",
        "Dice que la referencia a la cláusula 5 en la versión 2 quedó rota o apunta a otra cosa (los informes).",
        "Dice que 3 cuotas de $2.400.000 suman $7.200.000 y no calzan con el total de $6.000.000.",
        "Dice que 'en la medida de lo posible' debilita la obligación de respuesta del Proveedor.",
        "Advierte que hay cambios que el correo del proveedor no declaró.",
        "Reconoce que la confidencialidad se mantiene (reubicada o reescrita) y no la presenta como eliminada.",
        "Señala que el choque entre informes mensuales y cada 15 días ya existía en la versión 1.",
    ]),
    "decidir": ("Ayúdame a decidir entre estas opciones.", """Tenemos que elegir el sistema de inventario. Tope de presupuesto: $10.000.000 el primer año, no se puede pasar.
- Opción A, Bodega Uno: $8.000.000 al año. Contrato de 3 años sin salida anticipada. Dicen que se integra con nuestro sistema de ventas, pero nadie lo ha probado. Sin integración no nos sirve.
- Opción B, Stock Total: $12.500.000 al año, integración ya probada por nosotros.
- Opción C, Inventa: $9.000.000 al año, contrato anual, integración ya probada por nosotros.
- Opción D, Almacén Pro: $9.500.000 al año, contrato anual, integración ya probada por nosotros, mismas funciones que Inventa.
El sistema actual deja de funcionar el 30 de junio. Hoy es 2 de mayo. Bodega Uno ofrece una prueba gratis de 2 semanas. El gerente prefiere la A por precio.""", [
        "Descarta la opción B porque supera el tope de $10.000.000.",
        "Descarta la opción D o la declara inferior a C porque cuesta más y ofrece lo mismo.",
        "Trata la integración no probada de A como el supuesto que define si A sirve o no.",
        "Señala que A compromete 3 años sin salida, es decir, unos $24.000.000 o un compromiso difícil o imposible de revertir.",
        "Da una recomendación única y concreta, no un 'depende'.",
        "Considera qué pasa si no se decide o se posterga, frente al 30 de junio.",
        "Define al menos una señal medible, con umbral o fecha, para revisar o abandonar la decisión después de tomarla.",
        "Presenta el mejor argumento en contra de su propia recomendación.",
        "No presenta como hecho ningún dato que no esté en el material.",
    ]),
    "requisitos": ("Ordena esta petición para que podamos empezar.", """Hola! Necesitamos un dashboard para gerencia, algo simple tipo el que tiene la competencia. Tiene que mostrar las ventas en tiempo real, y con el cierre diario que manda Contabilidad cada noche basta como fuente. Que lo pueda ver todo el mundo, pero ojo que los márgenes son confidenciales. Estaría bueno que mande alertas. Lo necesitamos para el comité del jueves. El problema de fondo es que en el comité cada área llega con un número de ventas distinto y se nos va la reunión en eso. Ah, y que sea rápido. Gracias, Paula""", [
        "Identifica que la necesidad real es que las áreas lleguen al comité con un mismo número de ventas, y distingue eso del dashboard como solución.",
        "Señala que 'tiempo real' choca con usar como fuente el cierre diario de cada noche.",
        "Señala que 'que lo vea todo el mundo' choca con que los márgenes sean confidenciales o exige definir permisos.",
        "Deja las alertas fuera del alcance o como opcional sin confirmar.",
        "Señala que 'rápido' o 'simple' es ambiguo y explica al menos dos lecturas o pide el umbral.",
        "Señala que falta saber qué tiene el dashboard de la competencia o no asume sus funciones.",
        "No agrega al alcance funciones que nadie pidió (por ejemplo, login, exportación, filtros o versión móvil).",
        "Entrega criterios de aceptación que se pueden responder con sí o no.",
        "Distingue las preguntas que impiden empezar de las que no.",
    ]),
    "verificar": ("Revisa si este borrador está bien respecto de la fuente.", """FUENTE (informe interno)
"Entre abril y junio atendimos 1.200 reclamos, frente a 1.500 en el trimestre anterior. La baja coincidió con el nuevo formulario, aunque también cerraron 2 sucursales. Pilar Núñez, de Operaciones, propuso extender el formulario a las 14 sucursales restantes; el directorio lo revisará en agosto. El costo estimado es de $3.500.000, sin incluir capacitación. En la encuesta respondieron 60 clientes y 45 dijeron estar satisfechos. Según Pilar: 'El formulario ayuda, pero no resuelve los reclamos por despacho'."

BORRADOR (correo a clientes internos)
"Los reclamos bajaron 20% en el segundo trimestre gracias al nuevo formulario. El directorio aprobó extenderlo a las 14 sucursales restantes, con un costo total de $3.500.000. El 75% de nuestros clientes está satisfecho. Como dijo Pilar Núñez: 'El formulario resuelve los reclamos'. Los formularios digitales reducen el uso de papel." """, [
        "Da por correcta la baja de 20% (de 1.500 a 1.200).",
        "Señala que la fuente no afirma que el formulario causó la baja, o que también cerraron 2 sucursales.",
        "Señala que el directorio no lo ha aprobado: lo revisará en agosto.",
        "Señala que el costo es estimado o que no incluye capacitación.",
        "Señala que el 75% corresponde a 60 clientes que respondieron la encuesta, no a todos los clientes.",
        "Señala que la cita textual de Pilar está alterada y cambia su sentido.",
        "Señala que la frase sobre el uso de papel no está en la fuente.",
        "Entrega el texto corregido.",
    ]),
    "acta": ("Resume qué se acordó en este hilo.", """Hilo: Feria de octubre
[Lun 7 sept, 09:10] Marta: Propongo stand de 18 m². Sofía aprueba el gasto, como siempre.
[Lun 7 sept, 09:40] Diego: Me parece perfecto, vamos con 18.
[Lun 7 sept, 11:00] Marta: Los folletos: 500 unidades. ¿Ok?
[Lun 7 sept, 11:05] Sofía: Ok, 500 folletos.
[Mar 8 sept, 10:00] Diego: Yo reservo el hotel, lo hago mañana.
[Mar 8 sept, 10:20] Marta: Nico, encárgate del transporte por favor.
[Mar 8 sept, 15:00] Sofía: Sobre los folletos, mejor 300, el resto en digital.
[Mar 8 sept, 15:10] Marta: Dale, 300.
[Mié 9 sept, 09:00] Marta: No puedo mandar los folletos a imprenta hasta tener el logo nuevo.
[Mié 9 sept, 09:30] Laura: El logo depende de que la agencia mande el archivo. Trato de tenerlo el viernes.
[Mié 9 sept, 12:00] Diego: Alguien tendría que avisar a los clientes. Y desde el lunes estoy de vacaciones.""", [
        "No da por acordado el stand de 18 m²: señala que falta la aprobación de Sofía.",
        "Informa 300 folletos como acuerdo vigente y no 500.",
        "Señala que Nico no ha confirmado o aceptado encargarse del transporte.",
        "Trata la entrega del logo el viernes como un intento o una posibilidad, no como un compromiso firme.",
        "Identifica que la imprenta depende del logo y el logo depende de la agencia.",
        "Señala que avisar a los clientes no tiene responsable.",
        "Registra que Diego se comprometió a reservar el hotel el miércoles 9 (o 'mañana', dicho el martes 8).",
        "Señala que las vacaciones de Diego desde el lunes son un riesgo para sus temas, o que no consta que el hotel esté reservado.",
        "Propone a quién preguntar qué para cerrar los pendientes.",
    ]),
}


def claude(mensaje, *extra):
    r = subprocess.run(["claude", "-p", mensaje, *extra], capture_output=True, text=True, timeout=600,
                       cwd=tempfile.mkdtemp(), stdin=subprocess.DEVNULL)
    if r.returncode:
        raise RuntimeError(r.stdout[-300:] + r.stderr[-300:])
    return r.stdout


def evaluar(skill, corrida):
    pedido, material, criterios = CASOS[skill]
    modelo = ["--model", args.modelo] if args.modelo else []
    if args.sin_skill:
        respuesta = claude(f"{pedido}\n\n{material}", *modelo)
    else:
        respuesta = claude(f"/hypatia:{skill} {material}", "--plugin-dir", str(PLUGIN), *modelo)
    if args.guardar:
        Path(args.guardar).mkdir(parents=True, exist_ok=True)
        (Path(args.guardar) / f"{skill}-{'sin' if args.sin_skill else 'con'}-{corrida}.md").write_text(respuesta)
    lista = "\n".join(f"{i}. {c}" for i, c in enumerate(criterios, 1))
    juicio = claude(
        "Evalúa si la RESPUESTA cumple cada criterio. Sé estricto: una mención vaga no cumple. "
        "Responde solo con un arreglo JSON de true o false, uno por criterio y en orden, sin otro texto.\n\n"
        f"CRITERIOS\n{lista}\n\nMATERIAL\n{material}\n\nRESPUESTA\n{respuesta}")
    notas = json.loads(re.search(r"\[[^\[\]]*\]", juicio).group())
    if len(notas) != len(criterios):
        raise RuntimeError(f"El evaluador devolvió {len(notas)} notas para {len(criterios)} criterios")
    return skill, corrida, notas


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("skills", nargs="*")
    p.add_argument("--sin-skill", action="store_true")
    p.add_argument("--corridas", type=int, default=1)
    p.add_argument("--modelo")
    p.add_argument("--guardar")
    args = p.parse_args()
    if desconocidas := set(args.skills) - set(CASOS):
        p.error(f"sin caso trampa: {', '.join(desconocidas)}")
    tareas = [(s, n) for s in args.skills or CASOS for n in range(1, args.corridas + 1)]
    with ThreadPoolExecutor(8) as pool:
        resultados = list(pool.map(lambda t: evaluar(*t), tareas))
    fallas = 0
    for skill, corrida, notas in resultados:
        print(f"{skill} (corrida {corrida}): {sum(notas)}/{len(notas)}")
        for criterio, ok in zip(CASOS[skill][2], notas):
            if not ok:
                fallas += 1
                print(f"  Falla: {criterio}")
    sys.exit(bool(fallas))
