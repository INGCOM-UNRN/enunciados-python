# Ejercicios de Python — Ingreso

Banco de ejercicios de Python del ingreso a Ingeniería en Computación (UNRN), con su sitio. Cada
ejercicio se abre en [hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso, para
resolverlo en texto o con bloques.

- **Sitio:** <https://ingcom-unrn.github.io/enunciados-python>
- **Apunte:** <https://ingcom-unrn.github.io/apunte-ingreso>

## Estructura

```text
temas.yaml                      # temario (los temas son las secciones del apunte), sitios y repositorio
banco/<tema>/<id>/
├── ejercicio.yaml              # metadatos de deckard (lenguaje: python)
├── enunciado.md                # la consigna; los diagramas, como bloques {dibu}
├── starter.py                  # el código inicial que abre hijitus, con huecos ___
├── solucion.py                 # la solución de la cátedra
├── diagramas/                  # los SVG de los bloques {dibu}, pre-generados y versionados
└── tests/NN_<nombre>.in/.out   # casos: la salida no incluye los mensajes de input()
guias/<slug>/guia.yaml          # guías: un recorrido por varios ejercicios
herramientas/verificar_casos.py # verifica los casos contra la solución
```

## Trabajar en el banco

Hace falta [deckard](https://github.com/INGCOM-UNRN/deckard) y, para los diagramas, `dibu`.

```bash
deckard bank lint                                  # metadatos, temario y guías
python3 herramientas/verificar_casos.py            # cada caso, contra solucion.py
deckard exercise diagramas-dibu --banco banco      # los SVG de los bloques {dibu} nuevos
deckard export html --salida _build/html           # el sitio, como lo publica CI
```

Al agregar un ejercicio, la salida esperada de cada caso se genera corriendo la solución con la
entrada del caso, sin los mensajes de `input()` (es la semántica que usan hijitus y la corrección).

## Origen

Los ejercicios de `banco/` vienen de `enunciados/programacion.md` del apunte del ingreso (el
«gimnasio», con ayuda decreciente en cinco niveles). El resto del gimnasio se migra en la fase 3 de
`docs/banco-ejercicios.md` de hijitus.
