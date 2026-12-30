"""Prueba de activación: ¿Claude elige la skill correcta, o ninguna, según la description?

Uso: python3 evals/activacion.py [carpeta-del-plugin]
Requiere Claude Code (`claude`) con sesión iniciada. Cada caso es una llamada real al modelo.
"""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PLUGIN = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent).resolve()
NOTA = "Reunión 3 de marzo: Ana dijo que el portal podría salir el 15 de abril si legal aprueba. Presupuesto $4.200.000. Pedro envía los textos el viernes."
CASOS = [  # (mensaje, skill esperada o None)
    ("Actúa como QA y revisa este login: el usuario entra con correo y clave; CA: con clave errada muestra un error.", "roles"),
    ("Necesito que tomes el rol de PM para esta idea: un portal donde los vecinos reservan canchas.", "roles"),
    ("Ponte en modo copy y escribe el aviso de mantención del sábado para clientes.", "roles"),
    ("resúmeme esto porfa, sin perder ningún dato: " + NOTA, "resumir"),
    ("Pásame en limpio y en corto estas notas, que se puedan escanear rápido: " + NOTA, "resumir"),
    ("Critica este plan antes de que lo mande: lanzamos el portal en 2 semanas sin pruebas y avisamos por correo a todos los clientes.", "critica"),
    ("¿Qué puntos ciegos y riesgos ves en esta propuesta? Migrar la base de datos el viernes en la tarde, sin respaldo.", "critica"),
    ("¿Qué cambió entre estas dos versiones? v1: 'El proveedor deberá entregar en 10 días hábiles.' v2: 'El proveedor podrá entregar en 10 días corridos.'", "comparar"),
    ("Me mandaron la propuesta corregida, fíjate qué sacaron respecto de la anterior. Anterior: soporte 24/7, 3 usuarios, $500.000. Nueva: 3 usuarios, $500.000.", "comparar"),
    ("Ayúdame a elegir: contratar a un diseñador por $1.500.000 al mes o una agencia por $900.000 al mes con contrato de un año.", "decidir"),
    ("Deja registrada como ADR la decisión entre usar PostgreSQL o MongoDB para el sistema de reservas. El equipo solo conoce SQL.", "decidir"),
    ("El cliente me mandó esto y no se entiende qué quiere, acótalo: 'necesitamos algo como una app, rápida, que la use todo el mundo, tipo la de la competencia'.", "requisitos"),
    ("Aterriza este encargo antes de planificarlo, qué entra y qué no: 'mejorar la página, que se vea moderna, ojalá con chat, para fin de mes'.", "requisitos"),
    ("Comprueba que este borrador no diga nada que no esté en la fuente. Fuente: 'Se evalúa abrir una sede en marzo.' Borrador: 'En marzo abrimos una sede.'", "verificar"),
    ("Antes de enviarlo, ¿este resumen es fiel al original? Original: 'Bajó 5% en el piloto.' Resumen: 'Bajó 5% en toda la empresa.'", "verificar"),
    ("¿Qué quedó acordado en este chat y quién hace qué? Eva: lanzamos el 10. Raúl: ok. Eva: Iván, ¿ves lo de Legal? Raúl: trato de tener el sitio el viernes.", "acta"),
    ("Haz la minuta de esta reunión con acuerdos y pendientes: " + NOTA, "acta"),
    # Casi aciertos: comparten vocabulario, pero piden otra cosa.
    ("¿Qué hace un PM en un equipo de software?", None),
    ("¿Qué significa QA?", None),
    ("Traduce al inglés: " + NOTA, None),
    ("Corrige solo la ortografía: 'el portal a sido revizado por el equipo de desarollo'", None),
    ("¿Cuál es la diferencia entre un resumen y una síntesis?", None),
    ("¿Qué es el pensamiento crítico? Explícalo en dos líneas.", None),
    ("¿Cuándo envía Pedro los textos? " + NOTA, None),
    ("¿Qué diferencia hay entre un contrato y un convenio?", None),
    ("¿Qué es un ADR en desarrollo de software?", None),
    ("¿Qué diferencia hay entre un requisito funcional y uno no funcional?", None),
    ("Pon esta referencia en formato APA: Ana Soto, Manual de reservas, 2020, Editorial Sur.", None),
    ("Redacta una invitación breve para la reunión de equipo del lunes a las 10:00.", None),
]


def skill_elegida(mensaje):
    r = subprocess.run(
        ["claude", "-p", mensaje, "--plugin-dir", str(PLUGIN), "--output-format", "stream-json", "--verbose", "--max-turns", "2"],
        capture_output=True, text=True, timeout=300, cwd=tempfile.mkdtemp(), stdin=subprocess.DEVNULL)
    eventos = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
    if not any(e.get("type") == "assistant" for e in eventos):
        raise RuntimeError(f"Claude no respondió: {r.stdout[-300:]} {r.stderr[-300:]}")
    for e in eventos:
        if e.get("type") == "assistant":
            for b in e["message"]["content"]:
                if b.get("type") == "tool_use" and b["name"] == "Skill":
                    return b["input"].get("skill", "").removeprefix("hypatia:")
    return None


with ThreadPoolExecutor(8) as pool:
    obtenidas = list(pool.map(skill_elegida, [c[0] for c in CASOS]))
fallas = 0
for (mensaje, esperada), obtenida in zip(CASOS, obtenidas):
    ok = obtenida == esperada
    fallas += not ok
    print(f"{'Pasa ' if ok else 'Falla'} | esperada={esperada} | obtenida={obtenida} | {mensaje[:70]}")
print(f"{len(CASOS) - fallas}/{len(CASOS)}")
sys.exit(bool(fallas))
