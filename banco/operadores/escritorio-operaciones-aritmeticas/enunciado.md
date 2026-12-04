Seguí la ejecución y determiná el valor final de `resultado`:

```python
x = 10
y = 3
cociente = x // y
resto = x % y
resultado = cociente * 10 + resto
print(resultado)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- x
- y
- cociente
- resto
- resultado
stepHeader: Línea
rows:
- values:
  - '10'
  - —
  - —
  - —
  - —
  step: '1'
- values:
  - '10'
  - '3'
  - —
  - —
  - —
  step: '2'
- values:
  - '10'
  - '3'
  - '3'
  - —
  - —
  step: '3'
- values:
  - '10'
  - '3'
  - '3'
  - '1'
  - —
  step: '4'
- values:
  - '10'
  - '3'
  - '3'
  - '1'
  - '31'
  step: '5'
- values:
  - '10'
  - '3'
  - '3'
  - '1'
  - '31'
  step: '6'
  output: '31'
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
