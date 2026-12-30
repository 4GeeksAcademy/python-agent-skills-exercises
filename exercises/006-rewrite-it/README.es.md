# `006` Reescríbela

`guest-email` era la paciente de las entradas implícitas. Ayer invitó a una bióloga para "la fecha que dijimos". Nadie había dicho ninguna fecha, así que el agente eligió una, en domingo.

Esta es la original:

```text
Escribe el correo que invita a la persona.

1. Saluda a la persona y explica por qué queremos hablar con ella.
2. Ofrece la fecha que dijimos.
3. Da la dirección de siempre y la hora.

Resultado: `emails/<guest>.md`, con un asunto y 120 palabras como máximo.

Criterios de aceptación: el correo tiene una fecha, una hora, una dirección y una pregunta al final.
```

## 📝 Instrucciones:

Escribe la skill completa en `SKILL`. Tiene su cabecera y estas cinco secciones, con estos títulos:

| Sección | Qué dice |
| ------- | -------- |
| `## Entradas` | Al menos 4 entradas, una en cada línea que empieza por `- `. Cada una dice qué es y **de dónde sale** |
| `## Pasos` | Una lista con números: `1. ...` |
| `## Resultado` | Qué archivo deja y con qué formato |
| `## Criterios de aceptación` | Al menos 2 líneas con `- ` que alguien pueda comprobar |
| `## Si algo sale mal` | Qué hace cuando falta una entrada. No la inventa y no envía nada |

La skill **escribe** el correo. Nunca lo envía.

También puedes usar los títulos en inglés que ya están en `app.py`: `Inputs`, `Steps`, `Output`, `Acceptance criteria` y `If something goes wrong`.

## 📎 Resultado esperado:

```text
Inputs: 5 lines
Steps: 4 lines
Output: 1 lines
Acceptance criteria: 3 lines
If something goes wrong: 3 lines
```

Tus números pueden ser distintos.

## 💡 Pistas:

+ Una entrada puede venir de tres sitios: la petición de la persona, un archivo con su ruta o una pregunta que hace la skill.

+ "Un buen correo" no se puede comprobar. "Tiene 120 palabras como máximo", sí.

+ ¿Dice la skill qué pasa si hay dos fechas en la petición? No tienes que escribir todo lo que podría pasar. Elige lo que haría más daño.
