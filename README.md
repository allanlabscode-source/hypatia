# cowork

Plugin de Claude con tres skills en español. Funcionan en cualquier chat: no necesitan un proyecto, archivos locales ni una sesión de Cowork. `cowork` es solo el nombre del plugin.

| Skill | Comando | Qué hace |
|---|---|---|
| `roles` | `/pm`, `/dev`, `/qa`, `/copy` | Responde desde el rol elegido con sus entregables obligatorios |
| `resumir` | `/resumir` | Resumen corto que conserva todos los datos duros |
| `critica` | `/critica` | Puntos débiles priorizados, cada uno con su solución |

## Cómo usarlas

- **Con palabras, en cualquier chat:** "actúa como QA y revisa esto", "resume este texto", "critica este plan". Claude activa la skill según el pedido.
- **Con comando, en Claude Code:** `/cowork:roles qa`, `/cowork:resumir`, `/cowork:critica`.
- **Dato faltante:** la documentación consultada no dice si en un chat normal las skills de un plugin aparecen al escribir `/`.

`/pm`, `/dev`, `/qa` y `/copy` son modos de `roles`: no aparecen como entradas separadas del menú.

## Instalación

Los nombres de menú vienen de la documentación oficial consultada el 2026-12-30. **Dato faltante:** ninguno se verificó en la interfaz.

### Opción A: plugin en la cuenta (recomendada)

El plugin queda guardado en la cuenta, y sus skills cargan en chat (web, escritorio y móvil), Cowork y Claude Code ([compatibilidad](https://claude.com/docs/plugins/platform-support), [guía](https://claude.com/docs/cowork/guide/plugins)).

1. Activar la ejecución de código en Settings > Capabilities. Las skills la necesitan ([ayuda](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).
2. Abrir Customize > Plugins > Add > Upload plugin y subir el `.zip` del plugin.
3. En un chat nuevo, fuera de cualquier proyecto, escribir: "Usa la skill resumir con este texto: …".

**Dato faltante:** si el plan Free permite subir plugins, y si "Add marketplace" lee repositorios privados en cuentas individuales.

En Claude Code, como alternativa:

```
/plugin marketplace add allanlabscode-source/claude-cowork-skills
/plugin install cowork@claude-cowork-skills
```

### Opción B: skills sueltas

Si no se puede subir el plugin: comprimir cada carpeta de `skills/` (`roles`, `resumir`, `critica`) en su propio `.zip` y subirlas en Customize > Skills > + > Create skill > Upload a skill. Disponible en todos los planes, según la [ayuda](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Opción C: fallback universal, sin plugin ni skills

1. Abrir el `SKILL.md` que se quiera usar y copiar todo lo que está **debajo** del segundo `---` del inicio.
2. Pegarlo en Settings > "Instructions for Claude", que se aplica a todas las conversaciones ([ayuda](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)).
3. Escribir encima esta línea: `Aplica lo siguiente solo cuando mi mensaje empiece con uno de estos comandos o pida esa tarea. En los demás casos, ignóralo.`

Si solo se necesita en una conversación, pegar el mismo texto como primer mensaje. **Dato faltante:** el límite de caracteres de ese campo. Si no caben las tres, pegar primero la más usada.

No usar la opción C junto con la A o la B: las reglas quedarían duplicadas.

## Agregar o cambiar skills

Seguir [STANDARDS.md](STANDARDS.md).
