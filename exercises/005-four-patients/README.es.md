# `005` Cuatro pacientes

A tu clínica llegan cuatro skills de Radio Marea. Cada una tiene un **defecto principal distinto**:

| Defecto | Qué significa |
| ------- | ------------- |
| `"description"` | No dice cuándo usarla, así que no se activa |
| `"inputs"` | Necesita algo que no está declarado |
| `"rule"` | No es una tarea. Tiene que cumplirse siempre |
| `"many goals"` | Hace el trabajo de varias skills |

Después usarás la lista, que mira el resto: `goal` (objetivo), `inputs` (entradas), `output` (resultado), `acceptance` (criterios de aceptación) y `errors` (qué hacer si algo sale mal).

## 📝 Instrucciones:

1. Haz clic en **Run** para ver las cuatro skills con el número de cada línea, o abre sus archivos `.md`.

2. En `DEFECT`, escribe el defecto principal de cada skill.

3. En `PROOF`, escribe el número de **una línea** que lo demuestre.

4. En `FAILS`, escribe una lista con los puntos de la lista que cada skill no cumple: `["output", "errors"]`. Si cumple los cinco, escribe `[]`. Si no debería ser una skill, escribe `"not a skill"`: no hay nada que revisar.

## 📎 Resultado esperado:

Después de las cuatro skills, ves tu diagnóstico:

```text
sponsor-report: your defect | line 0 | your list
...
```

## 💡 Pistas:

+ Empieza por el defecto principal. Una skill puede tener más de un problema, pero uno de ellos explica por qué no funciona.

+ `inputs` falla si **algo** de lo que necesita no está declarado, aunque otras cosas lo estén.

+ `errors` pregunta: ¿dice qué hacer si falta algo o algo sale mal?

+ Una de las skills cumple los cinco puntos y, aun así, no funciona. ¿Por qué? Por eso la lista y la descripción son dos cosas distintas.
