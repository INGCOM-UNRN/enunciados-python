Seguí la ejecución del siguiente código y determiná qué se imprime:

```python
a = 7
b = 3
temp = a
a = b
b = temp
print(a, b)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- a
- b
- temp
stepHeader: Línea
rows:
- values:
  - '7'
  - —
  - —
  step: '1'
- values:
  - '7'
  - '3'
  - —
  step: '2'
- values:
  - '7'
  - '3'
  - '7'
  step: '3'
- values:
  - '3'
  - '3'
  - '7'
  step: '4'
- values:
  - '3'
  - '7'
  - '7'
  step: '5'
- values:
  - '3'
  - '7'
  - '7'
  step: '6'
  output: 3 7
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
