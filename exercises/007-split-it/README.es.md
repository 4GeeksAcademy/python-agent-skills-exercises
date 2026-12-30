# `007` Divídela

`publish-episode` lo hace todo. La semana pasada la traducción estaba mal y, cuando Marta pidió repetirla, el agente repitió **todo**: también la newsletter. 3.000 personas la recibieron dos veces.

Cuando una skill tiene muchos objetivos, no puedes repetir una parte, no puedes comprobar una parte y no puedes parar a la mitad. Por eso vamos a dividirla en cuatro:

| Skill | Su único objetivo |
| ----- | ----------------- |
| `write-notes` | Las notas del episodio, a partir de su transcripción |
| `translate-notes` | Las mismas notas en otros idiomas |
| `write-newsletter` | El borrador de la newsletter |
| `publish-episode` | Sale lo que ya está aprobado |

## 📝 Instrucciones:

1. En `PARTS`, escribe en qué skill pones cada frase de `SENTENCES`. Usa su número. Cada una va en **un solo sitio**.

2. Dos de las frases no son de ninguna skill, porque tienen que cumplirse siempre. Ponlas en `"rules"`.

3. En `REPEAT`, escribe los nombres de las skills que ejecutarías otra vez si solo está mal la traducción de las notas y todavía no se ha publicado nada.

## 📎 Resultado esperado:

```text
write-notes: 3
translate-notes: 2
write-newsletter: 3
publish-episode: 2
rules: 2
Sentences without a place: none
```

## 💡 Pistas:

+ Para cada frase, pregúntate qué archivo cambia.

+ Escribir la newsletter y enviarla son dos cosas distintas. Una se puede repetir todas las veces que quieras. La otra no se puede deshacer.

+ La newsletter se hace con las notas originales, no con las traducciones.
