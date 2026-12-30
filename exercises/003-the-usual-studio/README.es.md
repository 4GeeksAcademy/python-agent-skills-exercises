# `003` El estudio de siempre

Este es el cuerpo de la skill `book-studio`:

```text
 1. Lee el título del episodio en `episode.json`.
 2. Elige el estudio de siempre.
 3. Resérvalo para el día que acordamos.
 4. La reserva dura 90 minutos.
 5. Escribe el nombre de quien lleva la técnica en la reserva.
 6. Guarda la reserva en `bookings/<episode>.json`, con el título, el estudio, el día y la hora.
 7. Avisa a la persona responsable.
```

La escribió Marta, y con Marta funciona. Ella sabe cuál es el estudio de siempre. El agente no, así que elige uno, escribe la reserva y dice que todo está listo.

Una **entrada implícita** es algo que la skill necesita y que no está escrito en ningún sitio: ni en los pasos, ni en un archivo que nombren, ni en la petición.

## 📝 Instrucciones:

1. En `IMPLICIT`, escribe los números de las **4 líneas** que necesitan algo que no está declarado.

2. En `QUESTIONS`, escribe para cada una de esas líneas la pregunta que la skill debería hacer, o el sitio donde debería mirar. Por ejemplo, para una línea que dice "usa el logo": `"¿Qué archivo tiene el logo?"`.

## 📎 Resultado esperado:

```text
4 lines with implicit inputs
4 questions
```

## 💡 Pistas:

+ En cada línea, imagina que hoy es tu primer día en la radio. ¿Qué tendrías que preguntar?

+ Palabras como "de siempre" y "acordamos" son una pista, pero no todas las líneas tienen una.

+ La línea 4 tiene un número, y la 6 dice exactamente dónde y qué. Pueden ser decisiones buenas o malas, pero no son implícitas.
