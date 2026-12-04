Seguí la ejecución y determiná qué se imprime:

```python
a = 15
b = 20
if a > b:
    mayor = a
else:
    mayor = b
print("El mayor es:", mayor)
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
- mayor
stepHeader: Línea
condition: Condición
rows:
- values:
  - '15'
  - —
  - —
  step: '1'
- values:
  - '15'
  - '20'
  - —
  step: '2'
- values:
  - '15'
  - '20'
  - —
  step: '3'
  check: false
- values:
  - '15'
  - '20'
  - '20'
  step: '6'
- values:
  - '15'
  - '20'
  - '20'
  step: '7'
  output: 'El mayor es: 20'
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
