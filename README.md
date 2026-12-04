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
├── explicacion.md              # opcional: la explicación de la solución (tabla completa, por qué fallaba…)
├── diagramas/                  # los SVG de los bloques {dibu}, pre-generados y versionados
└── tests/NN_<nombre>.in/.out   # casos: la salida no incluye los mensajes de input()
guias/<slug>/guia.yaml          # guías: una por zona del gimnasio y una por capítulo
```

## Familias

| Familia | Ejercicios | Cómo se trabaja |
| :-- | --: | :-- |
| `programacion` | 15 | Ayuda decreciente en cinco niveles: del diagrama de flujo completo al enunciado solo. |
| `parsons` | 23 | Las líneas mezcladas llegan a hijitus como borradores (`# [borrador] …`), bloques sueltos para ordenar. |
| `depuracion` | 17 | El código inicial trae el error; se encuentra con el depurador. |
| `escritorio` | 13 | La tabla para completar es un `trace_table` de dibu; se comprueba paso a paso en hijitus. |
| `pseudocodigo` | 33 | Parsons y pruebas de escritorio en pseudocódigo: solo en el sitio (`hijitus: false`). |
| `ia` | 15 | Uso responsable de la IA: solo en el sitio. |

## Trabajar en el banco

Hace falta [deckard](https://github.com/INGCOM-UNRN/deckard) con
[deckard-python](https://github.com/INGCOM-UNRN/deckard-python) y, para los diagramas, `dibu`.

```bash
deckard bank lint                                  # metadatos, temario y guías
deckard verify --all --no-guardar                  # cada caso, contra solucion.py (con deckard-python)
deckard exercise diagramas-dibu --banco banco      # los SVG de los bloques {dibu} nuevos
deckard export html --salida _build/html           # el sitio, como lo publica CI
```

Al agregar un ejercicio, la salida esperada de cada caso se genera corriendo la solución con la
entrada del caso, sin los mensajes de `input()` (es la semántica que usan hijitus y la corrección).

## Origen

Los ejercicios vienen del «gimnasio» del apunte del ingreso (`enunciados/*.md`), migrado con un
script de una sola vez (fase 3 de `docs/banco-ejercicios.md` de hijitus). Los diagramas mermaid
pasaron a bloques `{dibu}` y las tablas de escritorio, a `trace_table` en blanco. Las soluciones que
mostraban dos opciones en el mismo programa quedaron con una en `solucion.py`; las dos siguen en
`explicacion.md`. El apunte enlaza al sitio.
