Seguí la ejecución y determiná qué se imprime:

```python
numeros = [10, 20, 30]
i = 0
while i < len(numeros):
    print(numeros[i])
    i = i + 1
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- numeros
- i
- len(numeros)
- numeros[i]
stepHeader: Línea
condition: Condición
rows:
- values:
  - '[10,20,30]'
  - —
  - '3'
  - —
  step: '1'
- values:
  - '[10,20,30]'
  - '0'
  - '3'
  - —
  step: '2'
- values:
  - '[10,20,30]'
  - '0'
  - '3'
  - '10'
  step: '3'
  check: true
- values:
  - '[10,20,30]'
  - '0'
  - '3'
  - '10'
  step: '4'
  output: '10'
- values:
  - '[10,20,30]'
  - '1'
  - '3'
  - —
  step: '5'
- values:
  - '[10,20,30]'
  - '1'
  - '3'
  - '20'
  step: '3'
  check: true
- values:
  - '[10,20,30]'
  - '1'
  - '3'
  - '20'
  step: '4'
  output: '20'
- values:
  - '[10,20,30]'
  - '2'
  - '3'
  - —
  step: '5'
- values:
  - '[10,20,30]'
  - '2'
  - '3'
  - '30'
  step: '3'
  check: true
- values:
  - '[10,20,30]'
  - '2'
  - '3'
  - '30'
  step: '4'
  output: '30'
- values:
  - '[10,20,30]'
  - '3'
  - '3'
  - —
  step: '5'
- values:
  - '[10,20,30]'
  - '3'
  - '3'
  - —
  step: '3'
  check: false
```



Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
