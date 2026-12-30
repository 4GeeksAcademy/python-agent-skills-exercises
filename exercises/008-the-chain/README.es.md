# `008` La cadena

Tienes cuatro skills pequeñas. Ahora tienen que trabajar una detrás de otra. En una cadena, cada skill **recibe** archivos y **deja** archivos. La siguiente no sabe qué pasó en el chat: solo sabe lo que hay en esos archivos.

Dos cosas rompen una cadena:

- Una skill recibe un archivo que nadie ha dejado todavía.
- Algo que no se puede deshacer ocurre antes de que lo mire una persona.

## 📝 Instrucciones:

1. Completa `check_chain(start, chain)`. `start` es la lista de archivos que existen al principio. Retorna una lista con una tupla `(skill, file)` por cada archivo que una skill recibe y que **todavía no existe** en ese momento. Si la cadena funciona, la lista está vacía.

2. Haz clic en **Run**: `CHAIN` tiene problemas. Arréglala:
   - Cambia el orden o los nombres de los archivos hasta que no haya problemas.
   - `write-newsletter` usa las notas originales, `notes.md`.
   - Escribe `True` en `asks_person` en la skill que hace algo que no se puede deshacer. Las otras no lo necesitan.

3. En `IF_IT_FAILS`, explica en una o dos frases qué debería hacer la cadena si falla `translate-notes`: qué se detiene y qué no se pierde.

## 📎 Resultado esperado:

Antes de arreglar la cadena, con tu función terminada:

```text
publish-episode needs notes.ca.md
publish-episode needs newsletter.md
write-newsletter needs summary.md
```

Y después:

```text
The chain works
```

## 💡 Pistas:

+ Guarda en un `set` los archivos que existen. Después de cada skill, añade los que deja.

+ Los archivos que deja una skill no los puede usar esa misma skill. Primero comprueba lo que recibe y después añade.

+ Lo que recibe `publish-episode` es correcto. El resto de la cadena tiene que dárselo.
