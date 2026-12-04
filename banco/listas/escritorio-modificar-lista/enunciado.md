Seguí la ejecución y determiná el contenido final de `valores`:

```python
valores = [5, 10, 15]
for i in range(len(valores)):
    valores[i] = valores[i] * 2
print(valores)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- i
- valores (estado actual)
- valores[i] antes
- valores[i] después
stepHeader: Iteración
rows:
- values:
  - —
  - '[5, 10, 15]'
  - —
  - —
  step: Inicial
- values:
  - '0'
  - '[5, 10, 15]'
  - '5'
  - '10'
  step: '1'
- values:
  - '0'
  - '[10, 10, 15]'
  - —
  - —
  step: '1'
- values:
  - '1'
  - '[10, 10, 15]'
  - '10'
  - '20'
  step: '2'
- values:
  - '1'
  - '[10, 20, 15]'
  - —
  - —
  step: '2'
- values:
  - '2'
  - '[10, 20, 15]'
  - '15'
  - '30'
  step: '3'
- values:
  - '2'
  - '[10, 20, 30]'
  - —
  - —
  step: '3'
- values:
  - —
  - '[10, 20, 30]'
  - —
  - —
  step: Final
  output: '[10, 20, 30]'
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
