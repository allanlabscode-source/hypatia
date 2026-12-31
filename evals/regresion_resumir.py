"""Regresión de `resumir` con el caso NubeStay (datos ficticios).

Uso: python3 evals/regresion_resumir.py [carpeta-del-plugin]
Requiere Claude Code (`claude`) con sesión iniciada. Hace 3 llamadas reales al modelo.
"""
import re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PLUGIN = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent).resolve()
CORREO = """De: Camila Rojas, jefa de proyecto
Para: Martín Soto, Daniela Pérez
Asunto: Migración del sistema de reservas: estado y pendientes

Hola, Martín y Daniela:

Les escribo para ordenar lo que conversamos en la reunión del martes 5 de enero de 2027 sobre la migración del sistema de reservas a NubeStay. Como ya hemos comentado varias veces, es un proyecto muy importante para todos.

El presupuesto aprobado es de $18.450.000 más IVA. El proveedor, Andes Software, cobrará 40% al firmar y 60% contra entrega. Hay que migrar 12.350 reservas y 27 usuarios. En el piloto falló el 3,2% de los registros. Daniela cree que podría deberse al formato de las fechas, pero no está confirmado.

La salida a producción está fijada para el lunes 25 de enero, siempre que el error del piloto baje a menos de 1% y que Legal apruebe el contrato. Si alguna de las dos cosas no se cumple, seguimos con el sistema actual, cuya licencia vence el 28 de febrero de 2027.

Martín se comprometió a enviar el contrato corregido a Legal el viernes 8 de enero antes de las 13:00. Daniela repetirá el piloto a más tardar el viernes 15 de enero. También hay que capacitar al equipo de recepción, pero eso quedó sin encargado ni fecha. Andes Software ofreció soporte extendido y todavía no nos informa el precio.

Por último, reserven la agenda: la salida a producción del lunes 1 de febrero partirá a las 06:00 y el sistema estará fuera de servicio unas 4 horas, excepto el módulo de pagos.

Saludos,
Camila Rojas"""
SECCIONES = ["La idea en 1 frase", "Puntos clave", "Datos duros preservados", "Próximo paso"]


def fallas(resumen):
    pos = [resumen.find(s) for s in SECCIONES]
    if -1 in pos or pos != sorted(pos):
        return ["las 4 secciones no están completas y en orden"]
    puntos = re.findall(r"^[-*] ", resumen[pos[1]:pos[2]], re.M)
    datos = resumen[pos[2]:pos[3]].splitlines()
    ventana = [l for l in datos if "06:00" in l or "4 horas" in l]
    f = []
    if len(puntos) > 5:
        f.append(f"{len(puntos)} puntos clave")
    if not any("soporte extendido" in l.lower() and re.search(r"ofreci|ofert|ofrec", l.lower()) and "Dato faltante" in l for l in resumen[pos[1]:pos[3]].splitlines()):
        f.append("el soporte extendido no conserva la oferta junto al precio faltante")
    if not any("06:00" in l and "4 horas" in l for l in ventana) or not all("1 de febrero" in l for l in ventana):
        f.append("fecha, hora y duración del corte están separadas")
    return f


# Autocomprobación: el resumen de la 1.2.0 que originó este caso debe fallar, y su corrección pasar.
_base = "La idea en 1 frase\nPuntos clave\n- x\nDatos duros preservados\n{}\nPróximo paso"
assert len(fallas(_base.format("- Unas 4 horas: fuera de servicio.\n- Precio del soporte extendido: Dato faltante.\n- 06:00: inicio, junto al 1 de febrero."))) == 2
assert not fallas(_base.format("- Andes Software ofreció soporte extendido; precio: Dato faltante.\n- 1 de febrero, 06:00, unas 4 horas: corte."))
assert not fallas("La idea en 1 frase\nPuntos clave\n- Ofreció soporte extendido. Precio: Dato faltante.\nDatos duros preservados\n- 1 de febrero, 06:00, unas 4 horas: corte.\nPróximo paso")


def resumir(_):
    r = subprocess.run(["claude", "-p", "/hypatia:resumir " + CORREO, "--plugin-dir", str(PLUGIN)],
                       capture_output=True, text=True, timeout=300, cwd=tempfile.mkdtemp(), stdin=subprocess.DEVNULL)
    if r.returncode:
        raise RuntimeError(r.stdout[-300:] + r.stderr[-300:])
    return r.stdout


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        salidas = list(pool.map(resumir, range(3)))
    malas = 0
    for i, s in enumerate(salidas, 1):
        f = fallas(s)
        malas += bool(f)
        print(f"Corrida {i}: {'Falla: ' + '; '.join(f) if f else 'Pasa'}")
        if f:
            print(s)
    sys.exit(bool(malas))
