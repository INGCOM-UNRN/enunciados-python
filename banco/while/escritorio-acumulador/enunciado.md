Seguí la ejecución y determiná el valor final de `suma`:

```python
suma = 0
i = 1
while i <= 4:
    suma = suma + i
    i = i + 1
print(suma)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- suma
- i
stepHeader: Línea
condition: i <= 4
rows:
- values:
  - '0'
  - —
  step: '1'
- values:
  - '0'
  - '1'
  step: '2'
- values:
  - '0'
  - '1'
  step: '3'
  check: true
- values:
  - '1'
  - '1'
  step: '4'
- values:
  - '1'
  - '2'
  step: '5'
- values:
  - '1'
  - '2'
  step: '3'
  check: true
- values:
  - '3'
  - '2'
  step: '4'
- values:
  - '3'
  - '3'
  step: '5'
- values:
  - '3'
  - '3'
  step: '3'
  check: true
- values:
  - '6'
  - '3'
  step: '4'
- values:
  - '6'
  - '4'
  step: '5'
- values:
  - '6'
  - '4'
  step: '3'
  check: true
- values:
  - '10'
  - '4'
  step: '4'
- values:
  - '10'
  - '5'
  step: '5'
- values:
  - '10'
  - '5'
  step: '3'
  check: false
- values:
  - '10'
  - '5'
  step: '6'
  output: '10'
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
