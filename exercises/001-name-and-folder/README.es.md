# `001` El nombre y la carpeta

Marta escribió una skill para Radio Marea, pero el agente no la ve. No hay ningún error. Simplemente, no está.

Una skill empieza con una cabecera entre dos líneas de `---`:

```text
.agents/skills/episode-notes/SKILL.md

---
name: episode-notes
description: Writes the notes of an episode from its transcript. Use when...
---
```

El agente necesita los dos campos. Y el `name` tiene que ser **igual que la carpeta**, solo con letras minúsculas, números y guiones. Si no lo es, algunos editores ignoran la skill en silencio.

## 📝 Instrucciones:

Completa `check_header(folder, text)`. Recibe el nombre de la carpeta y el texto del `SKILL.md`, y retorna una lista con los problemas, en este orden:

| Problema | Cuándo |
| -------- | ------ |
| `"no name"` | No hay `name` o está vacío |
| `"invalid name"` | Tiene algo que no es una letra minúscula, un número o un guion |
| `"different folder"` | No es igual que la carpeta |
| `"no description"` | No hay `description` o está vacía |

Si no hay nombre, no compruebes los otros dos problemas del nombre. Si todo está bien, retorna una lista vacía.

## 📎 Resultado esperado:

```text
episode-notes: []
guest-email: ['invalid name', 'different folder']
date-format: ['no description']
```

## 💡 Pistas:

+ En este ejercicio, cada campo ocupa una línea. No necesitas una librería para leer YAML.

+ Mira solo entre los dos primeros `---`. El cuerpo de una skill también puede tener una línea que empiece por `name:`.

+ `str.partition(":")` separa una línea por los primeros dos puntos. La descripción puede tener más.
