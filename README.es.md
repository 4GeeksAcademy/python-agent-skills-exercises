<!-- hide -->

# 🐍 Skills para agentes en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-agent-skills-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-agent-skills-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 8 ejercicios autocorregidos

Tu agente tiene una skill para esta tarea y no la usó. O la usó y se inventó la mitad de los datos. Aprende a descubrir por qué, a reescribir una skill y a dividir una que lo hace todo.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | La cabecera: un nombre que carga y una descripción que se activa |
| `003` | Encontrar las entradas que nadie declaró |
| `004` | Elegir entre una regla, un comando, una skill y un subagente |
| `005-006` | Revisar cuatro skills con una lista y reescribir una |
| `007-008` | Dividir una skill que lo hace todo en una cadena |

- **Dificultad:** intermedia
- **Duración:** unas 3 horas
- **Antes de empezar:** necesitas funciones, listas, diccionarios y sets, y haber usado un agente de programación con reglas.

No necesitas clave: los ejercicios no llaman a ningún modelo.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-agent-skills-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-agent-skills-exercises.git
cd python-agent-skills-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el código inicial. Escribes tu respuesta aquí.
3. Cuatro archivos `.md` en el ejercicio `005`: las skills que revisas.
4. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-agent-skills-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-agent-skills-exercises/issues/new).
