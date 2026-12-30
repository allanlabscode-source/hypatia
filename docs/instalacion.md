# Guía de instalación

Elige una sola opción. Si combinas varias, las reglas quedan duplicadas.

| Opción | Cuándo usarla |
|---|---|
| [A. Plugin en Claude Code](#a-plugin-en-claude-code) | Trabajas en la terminal o el editor |
| [B. Plugin en la aplicación de Claude](#b-plugin-en-la-aplicación-de-claude) | Usas Claude en la web, el escritorio o el móvil |
| [C. Skills sueltas](#c-skills-sueltas) | No puedes subir un plugin |
| [D. Instrucciones personalizadas](#d-instrucciones-personalizadas) | No puedes usar plugins ni skills |

Si vienes de la versión 1.x, sigue antes los [pasos de migración](../CHANGELOG.md#migración).

## A. Plugin en Claude Code

```text
/plugin marketplace add allanlabscode-source/hypatia
/plugin install hypatia@hypatia
```

Para comprobarlo, escribe `/hypatia:resumir` seguido de un texto.

## B. Plugin en la aplicación de Claude

El plugin queda en tu cuenta y sus skills cargan en el chat, en Cowork y en Claude Code ([compatibilidad por plataforma](https://claude.com/docs/plugins/platform-support)).

1. Descarga `hypatia-<versión>.zip` desde [Releases](https://github.com/allanlabscode-source/hypatia/releases) o [genéralo](../CONTRIBUTING.md#empaquetar).
2. Activa la ejecución de código en **Settings > Capabilities**. Las skills la necesitan ([ayuda](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).
3. Abre **Customize > Plugins > Add > Upload plugin** y sube el `.zip`.
4. En un chat nuevo, escribe: "Usa la skill resumir con este texto: …".

## C. Skills sueltas

1. Comprime cada carpeta de `skills/` (`acta`, `comparar`, `critica`, `decidir`, `requisitos`, `resumir`, `roles`, `verificar`) en su propio `.zip`.
2. Súbelas en **Customize > Skills > + > Create skill > Upload a skill** ([ayuda](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).

## D. Instrucciones personalizadas

1. Abre el `SKILL.md` que necesites y copia todo lo que está debajo del segundo `---`.
2. Pégalo en **Settings > Instructions for Claude**, que se aplica a todas las conversaciones ([ayuda](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)).
3. Agrega esta línea al principio:

   ```text
   Aplica lo siguiente solo cuando mi mensaje empiece con uno de estos comandos o pida esa tarea. En los demás casos, ignóralo.
   ```

Para usarla en una sola conversación, pega el mismo texto como primer mensaje.

## Sin confirmar

La documentación oficial consultada el 2026-12-30 no permitió confirmar estos puntos:

- Si el plan Free permite subir plugins.
- Si las skills de un plugin aparecen al escribir `/` en un chat normal. Pedir la tarea con palabras no depende de ese menú.
- El límite de caracteres de las instrucciones personalizadas.

Los nombres de los menús provienen de esa documentación y pueden cambiar.
