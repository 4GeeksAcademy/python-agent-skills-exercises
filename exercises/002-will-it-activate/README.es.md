# `002` ¿Se activará?

Esta skill tiene unos pasos perfectos y nadie la ha usado nunca:

```text
name: episode-notes
description: Helps with episodes.
```

Antes de abrir una skill, el agente solo lee su descripción. "Ayuda con los episodios" no dice **qué** hace ni **cuándo** usarla. El agente tiene que adivinar, y a veces la abre para la tarea equivocada.

Una buena descripción responde a las dos preguntas, con las palabras que usaría una persona al pedirlo.

## 📝 Instrucciones:

La skill `episode-notes` lee la **transcripción** de un episodio ya grabado y escribe las **notas** que los oyentes leen en la web: un resumen, los temas con su minuto y los enlaces.

1. En `SHOULD_ACTIVATE`, escribe `True` o `False` para cada petición: ¿debería activarse esta skill?

2. En `DESCRIPTION`, escribe una descripción nueva. Dice qué hace y cuándo usarla, y también una cosa para la que **no** se usa. Usa entre 20 y 80 palabras.

3. Lee otra vez tu descripción junto a cada petición. ¿Decidirías lo mismo si solo tuvieras ese texto?

## 📎 Resultado esperado:

```text
5 requests, 3 should activate the skill
Your description has 43 words
```

Tu número de palabras será distinto.

## 💡 Pistas:

+ "Úsala cuando..." es una buena forma de empezar la segunda frase.

+ Una petición puede hablar de un episodio y necesitar otra tarea. ¿Cuáles son así? Te ayudan a escribir para qué no se usa.

+ La gente no dice el nombre de la skill. Dice "escribe el texto para la web".
