# cowork

Plugin de Claude con tres skills en español.

| Skill | Cómo invocarla | Qué hace |
|---|---|---|
| `roles` | `/cowork:roles pm`, `dev`, `qa` o `copy`, seguido del contenido | Responde desde el rol elegido con sus entregables obligatorios |
| `resumir` | `/cowork:resumir` + texto o archivo | Resumen corto que conserva todos los datos duros |
| `critica` | `/cowork:critica` + texto, plan o archivo | Puntos débiles priorizados, cada uno con su solución |

`/pm`, `/dev`, `/qa` y `/copy` no aparecen como entradas separadas del menú: son modos de la skill `roles`.

## Instalación

**Claude (web o escritorio), con archivo:** Customize > Plugins > Add > Upload plugin, y elegir el `.zip` del plugin.

**Claude (web o escritorio), desde GitHub:** Customize > Plugins > Add marketplace, e ingresar `allanlabscode-source/claude-cowork-skills`. El repositorio es privado: si Claude no puede leerlo, usar el `.zip`.

**Claude Code:**

```
/plugin marketplace add allanlabscode-source/claude-cowork-skills
/plugin install cowork@claude-cowork-skills
```

## Agregar o cambiar skills

Seguir [STANDARDS.md](STANDARDS.md).
