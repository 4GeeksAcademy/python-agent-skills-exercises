# `004` ¿Regla, comando, skill o subagente?

No todo lo que le dices a un agente tiene que ser una skill. Hay cuatro opciones:

| Herramienta | Elígela cuando... |
| ----------- | ----------------- |
| `rule` | Tiene que cumplirse **siempre**, en cualquier tarea |
| `command` | Es una tarea que solo empieza cuando **una persona escribe su nombre**. El agente nunca la empieza solo |
| `skill` | Es una tarea con pasos, y el agente tiene que reconocer **cuándo** hace falta |
| `subagent` | Es un trabajo aparte que tiene que leer **mucho**, y solo necesitas su conclusión |

Si pones una regla dentro de una skill, solo se cumplirá los días en que la skill se active. Si pones una tarea dentro de una regla, el agente la leerá en todos los chats, aunque no haga falta.

## 📝 Instrucciones:

1. En `ANSWERS`, escribe `"rule"`, `"command"`, `"skill"` o `"subagent"` para cada situación de `SITUATIONS`.

2. En `REASON`, explica en una o dos frases por qué la número 5 no es una skill.

## 📎 Resultado esperado:

```text
rule: 3
command: 2
skill: 3
subagent: 2
```

## 💡 Pistas:

+ Pregúntate primero: ¿es una tarea, o es algo que se cumple en todas las tareas?

+ Si es una tarea: ¿quién decide que empieza? Si siempre es la persona, es un comando.

+ En las herramientas que usas, un comando también se puede guardar como un `SKILL.md`, con una opción que no deja que el agente lo empiece. Lo que cambia es quién decide.
