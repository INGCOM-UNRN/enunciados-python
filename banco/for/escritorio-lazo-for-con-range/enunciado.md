Seguí la ejecución y determiná qué se imprime:

```python
total = 0
for n in range(2, 7, 2):
    total = total + n
    print(n)
print("Total:", total)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- n
- total
stepHeader: Iteración
rows:
- values:
  - —
  - '0'
  step: Inicial
- values:
  - '2'
  - '2'
  step: '1'
  output: '2'
- values:
  - '4'
  - '6'
  step: '2'
  output: '4'
- values:
  - '6'
  - '12'
  step: '3'
  output: '6'
- values:
  - —
  - '12'
  step: Final
  output: 'Total: 12'
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
