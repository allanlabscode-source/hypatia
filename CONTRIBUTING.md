# Contribuir a Hypatia

## Antes de empezar

- Para un error o una skill nueva, abre primero un issue con la plantilla correspondiente.
- No incluyas datos personales ni confidenciales en issues, ejemplos o evaluaciones. Usa datos ficticios.

## Proponer un cambio

1. Crea una rama desde `main`.
2. Si cambias una skill, sigue el [estándar de skills](docs/estandar-skills.md) y su checklist.
3. Valida y evalúa:

   ```bash
   claude plugin validate .
   python3 evals/activacion.py
   python3 evals/regresion_resumir.py   # si cambiaste resumir
   python3 evals/trampas.py <skill>     # si cambiaste acta, comparar, decidir, requisitos o verificar
   ```

4. Registra el cambio en `CHANGELOG.md`.
5. Abre un pull request con el resultado de las evaluaciones. Si no ejecutaste alguna, escribe "No ejecutado".

No se aceptan cambios que quiten o suavicen las reglas de no inventar, conservar los datos duros o exigir evidencia en `/qa`.

## Commits

- Un cambio por commit, en español.
- Primera línea: verbo en infinitivo, qué cambia y máximo 72 caracteres. Si publica una versión, termina con ella: `Agregar cinco skills de análisis (2.1.0)`.
- Cuerpo opcional: por qué se hizo, no una lista de archivos.
- Sin credenciales, datos personales ni rutas de tu equipo: el historial es público y borrar el archivo después no lo quita.
- `main` recibe cambios solo por pull request, fusionados con "Squash and merge": queda un commit por cambio.

## Revisar un pull request ajeno

Las evaluaciones cargan el plugin del pull request, y un plugin puede ejecutar código en tu equipo sin pedir permiso. `claude plugin validate .` no lo impide. Antes de ejecutar algo de esa rama:

1. Lee el diff completo desde GitHub.
2. No la ejecutes si agrega `hooks/`, `.mcp.json`, `.lsp.json`, `bin/` u otra carpeta que el plugin no usa, o si `plugin.json` suma claves como `hooks` o `mcpServers`.
3. Revisa línea por línea los cambios en `evals/`, `scripts/` y `.claude-plugin/`.
4. Ejecuta las evaluaciones en un entorno sin credenciales personales.

## Agregar una skill

1. Crea `skills/<nombre>/SKILL.md` a partir de la [plantilla mínima](docs/estandar-skills.md#3-plantilla-mínima-de-skillmd).
2. Agrega al menos 3 casos en `evals/activacion.py`: dos que la activen y uno parecido que no.
3. Agrégala a la tabla de skills del `README.md`.

## Versiones

Hypatia usa [SemVer](https://semver.org/lang/es/):

| Tipo | Cuándo |
|---|---|
| Mayor | Cambia o desaparece un comando, una skill o una sección obligatoria de la salida |
| Menor | Se agrega una skill, un rol o una capacidad compatible |
| Parche | Se corrige una regla o la documentación, sin cambiar el formato |

Al publicar una versión, actualiza `.claude-plugin/plugin.json`, `CHANGELOG.md`, y la insignia y el nombre del `.zip` en el `README.md`.

## Empaquetar

```bash
scripts/empaquetar.sh
```

Genera `dist/hypatia-<versión>.zip` a partir del último commit; los cambios sin commit no se incluyen. Para otra versión, pasa su etiqueta: `scripts/empaquetar.sh v2.0.0`.

Requiere Git, Bash y Python 3. `dist/` no se versiona: el `.zip` se adjunta al release de GitHub.

## Imágenes

```bash
pip install pillow numpy
python3 scripts/generar-imagenes.py
```

Regenera el banner, el divisor, el icono del plugin y la vista previa social a partir de `assets/logo.webp` y del texto de las skills. Requiere la fuente [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono); si no está en `/usr/share/fonts/truetype/jetbrains-mono`, indica su carpeta en la variable `JETBRAINS_MONO`.

GitHub no toma `assets/social-preview.png` del repositorio: se sube en **Settings > General > Social preview**.
