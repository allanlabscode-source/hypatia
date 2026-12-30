## Qué cambia y por qué

## Pruebas

| Prueba | Resultado |
|---|---|
| `claude plugin validate .` | No ejecutado |
| `python3 evals/activacion.py` | No ejecutado |
| `python3 evals/regresion_resumir.py` (si cambió `resumir`) | No ejecutado |
| `python3 evals/trampas.py` (si cambió `acta`, `comparar`, `decidir`, `requisitos` o `verificar`) | No ejecutado |

## Checklist

- [ ] El cambio está en `CHANGELOG.md` y la versión sigue SemVer.
- [ ] Si cambió una skill, cumple `docs/estandar-skills.md`.
- [ ] El diff no elimina ninguna regla de las skills, o este PR explica cuál y por qué.
- [ ] Los ejemplos usan datos ficticios.
